#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lily Terminal Assistant
-----------------------
Assistente flutuante com os comandos do dia a dia do terminal do Linux e do
cmd do Windows.

Este arquivo concentra a lógica: leitura/escrita do JSON, busca, favoritos,
teclado, cadastro de comandos, temas e eventos do mouse. O desenho da
interface fica em interface.py e os temas em temas.py.
"""

import json
import os
import re
import sys
import unicodedata
from pathlib import Path

from PyQt6.QtCore import QEvent, Qt, QRect, QSize, QTimer
from PyQt6.QtGui import QGuiApplication, QIcon, QKeySequence, QShortcut
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QDialog,
    QMessageBox,
    QPushButton,
    QListWidgetItem,
)

from temas import TEMA_PADRAO, folha_de_estilo, nomes_dos_temas
from interface import (
    ItemComando,
    CabecalhoGrupo,
    EstadoVazio,
    DialogoAdicionarComando,
    montar_interface,
    sincronizar_tema,
    SISTEMAS,
    PROMPT,
)

PASTA = Path(__file__).resolve().parent

# Arquivos que vêm junto com o programa (comandos.json original, ícone).
# Empacotado pelo PyInstaller, eles ficam na pasta temporária _MEIPASS.
PASTA_RECURSOS = Path(getattr(sys, "_MEIPASS", PASTA))


def _pasta_dados():
    """Onde ficam comandos.json e preferencias.json.

    Rodando pelo código, ao lado deste script (como sempre foi).
    Empacotado (.exe / AppImage), a pasta do programa é temporária e some
    ao fechar, então os dados vão para a pasta de configurações do usuário:
    %APPDATA%\\Lily\\terminal_assistant no Windows e
    ~/.config/lily/terminal_assistant no Linux.
    """
    if not getattr(sys, "frozen", False):
        return PASTA
    if sys.platform == "win32":
        base = os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming"
        return Path(base) / "Lily" / "terminal_assistant"
    base = os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config"
    return Path(base) / "lily" / "terminal_assistant"


PASTA_DADOS = _pasta_dados()
CAMINHO_COMANDOS = PASTA_DADOS / "comandos.json"
CAMINHO_PREFERENCIAS = PASTA_DADOS / "preferencias.json"


def preparar_pasta_dados():
    """Na primeira vez do app empacotado, copia a lista de comandos que veio
    com ele para a pasta do usuário (depois disso, ela é dele). A cópia
    começa sem favoritos: cada pessoa marca os seus."""
    try:
        PASTA_DADOS.mkdir(parents=True, exist_ok=True)
        original = PASTA_RECURSOS / "comandos.json"
        if not CAMINHO_COMANDOS.exists() and original.exists():
            comandos = json.loads(original.read_text(encoding="utf-8"))
            for dados in comandos:
                dados.pop("favorito", None)
            CAMINHO_COMANDOS.write_text(
                json.dumps(comandos, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
    except (OSError, json.JSONDecodeError) as erro:
        print(f"[Lily] Não foi possível preparar {PASTA_DADOS}: {erro}")


def carregar_icone():
    for nome in ("lily_terminal.svg", "lily_terminal.png"):
        caminho = PASTA_RECURSOS / "icones" / nome
        if caminho.exists():
            return QIcon(str(caminho))
    return QIcon()


# ---------------------------------------------------------------------------
# Busca
# ---------------------------------------------------------------------------
def normalizar(texto):
    """Minúsculas e sem acentos: "exibição" acha "exibicao" e vice-versa."""
    texto = unicodedata.normalize("NFKD", str(texto).casefold())
    return "".join(c for c in texto if not unicodedata.combining(c))


_SEPARADORES = re.compile(r"[^0-9a-z]+")


def _palavras(texto):
    return [p for p in _SEPARADORES.split(texto) if p]


# Palavras que ajudam a frase mas não decidem nada ("espaço EM disco").
PALAVRAS_VAZIAS = {
    "a", "o", "as", "os", "de", "do", "da", "dos", "das", "em", "no", "na",
    "nos", "nas", "e", "um", "uma", "para", "pra", "por", "com", "que",
    "como", "meu", "minha", "se",
}

# Jeitos diferentes de pedir a mesma coisa. Cada palavra aponta para
# começos de palavra que aparecem nos comandos/descrições.
_ENCERRAR = ("encerr", "fech", "kill", "finaliz")
_EXTRAIR = ("extrai", "unzip", "descompact", "compress")
_COMPACTAR = ("compact", "zip", "compress")
_APAGAR = ("apag", "remov", "exclu", "delet", "rm")
_DISCO = ("disco", "particao", "espaco", "armazen")
_BAIXAR = ("baix", "download", "wget", "curl")
_PROGRAMA = ("programa", "pacote", "app")
SINONIMOS = {
    "matar": _ENCERRAR, "fechar": _ENCERRAR, "finalizar": _ENCERRAR,
    "encerrar": _ENCERRAR, "parar": _ENCERRAR,
    "descompactar": _EXTRAIR, "extrair": _EXTRAIR, "dezipar": _EXTRAIR,
    "deszipar": _EXTRAIR, "unzip": _EXTRAIR,
    "compactar": _COMPACTAR, "zipar": _COMPACTAR, "comprimir": _COMPACTAR,
    "apagar": _APAGAR, "deletar": _APAGAR, "excluir": _APAGAR,
    "remover": _APAGAR, "del": _APAGAR,
    "disco": _DISCO, "hd": _DISCO, "ssd": _DISCO, "armazenamento": _DISCO,
    "espaco": ("espaco", "ocupa", "livre"),
    "atualizar": ("atualiz", "upgrade", "update"),
    "baixar": _BAIXAR, "download": _BAIXAR,
    "memoria": ("memoria", "ram"), "ram": ("memoria", "ram"),
    "internet": ("rede", "internet", "conex"),
    "programa": _PROGRAMA, "programas": _PROGRAMA, "aplicativo": _PROGRAMA,
    "app": _PROGRAMA, "pacote": _PROGRAMA,
    "sistema": ("sistema", "pacote", "programa"),
    "senha": ("senha", "chave", "key"),
    "processo": ("processo", "programa", "tarefa"),
}


def _comeca(palavras, inicio):
    return any(p.startswith(inicio) for p in palavras)


def _radical(termo):
    """Começo da palavra, sem a terminação: "copiar" -> "copi",
    "arquivos" -> "arquiv". Assim "copiar" acha "Copia" e "copiando"."""
    if len(termo) < 5:
        return termo
    return termo[: max(4, len(termo) - 2)]


def _nota_do_termo(termo, c):
    """Quanto uma palavra digitada vale para um comando (0 = não aparece).

    O que acerta o próprio comando vale mais do que o que acerta a
    descrição, e o começo de uma palavra vale mais do que o meio dela.
    Assim "ip" põe o "ipconfig" e o "ip a" antes do "clip".
    """
    comando, pc = c["comando"], c["palavras_comando"]
    descricao, pd = c["descricao"], c["palavras_descricao"]
    if comando == termo:
        return 120
    if pc and pc[0] == termo:
        return 100
    if comando.startswith(termo):
        return 80
    if termo in pc:
        return 60
    if _comeca(pc, termo):
        return 45
    if termo in comando:
        return 30
    if termo in pd:
        return 22
    if _comeca(pd, termo):
        return 16
    if termo in c["categoria"]:
        return 12
    if termo in descricao:
        return 8
    if termo in c["exemplo"]:
        return 4
    # Segunda chance (vale a maior nota): variações ("copiar" acha "Copia"),
    # sinônimos ("matar" acha "Encerra") e texto sem hífen ("wifi" acha "Wi-Fi").
    notas = [0]
    radical = _radical(termo)
    if radical != termo:
        if _comeca(pc, radical):
            notas.append(20)
        elif _comeca(pd, radical):
            notas.append(10)
        elif radical in c["categoria"]:
            notas.append(6)
    sinonimos = SINONIMOS.get(termo, ())
    if sinonimos:
        na_descricao = any(_comeca(pd, inicio) for inicio in sinonimos)
        na_categoria = any(inicio in c["categoria"] for inicio in sinonimos)
        if any(_comeca(pc, inicio) for inicio in sinonimos):
            notas.append(14 + (3 if na_categoria else 0))
        elif na_descricao:
            notas.append(11 if na_categoria else 9)
        elif na_categoria:
            notas.append(7)
    if len(termo) >= 3 and termo in c["descricao_junta"]:
        notas.append(6)
    return max(notas)


def _preparar(dados):
    comando = normalizar(dados.get("comando", ""))
    descricao = normalizar(dados.get("descricao", ""))
    return {
        "comando": comando,
        "palavras_comando": _palavras(comando),
        "descricao": descricao,
        "palavras_descricao": _palavras(descricao),
        "descricao_junta": _SEPARADORES.sub("", descricao),
        "categoria": normalizar(dados.get("categoria", "")),
        "exemplo": normalizar(dados.get("exemplo", "")),
    }


def pontuar(dados, termos):
    """(palavras encontradas, nota) de um comando para a busca."""
    c = _preparar(dados)
    acertos = total = 0
    for termo in termos:
        nota = _nota_do_termo(termo, c)
        if nota:
            total += nota
            if termo not in PALAVRAS_VAZIAS:
                acertos += 1
    if " ".join(termos) == " ".join(c["comando"].split()):
        total += 200          # digitou o comando inteiro, ex.: "ip a"
    return acertos, total


def buscar(comandos, texto):
    """Comandos que batem com a busca, do mais ao menos relevante.

    Primeiro os que têm todas as palavras importantes, depois os que têm
    só algumas: uma frase como "matar processo" nunca fica sem resposta.
    """
    termos = normalizar(texto).split()
    if not termos:
        return list(comandos)
    exige_palavra = any(t not in PALAVRAS_VAZIAS for t in termos)
    notas = []
    for i, dados in enumerate(comandos):
        acertos, total = pontuar(dados, termos)
        if acertos or (not exige_palavra and total):
            notas.append((-acertos, -total, i, dados))
    notas.sort(key=lambda n: n[:3])
    return [n[3] for n in notas]

# Aba aberta na primeira vez: a do sistema em que o app está rodando.
SISTEMA_ATUAL = "windows" if sys.platform == "win32" else "linux"

# Altura da faixa do cabeçalho usada como "alça" para arrastar a janela.
ALTURA_ARRASTE = 40

# Distância das bordas em que o redimensionamento começa a valer.
MARGEM_RESIZE = 8

# Cursor exibido para cada borda/canto da janela.
CURSORES_BORDA = {
    "esq": Qt.CursorShape.SizeHorCursor,
    "dir": Qt.CursorShape.SizeHorCursor,
    "sup": Qt.CursorShape.SizeVerCursor,
    "inf": Qt.CursorShape.SizeVerCursor,
    "sup_esq": Qt.CursorShape.SizeFDiagCursor,
    "inf_dir": Qt.CursorShape.SizeFDiagCursor,
    "sup_dir": Qt.CursorShape.SizeBDiagCursor,
    "inf_esq": Qt.CursorShape.SizeBDiagCursor,
}


class AssistenteFlutuante(QWidget):
    """Janela pequena, sem bordas, sempre no topo e redimensionável."""

    def __init__(self):
        super().__init__()

        self._arrastando = False
        self._offset_arraste = None
        self._borda_redimensionando = None
        self._geometria_inicial = None
        self._posicao_inicial = None
        self._comandos = []
        self._favoritos = []
        self._preferencias = self.carregar_preferencias()
        self.segmento = self._preferencias.get("segmento", SISTEMA_ATUAL)
        if self.segmento not in (*SISTEMAS, "favoritos"):
            self.segmento = SISTEMA_ATUAL

        self.configurar_janela()
        montar_interface(self)      # desenho da interface em interface.py
        self.busca.installEventFilter(self)
        self.timer_alturas = QTimer(self)
        self.timer_alturas.setSingleShot(True)
        self.timer_alturas.timeout.connect(self.ajustar_alturas)
        self.botoes_segmento[self.segmento].setChecked(True)
        self.aplicar_tema(self._preferencias.get("tema", TEMA_PADRAO), avisar=False)
        self.atualizar_listas()
        self.redefinir_status()
        self.criar_atalhos()
        self.busca.setFocus()

    def criar_atalhos(self):
        """Ctrl+F / Ctrl+L focam a busca, Ctrl+N abre o cadastro,
        Ctrl+1/2/3 trocam de aba."""
        for tecla in ("Ctrl+F", "Ctrl+L"):
            QShortcut(QKeySequence(tecla), self, activated=self.focar_busca)
        QShortcut(QKeySequence("Ctrl+N"), self, activated=self.adicionar_comando)
        for numero, chave in enumerate(self.botoes_segmento, start=1):
            QShortcut(
                QKeySequence(f"Ctrl+{numero}"),
                self,
                activated=lambda c=chave: self.trocar_segmento(c),
            )

    def focar_busca(self):
        self.busca.setFocus()
        self.busca.selectAll()

    # ------------------------------------------------------------------ #
    # Janela flutuante
    # ------------------------------------------------------------------ #
    def configurar_janela(self):
        """Aplica os flags que transformam o app em um overlay discreto."""
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint      # sem borda/nome de janela
            | Qt.WindowType.WindowStaysOnTopHint   # sempre no topo
            | Qt.WindowType.Tool                   # não aparece na barra de tarefas
        )
        # Fundo transparente + opacidade: o terminal continua legível atrás.
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setMouseTracking(True)
        self.setWindowOpacity(0.97)
        self.setMinimumSize(380, 420)
        self.resize(460, 560)

        tela = QGuiApplication.primaryScreen()
        if tela is not None:
            area = tela.availableGeometry()
            self.move(area.right() - self.width() - 24, area.top() + 24)

    def aplicar_tema(self, nome, avisar=True):
        """Aplica o QSS do tema, marca no menu e lembra a escolha."""
        if nome not in nomes_dos_temas():
            nome = TEMA_PADRAO
        self.setStyleSheet(folha_de_estilo(nome))
        sincronizar_tema(self, nome)
        if hasattr(self, "timer_alturas"):
            self.timer_alturas.start(0)   # fontes mudam de tamanho entre temas
        self.tema_atual = nome
        self.salvar_preferencia("tema", nome)
        if avisar:
            self.mostrar_status(f"Tema: {nome}", 1800)

    # ------------------------------------------------------------------ #
    # Preferências
    # ------------------------------------------------------------------ #
    def carregar_preferencias(self):
        try:
            with CAMINHO_PREFERENCIAS.open("r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            return dados if isinstance(dados, dict) else {}
        except (OSError, json.JSONDecodeError):
            return {}

    def salvar_preferencia(self, chave, valor):
        if self._preferencias.get(chave) == valor:
            return
        self._preferencias[chave] = valor
        try:
            CAMINHO_PREFERENCIAS.parent.mkdir(parents=True, exist_ok=True)
            with CAMINHO_PREFERENCIAS.open("w", encoding="utf-8") as arquivo:
                json.dump(self._preferencias, arquivo, ensure_ascii=False, indent=2)
        except OSError as erro:
            print(f"[Lily] Não foi possível salvar preferências: {erro}")

    # ------------------------------------------------------------------ #
    # Leitura e escrita dos comandos
    # ------------------------------------------------------------------ #
    def carregar_comandos(self):
        """Lê o JSON do disco (cada atualização recarrega o arquivo)."""
        try:
            with CAMINHO_COMANDOS.open("r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except (OSError, json.JSONDecodeError) as erro:
            print(f"[Lily] Não foi possível ler comandos.json: {erro}")
            return []

    def salvar_comandos(self, comandos):
        """Grava a lista inteira de volta no JSON com acentos preservados."""
        try:
            with CAMINHO_COMANDOS.open("w", encoding="utf-8") as arquivo:
                json.dump(comandos, arquivo, ensure_ascii=False, indent=2)
                arquivo.write("\n")
            return True
        except OSError as erro:
            print(f"[Lily] Não foi possível salvar comandos.json: {erro}")
            QMessageBox.warning(
                self, "Erro ao salvar", f"Não foi possível gravar comandos.json:\n{erro}"
            )
            return False

    # ------------------------------------------------------------------ #
    # Filtro e lista
    # ------------------------------------------------------------------ #
    def comandos_do_segmento(self, segmento):
        """Comandos de uma aba, sem busca: os próprios primeiro, "ambos" depois."""
        if segmento == "favoritos":
            return [c for c in self._comandos if c.get("favorito", False)]
        proprios = [c for c in self._comandos if c.get("sistema", "linux") == segmento]
        ambos = [c for c in self._comandos if c.get("sistema") == "ambos"]
        return proprios + ambos

    def filtrar_comandos(self, comandos, termo):
        """Comandos que batem com a busca, do mais ao menos relevante."""
        return buscar(comandos, termo)

    def trocar_segmento(self, segmento):
        self.segmento = segmento
        self.botoes_segmento[segmento].setChecked(True)
        self.salvar_preferencia("segmento", segmento)
        self.atualizar_listas()
        self.busca.setFocus()

    def atualizar_listas(self):
        """Recarrega o JSON e reconstrói a lista da aba atual."""
        self._comandos = self.carregar_comandos()
        self._favoritos = self.comandos_do_segmento("favoritos")

        for chave, botao in self.botoes_segmento.items():
            nome = botao.text().split("   ")[0]
            botao.setText(f"{nome}   {len(self.comandos_do_segmento(chave))}")

        base = self.comandos_do_segmento(self.segmento)
        termo = self.busca.text()
        achados = self.filtrar_comandos(base, termo)
        self.contador.setText(f"{len(achados)} de {len(base)}" if termo.strip() else "")
        self.preencher_lista(achados, termo)

    def preencher_lista(self, comandos, termo):
        """Preenche a lista agrupando por categoria (ordem de 1ª aparição)."""
        lista = self.lista
        lista.setUpdatesEnabled(False)
        lista.clear()

        if not comandos:
            if self.segmento == "favoritos" and not termo.strip():
                vazio = EstadoVazio(
                    "Nenhum favorito ainda",
                    "Clique na ☆ de um comando para guardá-lo aqui.",
                )
            else:
                vazio = EstadoVazio(
                    "Nada encontrado",
                    "Tente outro termo, outra aba ou cadastre com Ctrl+N.",
                )
            item = QListWidgetItem()
            item.setFlags(Qt.ItemFlag.NoItemFlags)
            item.setSizeHint(vazio.sizeHint())
            lista.addItem(item)
            lista.setItemWidget(item, vazio)
            lista.setUpdatesEnabled(True)
            self.atualizar_exemplo()
            return

        buscando = bool(termo.strip())
        grupos = {}
        if buscando:
            # Busca: uma lista só, na ordem de relevância.
            grupos["melhores resultados"] = comandos
        else:
            for dados in comandos:
                grupos.setdefault(dados.get("categoria", "geral") or "geral", []).append(dados)

        mostrar_sistema = self.segmento == "favoritos"
        for categoria, itens in grupos.items():
            cabecalho = CabecalhoGrupo(categoria, len(itens))
            item = QListWidgetItem()
            item.setFlags(Qt.ItemFlag.NoItemFlags)
            item.setSizeHint(cabecalho.sizeHint())
            lista.addItem(item)
            lista.setItemWidget(item, cabecalho)

            for dados in itens:
                item = QListWidgetItem()
                item.setData(Qt.ItemDataRole.UserRole, dados.get("comando", ""))
                linha = ItemComando(
                    dados, self.alternar_favorito, mostrar_sistema, buscando
                )
                item.setSizeHint(linha.sizeHint())
                lista.addItem(item)
                lista.setItemWidget(item, linha)

        self.ajustar_alturas()
        lista.setUpdatesEnabled(True)
        self.selecionar(self._proximo_selecionavel(-1, 1))

    def ajustar_alturas(self):
        """Altura exata de cada linha para a largura atual da lista.

        O sizeHint de um QLabel com quebra de linha não conhece a largura
        real, então as linhas ficavam altas demais; aqui a altura é medida
        com heightForWidth depois que o estilo do tema foi aplicado.
        """
        lista = self.lista
        largura = max(120, lista.viewport().width() - 4)
        for i in range(lista.count()):
            item = lista.item(i)
            widget = lista.itemWidget(item)
            if widget is None:
                continue
            for filho in widget.findChildren(QWidget):
                filho.ensurePolished()
            widget.ensurePolished()
            altura = widget.layout().heightForWidth(largura)
            if altura <= 0:
                altura = widget.sizeHint().height()
            item.setSizeHint(QSize(largura, altura))

    def resizeEvent(self, evento):
        super().resizeEvent(evento)
        if hasattr(self, "timer_alturas"):
            self.timer_alturas.start(60)

    # ------------------------------------------------------------------ #
    # Seleção e teclado
    # ------------------------------------------------------------------ #
    def _proximo_selecionavel(self, linha, passo):
        """Próxima linha com comando (pula cabeçalhos), ou -1."""
        linha += passo
        while 0 <= linha < self.lista.count():
            if self.lista.item(linha).data(Qt.ItemDataRole.UserRole):
                return linha
            linha += passo
        return -1

    def selecionar(self, linha):
        if linha < 0:
            self.lista.setCurrentRow(-1)
            self.atualizar_exemplo()
            return
        self.lista.setCurrentRow(linha)
        if linha == self._proximo_selecionavel(-1, 1):
            self.lista.scrollToTop()
        else:
            self.lista.scrollToItem(self.lista.item(linha))

    def mover_selecao(self, passo):
        atual = self.lista.currentRow()
        destino = self._proximo_selecionavel(atual, passo)
        if destino >= 0:
            self.selecionar(destino)

    def dados_do_item(self, item):
        comando = item.data(Qt.ItemDataRole.UserRole) if item else None
        if not comando:
            return None
        return next((c for c in self._comandos if c.get("comando") == comando), None)

    def atualizar_exemplo(self):
        """Mostra o exemplo do comando selecionado no painel de baixo."""
        dados = self.dados_do_item(self.lista.currentItem())
        if not dados:
            self.texto_exemplo.setText("Selecione um comando para ver um exemplo.")
            self.texto_exemplo.setProperty("vazio", True)
        else:
            exemplo = dados.get("exemplo", "").strip() or dados.get("comando", "")
            prompt = PROMPT.get(dados.get("sistema", "linux"), "$")
            if self.segmento == "windows" and dados.get("sistema") == "ambos":
                prompt = PROMPT["windows"]
            self.texto_exemplo.setText(f"{prompt} {exemplo}")
            self.texto_exemplo.setProperty("vazio", False)
        self.texto_exemplo.style().unpolish(self.texto_exemplo)
        self.texto_exemplo.style().polish(self.texto_exemplo)

    def eventFilter(self, objeto, evento):
        """Setas, Enter e foco da busca."""
        if objeto is self.busca:
            tipo = evento.type()
            if tipo in (QEvent.Type.FocusIn, QEvent.Type.FocusOut):
                self.caixa_busca.setProperty("foco", tipo == QEvent.Type.FocusIn)
                self.caixa_busca.style().unpolish(self.caixa_busca)
                self.caixa_busca.style().polish(self.caixa_busca)
            elif tipo == QEvent.Type.KeyPress:
                tecla = evento.key()
                if tecla == Qt.Key.Key_Down:
                    self.mover_selecao(1)
                    return True
                if tecla == Qt.Key.Key_Up:
                    self.mover_selecao(-1)
                    return True
                if tecla in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                    item = self.lista.currentItem()
                    if item is not None:
                        if evento.modifiers() & Qt.KeyboardModifier.ShiftModifier:
                            self.copiar_exemplo(item)
                        else:
                            self.copiar_comando(item)
                    return True
                if tecla == Qt.Key.Key_Tab:
                    ordem = list(self.botoes_segmento)
                    proximo = ordem[(ordem.index(self.segmento) + 1) % len(ordem)]
                    self.trocar_segmento(proximo)
                    return True
        return super().eventFilter(objeto, evento)

    # ------------------------------------------------------------------ #
    # Copiar, favoritar, cadastrar
    # ------------------------------------------------------------------ #
    def _copiar(self, texto, rotulo):
        QGuiApplication.clipboard().setText(texto)
        self.mostrar_status(f"✓  {rotulo}:  {texto}", 2200)

    def copiar_comando(self, item):
        """Clique ou Enter: copia só o comando."""
        comando = item.data(Qt.ItemDataRole.UserRole)
        if comando:
            self._copiar(comando, "Copiado")

    def copiar_exemplo(self, item):
        """Duplo clique ou Shift+Enter: copia o exemplo (ou o comando)."""
        dados = self.dados_do_item(item)
        if not dados:
            return
        exemplo = dados.get("exemplo", "").strip()
        self._copiar(exemplo or dados["comando"], "Exemplo copiado" if exemplo else "Copiado")

    def mostrar_status(self, texto, duracao):
        largura = max(60, self.pilha_status.width())
        metricas = self.status.fontMetrics()
        self.status.setText(
            metricas.elidedText(texto, Qt.TextElideMode.ElideRight, largura)
        )
        self.status.setToolTip(texto)
        self.pilha_status.setCurrentWidget(self.status)
        self.timer_status.start(duracao)

    def alternar_favorito(self, comando):
        """Inverte o campo 'favorito' de um comando e salva no JSON."""
        comandos = self.carregar_comandos()
        for dados in comandos:
            if dados.get("comando") == comando:
                dados["favorito"] = not bool(dados.get("favorito", False))
                if self.salvar_comandos(comandos):
                    linha = self.lista.currentRow()
                    self.atualizar_listas()
                    if self.segmento != "favoritos" and 0 <= linha < self.lista.count():
                        self.selecionar(linha)
                    acao = "Favoritado" if dados["favorito"] else "Removido dos favoritos"
                    self.mostrar_status(f"★  {acao}:  {comando}", 1800)
                return

    def adicionar_comando(self):
        """Abre o diálogo e grava o novo comando como favorito."""
        sistema = self.segmento if self.segmento in SISTEMAS else SISTEMA_ATUAL
        dialogo = DialogoAdicionarComando(self, sistema)
        if dialogo.exec() != QDialog.DialogCode.Accepted:
            return

        dados = dialogo.dados()
        if not dados:
            return

        comandos = self.carregar_comandos()
        if any(c.get("comando") == dados["comando"] for c in comandos):
            QMessageBox.information(
                self, "Já existe", f"O comando “{dados['comando']}” já está na lista."
            )
            return
        comandos.append(dados)
        if self.salvar_comandos(comandos):
            self.trocar_segmento("favoritos")
            self.mostrar_status(f"✓  Adicionado:  {dados['comando']}", 2500)

    def redefinir_status(self):
        """Volta às dicas de teclado no rodapé."""
        self.pilha_status.setCurrentIndex(0)

    def sair(self):
        """Encerra o aplicativo imediatamente quando o X é clicado."""
        app = QApplication.instance()
        if app is not None:
            app.quit()

    # ------------------------------------------------------------------ #
    # Arrastar, redimensionar e fechar
    # ------------------------------------------------------------------ #
    def _detectar_borda(self, posicao):
        """Descobre qual borda/canto está sob o cursor."""
        esquerda = posicao.x() <= MARGEM_RESIZE
        direita = posicao.x() >= self.width() - MARGEM_RESIZE
        superior = posicao.y() <= MARGEM_RESIZE
        inferior = posicao.y() >= self.height() - MARGEM_RESIZE

        if superior and esquerda:
            return "sup_esq"
        if superior and direita:
            return "sup_dir"
        if inferior and esquerda:
            return "inf_esq"
        if inferior and direita:
            return "inf_dir"
        if esquerda:
            return "esq"
        if direita:
            return "dir"
        if superior:
            return "sup"
        if inferior:
            return "inf"
        return None

    def _iniciar_redimensionamento(self, borda, posicao_global):
        """Guarda o estado inicial para calcular o novo tamanho durante o arraste."""
        self._borda_redimensionando = borda
        self._geometria_inicial = QRect(self.geometry())
        self._posicao_inicial = posicao_global
        self.setCursor(CURSORES_BORDA[borda])

    def _atualizar_cursor(self, posicao):
        """Troca o cursor quando o mouse passa sobre uma borda redimensionável."""
        if self._arrastando:
            self.setCursor(Qt.CursorShape.SizeAllCursor)
            return
        borda = self._detectar_borda(posicao)
        if borda:
            self.setCursor(CURSORES_BORDA[borda])
        else:
            self.unsetCursor()

    def mousePressEvent(self, evento):
        """Decide entre redimensionar, arrastar ou deixar o evento com o filho."""
        posicao = evento.position().toPoint()
        filho = self.childAt(posicao)

        if evento.button() != Qt.MouseButton.LeftButton:
            super().mousePressEvent(evento)
            return

        # Botões não iniciam arraste nem redimensionamento.
        if isinstance(filho, QPushButton):
            super().mousePressEvent(evento)
            return

        if filho is self.alca_redimensionar:
            self._iniciar_redimensionamento("inf_dir", evento.globalPosition().toPoint())
            evento.accept()
            return

        borda = self._detectar_borda(posicao)
        if borda:
            self._iniciar_redimensionamento(borda, evento.globalPosition().toPoint())
            evento.accept()
            return

        if posicao.y() <= ALTURA_ARRASTE:
            self._arrastando = True
            self._offset_arraste = (
                evento.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )
            self.setCursor(Qt.CursorShape.SizeAllCursor)
            evento.accept()
            return

        super().mousePressEvent(evento)

    def mouseMoveEvent(self, evento):
        """Move ou redimensiona a janela seguindo o cursor."""
        posicao_global = evento.globalPosition().toPoint()

        if self._borda_redimensionando:
            borda = self._borda_redimensionando
            geo = QRect(self._geometria_inicial)
            dx = posicao_global.x() - self._posicao_inicial.x()
            dy = posicao_global.y() - self._posicao_inicial.y()

            if "esq" in borda:
                geo.setLeft(min(geo.right() - self.minimumWidth(), geo.left() + dx))
            if "dir" in borda:
                geo.setRight(max(geo.left() + self.minimumWidth(), geo.right() + dx))
            if "sup" in borda:
                geo.setTop(min(geo.bottom() - self.minimumHeight(), geo.top() + dy))
            if "inf" in borda:
                geo.setBottom(max(geo.top() + self.minimumHeight(), geo.bottom() + dy))

            self.setGeometry(geo)
            evento.accept()
            return

        if self._arrastando and self._offset_arraste is not None:
            self.move(posicao_global - self._offset_arraste)
            evento.accept()
            return

        self._atualizar_cursor(evento.position().toPoint())
        super().mouseMoveEvent(evento)

    def mouseReleaseEvent(self, evento):
        """Encerra o arraste/redimensionamento."""
        self._arrastando = False
        self._offset_arraste = None
        self._borda_redimensionando = None
        self._geometria_inicial = None
        self._posicao_inicial = None
        self.unsetCursor()
        super().mouseReleaseEvent(evento)

    def wheelEvent(self, evento):
        """Roda do mouse sobre o cabeçalho controla a transparência."""
        if evento.position().toPoint().y() <= ALTURA_ARRASTE:
            delta = -0.05 if evento.angleDelta().y() > 0 else 0.05
            nova_opacidade = min(1.0, max(0.45, self.windowOpacity() + delta))
            self.setWindowOpacity(nova_opacidade)
            self.mostrar_status(f"opacidade {int(nova_opacidade * 100)}%", 1500)
            evento.accept()
            return
        super().wheelEvent(evento)

    def keyPressEvent(self, evento):
        """Esc limpa a busca; com a busca vazia, fecha o programa."""
        if evento.key() == Qt.Key.Key_Escape:
            if self.busca.text():
                self.busca.clear()
            else:
                self.sair()
            return
        super().keyPressEvent(evento)


if __name__ == "__main__":
    preparar_pasta_dados()
    app = QApplication(sys.argv)
    app.setApplicationName("Lily Terminal Assistant")
    app.setDesktopFileName("lily.terminal_assistant")
    app.setWindowIcon(carregar_icone())
    janela = AssistenteFlutuante()
    janela.show()
    sys.exit(app.exec())

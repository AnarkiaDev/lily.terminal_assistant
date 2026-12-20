#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Desenho da interface do Lily Terminal Assistant.

Aqui só se montam widgets e se ligam sinais; a lógica (busca, favoritos,
JSON, teclado, mouse) fica em main.py.

Layout:
    cabeçalho   logo · título ··········· tema ▾ · fechar
    busca       ⌕ campo de busca ··········· contador · atalho
    segmentos   [ Linux ] [ Windows ] [ ★ Favoritos ]
    lista       comandos agrupados por categoria
    exemplo     exemplo do comando selecionado
    rodapé      dicas de teclado / aviso ········ + Novo comando
"""

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QActionGroup, QColor, QIcon, QPainter, QPixmap
from PyQt6.QtWidgets import (
    QButtonGroup,
    QComboBox,
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMenu,
    QMessageBox,
    QPushButton,
    QSizePolicy,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from apoio import abrir_apoio
from temas import cores_do_tema, nomes_dos_temas

# Segmentos (abas) da lista: chave interna -> rótulo.
# Comandos com "sistema": "ambos" aparecem em Linux e Windows; sem o campo,
# são de Linux.
SISTEMAS = ("linux", "windows")
SEGMENTOS = {
    "linux": "Linux",
    "windows": "Windows",
    "favoritos": "★  Favoritos",
}

ROTULO_SISTEMA = {
    "linux": "Linux",
    "windows": "Windows",
    "ambos": "Linux + Windows",
}

PROMPT = {"windows": "C:\\>", "linux": "$", "ambos": "$"}


# --------------------------------------------------------------------------- #
# Linhas da lista
# --------------------------------------------------------------------------- #
class ItemComando(QWidget):
    """Linha da lista: comando, selo de sistema, estrela e descrição."""

    def __init__(self, dados, ao_alternar_favorito, mostrar_sistema=False,
                 mostrar_categoria=False):
        super().__init__()
        self.setObjectName("item_comando")

        comando = dados.get("comando", "")
        descricao = dados.get("descricao", "")
        sistema = dados.get("sistema", "linux")
        favorito = bool(dados.get("favorito", False))

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 7, 6, 8)
        layout.setSpacing(2)

        topo = QHBoxLayout()
        topo.setContentsMargins(0, 0, 0, 0)
        topo.setSpacing(6)

        rotulo_comando = QLabel(comando)
        rotulo_comando.setObjectName("texto_comando")
        rotulo_comando.setTextFormat(Qt.TextFormat.PlainText)
        topo.addWidget(rotulo_comando, 1)

        # Na busca a lista não tem grupos: a categoria vira um selo.
        if mostrar_categoria and dados.get("categoria"):
            selo_categoria = QLabel(dados["categoria"])
            selo_categoria.setObjectName("selo")
            topo.addWidget(selo_categoria, 0, Qt.AlignmentFlag.AlignVCenter)

        # Nas abas de sistema só "ambos" ganha selo; nos favoritos, todos.
        if sistema == "ambos" or mostrar_sistema:
            selo = QLabel(ROTULO_SISTEMA.get(sistema, sistema))
            selo.setObjectName("selo")
            topo.addWidget(selo, 0, Qt.AlignmentFlag.AlignVCenter)

        self.estrela = QPushButton("★" if favorito else "☆")
        self.estrela.setObjectName("estrela")
        self.estrela.setProperty("ativo", favorito)
        self.estrela.setFixedSize(22, 20)
        self.estrela.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.estrela.setCursor(Qt.CursorShape.PointingHandCursor)
        self.estrela.setToolTip("Remover dos favoritos" if favorito else "Favoritar")
        self.estrela.clicked.connect(lambda: ao_alternar_favorito(comando))
        topo.addWidget(self.estrela, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addLayout(topo)

        rotulo_descricao = QLabel(descricao)
        rotulo_descricao.setObjectName("texto_descricao")
        rotulo_descricao.setWordWrap(True)
        layout.addWidget(rotulo_descricao)


class CabecalhoGrupo(QWidget):
    """Título de categoria dentro da lista (não selecionável)."""

    def __init__(self, nome, quantidade):
        super().__init__()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 12, 10, 4)
        layout.setSpacing(6)

        titulo = QLabel(nome.upper())
        titulo.setObjectName("grupo")
        layout.addWidget(titulo)

        contagem = QLabel(str(quantidade))
        contagem.setObjectName("grupo_contagem")
        layout.addWidget(contagem)
        layout.addStretch(1)


class EstadoVazio(QWidget):
    """Mensagem centralizada quando não há nada para mostrar."""

    def __init__(self, titulo, dica):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 36, 10, 36)
        layout.setSpacing(4)

        rotulo = QLabel(titulo)
        rotulo.setObjectName("vazio_titulo")
        rotulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(rotulo)

        rotulo_dica = QLabel(dica)
        rotulo_dica.setObjectName("vazio_dica")
        rotulo_dica.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rotulo_dica.setWordWrap(True)
        layout.addWidget(rotulo_dica)


# --------------------------------------------------------------------------- #
# Diálogo "Novo comando"
# --------------------------------------------------------------------------- #
class DialogoAdicionarComando(QDialog):
    """Cadastro de um novo comando."""

    def __init__(self, parent=None, sistema="linux"):
        super().__init__(parent)
        self.setObjectName("dialogo_adicionar")
        self.setWindowTitle("Novo comando")
        self.setMinimumWidth(420)
        self.setStyleSheet(parent.styleSheet() if parent else "")
        self.novo_comando = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(4)

        titulo = QLabel("Novo comando")
        titulo.setObjectName("dialogo_titulo")
        layout.addWidget(titulo)

        subtitulo = QLabel("Ele entra direto nos seus favoritos.")
        subtitulo.setObjectName("dialogo_subtitulo")
        layout.addWidget(subtitulo)
        layout.addSpacing(12)

        self.campo_comando = self._criar_campo("Comando", "ex.: du -sh *", layout)
        self.campo_comando.setProperty("mono", True)
        self.campo_descricao = self._criar_campo(
            "Descrição", "O que ele faz, em uma frase", layout
        )
        self.campo_exemplo = self._criar_campo(
            "Exemplo (opcional)", "ex.: du -sh ~/Downloads/*", layout
        )
        self.campo_exemplo.setProperty("mono", True)

        linha = QHBoxLayout()
        linha.setSpacing(10)

        coluna_categoria = QVBoxLayout()
        coluna_categoria.setSpacing(4)
        self.campo_categoria = self._criar_campo(
            "Categoria", "ex.: arquivos", coluna_categoria
        )
        linha.addLayout(coluna_categoria, 1)

        coluna_sistema = QVBoxLayout()
        coluna_sistema.setSpacing(4)
        rotulo = QLabel("Sistema")
        rotulo.setObjectName("titulo_campo")
        coluna_sistema.addWidget(rotulo)
        self.campo_sistema = QComboBox()
        self.campo_sistema.setObjectName("campo_sistema")
        for texto, valor in (
            ("Linux", "linux"),
            ("Windows (cmd)", "windows"),
            ("Os dois", "ambos"),
        ):
            self.campo_sistema.addItem(texto, valor)
        self.campo_sistema.setCurrentIndex(max(0, self.campo_sistema.findData(sistema)))
        coluna_sistema.addWidget(self.campo_sistema)
        coluna_sistema.addSpacing(6)
        linha.addLayout(coluna_sistema, 1)
        layout.addLayout(linha)

        botoes = QHBoxLayout()
        botoes.setContentsMargins(0, 14, 0, 0)
        botoes.setSpacing(8)
        botoes.addStretch(1)

        cancelar = QPushButton("Cancelar")
        cancelar.setObjectName("secundario")
        cancelar.setCursor(Qt.CursorShape.PointingHandCursor)
        cancelar.clicked.connect(self.reject)
        botoes.addWidget(cancelar)

        salvar = QPushButton("Salvar comando")
        salvar.setObjectName("primario")
        salvar.setCursor(Qt.CursorShape.PointingHandCursor)
        salvar.setDefault(True)
        salvar.clicked.connect(self.salvar)
        botoes.addWidget(salvar)
        layout.addLayout(botoes)

    def _criar_campo(self, titulo, placeholder, layout):
        rotulo = QLabel(titulo)
        rotulo.setObjectName("titulo_campo")
        layout.addWidget(rotulo)

        campo = QLineEdit()
        campo.setObjectName("campo_texto")
        campo.setPlaceholderText(placeholder)
        layout.addWidget(campo)
        layout.addSpacing(8)
        return campo

    def salvar(self):
        comando = self.campo_comando.text().strip()
        descricao = self.campo_descricao.text().strip()

        if not comando or not descricao:
            QMessageBox.warning(
                self, "Faltam dados", "Preencha pelo menos o comando e a descrição."
            )
            return

        # Comando novo entra direto nos favoritos.
        self.novo_comando = {
            "comando": comando,
            "descricao": descricao,
            "exemplo": self.campo_exemplo.text().strip(),
            "categoria": self.campo_categoria.text().strip().lower() or "geral",
            "favorito": True,
            "sistema": self.campo_sistema.currentData(),
        }
        self.accept()

    def dados(self):
        return self.novo_comando


# --------------------------------------------------------------------------- #
# Janela principal
# --------------------------------------------------------------------------- #
def montar_interface(janela):
    """Monta cabeçalho, busca, segmentos, lista, exemplo e rodapé."""
    layout = QVBoxLayout(janela)
    layout.setContentsMargins(0, 0, 0, 0)

    janela.cartao = QFrame()
    janela.cartao.setObjectName("cartao")
    layout.addWidget(janela.cartao)

    coluna = QVBoxLayout(janela.cartao)
    coluna.setContentsMargins(14, 10, 14, 10)
    coluna.setSpacing(10)

    coluna.addWidget(_cabecalho(janela))
    coluna.addWidget(_caixa_busca(janela))
    coluna.addWidget(_segmentos(janela))

    janela.lista = QListWidget()
    janela.lista.setObjectName("resultados")
    janela.lista.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)
    janela.lista.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    janela.lista.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    janela.lista.itemClicked.connect(janela.copiar_comando)
    janela.lista.itemDoubleClicked.connect(janela.copiar_exemplo)
    janela.lista.currentItemChanged.connect(lambda *_: janela.atualizar_exemplo())
    coluna.addWidget(janela.lista, 1)

    coluna.addWidget(_painel_exemplo(janela))
    coluna.addLayout(_rodape(janela))

    janela.timer_status = QTimer(janela)
    janela.timer_status.setSingleShot(True)
    janela.timer_status.timeout.connect(janela.redefinir_status)
    return janela


def _cabecalho(janela):
    cabecalho = QFrame()
    cabecalho.setObjectName("cabecalho")
    cabecalho.setFixedHeight(28)
    linha = QHBoxLayout(cabecalho)
    linha.setContentsMargins(0, 0, 0, 0)
    linha.setSpacing(8)

    janela.logo = QLabel(">_")
    janela.logo.setObjectName("logo")
    janela.logo.setFixedSize(24, 24)
    janela.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
    linha.addWidget(janela.logo)

    titulo = QLabel("Lily")
    titulo.setObjectName("titulo")
    linha.addWidget(titulo)

    subtitulo = QLabel("Terminal Assistant")
    subtitulo.setObjectName("subtitulo")
    linha.addWidget(subtitulo)
    linha.addStretch(1)

    janela.botao_tema = QPushButton("Tema")
    janela.botao_tema.setObjectName("botao_tema")
    janela.botao_tema.setCursor(Qt.CursorShape.PointingHandCursor)
    janela.botao_tema.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    janela.botao_tema.setToolTip("Trocar o tema")
    janela.menu_temas = QMenu(janela.botao_tema)
    janela.menu_temas.setObjectName("menu_temas")
    grupo = QActionGroup(janela.menu_temas)
    grupo.setExclusive(True)
    janela.acoes_tema = {}
    for nome in nomes_dos_temas():
        acao = janela.menu_temas.addAction(_amostra(cores_do_tema(nome)), nome)
        acao.setCheckable(True)
        acao.triggered.connect(lambda _marcado, n=nome: janela.aplicar_tema(n))
        grupo.addAction(acao)
        janela.acoes_tema[nome] = acao
    janela.botao_tema.setMenu(janela.menu_temas)
    linha.addWidget(janela.botao_tema)

    # Apoio ao Lily: só um ícone discreto, sem lembrete. Esta janela flutua
    # por cima do terminal e um popup aqui atrapalharia.
    janela.botao_apoio = QPushButton("☕")
    janela.botao_apoio.setObjectName("apoio")
    janela.botao_apoio.setFixedSize(24, 24)
    janela.botao_apoio.setCursor(Qt.CursorShape.PointingHandCursor)
    janela.botao_apoio.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    janela.botao_apoio.setToolTip("Apoiar o Lily: ele é grátis e feito por uma pessoa só")
    janela.botao_apoio.clicked.connect(abrir_apoio)
    linha.addWidget(janela.botao_apoio)

    janela.botao_fechar = QPushButton("✕")
    janela.botao_fechar.setObjectName("fechar")
    janela.botao_fechar.setFixedSize(24, 24)
    janela.botao_fechar.setCursor(Qt.CursorShape.PointingHandCursor)
    janela.botao_fechar.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    janela.botao_fechar.setToolTip("Fechar (Esc)")
    janela.botao_fechar.clicked.connect(janela.sair)
    linha.addWidget(janela.botao_fechar)
    return cabecalho


def _caixa_busca(janela):
    janela.caixa_busca = QFrame()
    janela.caixa_busca.setObjectName("caixa_busca")
    janela.caixa_busca.setProperty("foco", False)
    janela.caixa_busca.setFixedHeight(38)
    linha = QHBoxLayout(janela.caixa_busca)
    linha.setContentsMargins(10, 0, 8, 0)
    linha.setSpacing(8)

    icone = QLabel("⌕")
    icone.setObjectName("icone_busca")
    linha.addWidget(icone)

    janela.busca = QLineEdit()
    janela.busca.setObjectName("busca")
    janela.busca.setPlaceholderText("Buscar comando, descrição ou categoria")
    janela.busca.textChanged.connect(lambda _texto: janela.atualizar_listas())
    linha.addWidget(janela.busca, 1)

    janela.contador = QLabel("")
    janela.contador.setObjectName("contador")
    linha.addWidget(janela.contador)

    tecla = QLabel("Ctrl F")
    tecla.setObjectName("tecla")
    tecla.setFixedHeight(18)
    linha.addWidget(tecla, 0, Qt.AlignmentFlag.AlignVCenter)
    return janela.caixa_busca


def _segmentos(janela):
    moldura = QFrame()
    moldura.setObjectName("segmentos")
    linha = QHBoxLayout(moldura)
    linha.setContentsMargins(3, 3, 3, 3)
    linha.setSpacing(3)

    janela.grupo_segmentos = QButtonGroup(janela)
    janela.grupo_segmentos.setExclusive(True)
    janela.botoes_segmento = {}
    for chave, rotulo in SEGMENTOS.items():
        botao = QPushButton(rotulo)
        botao.setObjectName("segmento")
        botao.setCheckable(True)
        botao.setCursor(Qt.CursorShape.PointingHandCursor)
        botao.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        botao.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        botao.clicked.connect(lambda _marcado, c=chave: janela.trocar_segmento(c))
        janela.grupo_segmentos.addButton(botao)
        janela.botoes_segmento[chave] = botao
        linha.addWidget(botao)
    return moldura


def _painel_exemplo(janela):
    painel = QFrame()
    painel.setObjectName("painel_exemplo")
    coluna = QVBoxLayout(painel)
    coluna.setContentsMargins(10, 7, 10, 8)
    coluna.setSpacing(3)

    topo = QHBoxLayout()
    topo.setSpacing(6)
    titulo = QLabel("EXEMPLO")
    titulo.setObjectName("exemplo_titulo")
    topo.addWidget(titulo)
    topo.addStretch(1)
    dica = QLabel("duplo clique ou ⇧↵ copia")
    dica.setObjectName("exemplo_dica")
    topo.addWidget(dica)
    coluna.addLayout(topo)

    janela.texto_exemplo = QLabel("")
    janela.texto_exemplo.setObjectName("texto_exemplo")
    janela.texto_exemplo.setTextFormat(Qt.TextFormat.PlainText)
    janela.texto_exemplo.setTextInteractionFlags(
        Qt.TextInteractionFlag.TextSelectableByMouse
    )
    coluna.addWidget(janela.texto_exemplo)
    janela.painel_exemplo = painel
    return painel


def _rodape(janela):
    rodape = QHBoxLayout()
    rodape.setContentsMargins(0, 0, 0, 0)
    rodape.setSpacing(6)

    # Página 0: dicas de teclado. Página 1: aviso temporário ("Copiado").
    janela.pilha_status = QStackedWidget()
    janela.pilha_status.setSizePolicy(
        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed
    )

    dicas = QWidget()
    linha = QHBoxLayout(dicas)
    linha.setContentsMargins(0, 0, 0, 0)
    linha.setSpacing(5)
    for tecla, acao in (("↑↓", "navegar"), ("↵", "copiar"), ("⇧↵", "exemplo")):
        rotulo_tecla = QLabel(tecla)
        rotulo_tecla.setObjectName("tecla")
        rotulo_tecla.setFixedHeight(18)
        linha.addWidget(rotulo_tecla, 0, Qt.AlignmentFlag.AlignVCenter)
        rotulo_acao = QLabel(acao)
        rotulo_acao.setObjectName("dica")
        linha.addWidget(rotulo_acao)
        linha.addSpacing(6)
    linha.addStretch(1)
    janela.pilha_status.addWidget(dicas)

    janela.status = QLabel("")
    janela.status.setObjectName("status")
    janela.pilha_status.addWidget(janela.status)
    rodape.addWidget(janela.pilha_status, 1)

    janela.botao_adicionar = QPushButton("+  Novo comando")
    janela.botao_adicionar.setObjectName("adicionar")
    janela.botao_adicionar.setCursor(Qt.CursorShape.PointingHandCursor)
    janela.botao_adicionar.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    janela.botao_adicionar.setToolTip("Cadastrar comando (Ctrl+N)")
    janela.botao_adicionar.clicked.connect(janela.adicionar_comando)
    rodape.addWidget(janela.botao_adicionar)

    janela.alca_redimensionar = QLabel("⌟")
    janela.alca_redimensionar.setObjectName("alca_redimensionar")
    janela.alca_redimensionar.setFixedSize(12, 14)
    janela.alca_redimensionar.setCursor(Qt.CursorShape.SizeFDiagCursor)
    rodape.addWidget(janela.alca_redimensionar, 0, Qt.AlignmentFlag.AlignBottom)
    return rodape


def _amostra(cores, tamanho=16):
    """Ícone do tema: quadradinho com a cor de fundo e um ponto do destaque."""
    pix = QPixmap(tamanho, tamanho)
    pix.fill(Qt.GlobalColor.transparent)
    pintor = QPainter(pix)
    pintor.setRenderHint(QPainter.RenderHint.Antialiasing)
    pintor.setPen(QColor(cores["borda"]))
    pintor.setBrush(QColor(cores["fundo"]))
    pintor.drawRoundedRect(0, 0, tamanho - 1, tamanho - 1, 4, 4)
    pintor.setPen(Qt.PenStyle.NoPen)
    pintor.setBrush(QColor(cores["destaque"]))
    raio = tamanho // 4
    centro = (tamanho - 1) / 2
    pintor.drawEllipse(int(centro - raio), int(centro - raio), raio * 2, raio * 2)
    pintor.end()
    return QIcon(pix)


def sincronizar_tema(janela, nome):
    """Marca o tema ativo no menu de temas."""
    acao = getattr(janela, "acoes_tema", {}).get(nome)
    if acao is not None:
        acao.setChecked(True)

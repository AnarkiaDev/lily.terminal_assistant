# -*- mode: python ; coding: utf-8 -*-
"""
Build Windows do Lily Terminal Assistant (PyInstaller, um .exe só).

Uso (no Windows):
    pyinstaller build_windows.spec

O comandos.json e os ícones vão dentro do .exe. Na primeira vez que abre,
o app copia a lista de comandos para %APPDATA%\\Lily\\terminal_assistant,
onde ficam também as preferências.
"""

from pathlib import Path

PROJECT_DIR = Path(SPECPATH).resolve()

datas = [(str(PROJECT_DIR / "comandos.json"), ".")]
for nome in ("lily_terminal.svg", "lily_terminal.png"):
    datas.append((str(PROJECT_DIR / "icones" / nome), "icones"))

a = Analysis(
    [str(PROJECT_DIR / "main.py")],
    pathex=[str(PROJECT_DIR)],
    datas=datas,
    hiddenimports=["interface", "temas", "apoio"],
    excludes=["tkinter"],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="Lily-Terminal-Assistant",
    console=False,
    upx=False,
    icon=str(PROJECT_DIR / "icones" / "lily_terminal.ico"),
)

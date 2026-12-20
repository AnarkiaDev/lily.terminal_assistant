#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Temas do Lily Terminal Assistant.

Cada tema é uma paleta (PALETAS) aplicada sobre um único modelo de QSS
(MODELO_QSS). As folhas originais do lily.player ficam guardadas logo
abaixo só como referência: não são mais coladas na frente do QSS do
assistente, porque seus seletores genéricos (QWidget, QPushButton,
#cabecalho...) vazavam para os widgets daqui.
"""

from string import Template

# ---------------------------------------------------------------------------
# Temas importados do lily.player (QSS original, mantido integralmente).
# ---------------------------------------------------------------------------

TEMA_PLAYER_BOCCHI = """
QMainWindow, QWidget {
    background-color: #2B1B24;
    color: #F5EDF0;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #2B1B24;
}

QFrame#cabecalho {
    background-color: #2B1B24;
    border: none;
    border-bottom: 2px dotted #D89AAF;
    border-radius: 0px;
}

QLabel#logo {
    color: #F5EDF0;
    font-size: 22px;
    font-weight: bold;
}

QLabel#relogio {
    color: #F5EDF0;
    background-color: #3A2430;
    border: 2px dotted #D89AAF;
    border-radius: 12px;
    padding: 4px 12px;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #3A2430;
    border: 3px dotted #D89AAF;
    border-radius: 0px;
    color: #F5EDF0;
    font-size: 24px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 14px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #F5EDF0;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #8E4F68;
    color: #FFF5F5;
    border: 2px dotted #D89AAF;
    border-radius: 8px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #FFB6C1;
    color: #F5EDF0;
    border: 2px solid #C98AA3;
    border-radius: 18px;
    padding: 8px 18px;
    font-weight: bold;
}

QPushButton#botaoControle {
    border-radius: 22px;
    padding: 12px 26px;
    font-size: 15px;
}

QPushButton#botaoAuxiliar {
    border-radius: 16px;
    padding: 7px 16px;
    font-size: 12px;
}

QPushButton#botaoMinimizar {
    border-radius: 12px;
    padding: 6px 12px;
    font-size: 12px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FF9EB5;
    color: #FFF5F5;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FF8FAB;
    color: #FFF5F5;
}

QPushButton:disabled {
    color: #C9A7B4;
    border-color: #C9A7B4;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    border-bottom: none;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    padding: 7px 18px;
}

QTabBar::tab:selected {
    background-color: #8E4F68;
    color: #FFF5F5;
}

QTabBar::tab:hover {
    background-color: #4A2E3B;
    color: #F5EDF0;
}

QListWidget {
    background-color: #3E2723;
    color: #F5EDF0;
    border: 3px dotted #D89AAF;
    border-radius: 14px;
    outline: none;
    padding: 4px;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #4A2E3B;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #8E4F68;
    color: #FFF5F5;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #3A2430;
    border: 2px dotted #D89AAF;
    border-radius: 4px;
}

QSlider::sub-page:horizontal {
    background-color: #FFB6C1;
    border-radius: 4px;
}

QSlider::handle:horizontal {
    background-color: #FFB6C1;
    border: 2px solid #2B1B24;
    width: 18px;
    margin: -7px 0;
    border-radius: 9px;
}

QComboBox {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    border-radius: 10px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #3E2723;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    selection-background-color: #8E4F68;
    selection-color: #FFF5F5;
    outline: none;
}

QStatusBar {
    background-color: #24161E;
    color: #F5EDF0;
    border-top: 2px dotted #D89AAF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #24161E;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #FFB6C1;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    padding: 4px;
}
"""

TEMA_PLAYER_PUNPUN = """
QMainWindow, QWidget {
    background-color: #000000;
    color: #EEEEAA;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #000000;
}

QLabel, QPushButton, QTabBar::tab, QListWidget, QListWidget::item,
QComboBox, QComboBox QAbstractItemView, QStatusBar, QToolTip {
    text-transform: uppercase;
}

QFrame#cabecalho {
    background-color: #000000;
    border: none;
    border-bottom: 1px solid #FFFFFF;
    border-radius: 0px;
}

QLabel#logo {
    color: #FFFFFF;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 21px;
    font-weight: bold;
}

QLabel#relogio {
    color: #EEEEAA;
    background-color: #000000;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
}

QLabel#capa {
    background-color: #111111;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    color: #EEEEAA;
    font-size: 22px;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 14px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #EEEEAA;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FFFFFF;
    color: #000000;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: transparent;
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 6px 12px;
    font-family: "Courier New", "Consolas", monospace;
}

QPushButton#botaoControle {
    padding: 4px 8px;
    font-size: 12px;
}

QPushButton#botaoAuxiliar {
    padding: 5px 10px;
}

QPushButton#botaoMinimizar {
    padding: 4px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #111111;
    color: #FFFFFF;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FFFFFF;
    color: #000000;
}

QPushButton:disabled {
    color: #666666;
    border-color: #666666;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #000000;
    color: #A0B0A0;
    border: none;
    border-bottom: 1px solid #FFFFFF;
    padding: 8px 18px;
    font-family: "Courier New", "Consolas", monospace;
}

QTabBar::tab:selected {
    color: #EEEEAA;
    border-bottom: 1px solid #FFFFFF;
}

QTabBar::tab:hover {
    color: #FFFFFF;
}

QListWidget {
    background-color: #111111;
    color: #A0B0A0;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    outline: none;
    font-family: "Courier New", "Consolas", monospace;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #1A1A1A;
    color: #C0C0C0;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #FFFFFF;
    color: #000000;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #333333;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #FFFFFF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #FFFFFF;
    border: 1px solid #FFFFFF;
    width: 10px;
    margin: -3px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #000000;
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 4px 8px;
    font-family: "Courier New", "Consolas", monospace;
}

QComboBox QAbstractItemView {
    background-color: #111111;
    color: #A0B0A0;
    border: 1px solid #FFFFFF;
    selection-background-color: #FFFFFF;
    selection-color: #000000;
    outline: none;
    font-family: "Courier New", "Consolas", monospace;
}

QStatusBar {
    background-color: #000000;
    color: #EEEEAA;
    border-top: 1px solid #FFFFFF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 10px;
    margin: 0px;
    border: 1px solid #FFFFFF;
}

QScrollBar::handle:vertical {
    background-color: #FFFFFF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #111111;
    color: #EEEEAA;
    border: 1px solid #FFFFFF;
    padding: 4px;
    font-family: "Courier New", "Consolas", monospace;
}
"""

TEMA_PLAYER_HOTLINE = """
QMainWindow, QWidget {
    background-color: #1A0B2E;
    color: #FF00FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #1A0B2E;
}

QFrame#cabecalho {
    background-color: #1A0B2E;
    border: none;
    border-bottom: 2px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #240F3D;
    border: 2px solid #FF00FF;
}

QFrame#topoHotline {
    background-color: #240F3D;
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade {
    background-color: #12061F;
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade QPushButton#botaoControle {
    background-color: #240F3D;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-radius: 0px;
    padding: 8px 18px;
    font-size: 20px;
    font-weight: bold;
}

QFrame#barraHotlineArcade QPushButton#botaoControle:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
    border-color: #00FFFF;
}

QFrame#barraHotlineArcade QPushButton#botaoControle:pressed {
    background-color: #00FFFF;
    color: #1A0B2E;
    border-color: #FF00FF;
}

QWidget#paginaHotline QPushButton#botaoAuxiliar {
    border: 4px solid #00FFFF;
    padding: 6px 10px;
    font-weight: bold;
}

QLabel#tituloHotline {
    background: transparent;
    border: none;
    color: #FF00FF;
    font-size: 36px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#artistaHotline {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 15px;
}

QLabel#tituloHotlinePainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
}

QComboBox#comboPlaylistHotline {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 8px;
    font-weight: bold;
}

QComboBox#comboPlaylistHotline QAbstractItemView {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    selection-background-color: #00FFFF;
    selection-color: #1A0B2E;
    outline: none;
}

QWidget#paginaHotline QTabBar::tab {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-bottom: none;
    padding: 8px 20px;
    font-size: 15px;
    font-weight: bold;
}

QWidget#paginaHotline QTabBar::tab:selected {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QWidget#paginaHotline QTabBar::tab:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QWidget#paginaHotline QListWidget {
    background-color: #12061F;
    color: #FF00FF;
    border: 4px solid #00FFFF;
    font-size: 16px;
    font-weight: bold;
}

QWidget#paginaHotline QListWidget::item {
    padding: 11px 9px;
}

QWidget#paginaHotline QListWidget::item:selected,
QWidget#paginaHotline QListWidget::item:selected:!active {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QLabel#logo {
    color: #00FFFF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #00FFFF;
    background-color: #12061F;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #12061F;
    border: 2px solid #00FFFF;
    border-radius: 0px;
    color: #FF00FF;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #FF00FF;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FFFF;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FF00FF;
    color: #1A0B2E;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #240F3D;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 12px 24px;
    font-size: 15px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 14px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QPushButton:disabled {
    color: #7A3D8F;
    border-color: #7A3D8F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QTabBar::tab:hover {
    background-color: #2B0B4A;
    color: #00FFFF;
}

QListWidget {
    background-color: #12061F;
    color: #FF00FF;
    border: 2px solid #00FFFF;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #2B0B4A;
    color: #00FFFF;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: #3A155A;
    border: 2px solid #FF00FF;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #FF00FF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #FF00FF;
    border: 2px solid #00FFFF;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #240F3D;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    selection-background-color: #00FFFF;
    selection-color: #1A0B2E;
    outline: none;
}

QStatusBar {
    background-color: #12061F;
    color: #00FFFF;
    border-top: 2px solid #FF00FF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #1A0B2E;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #FF00FF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    padding: 4px;
}
"""

TEMA_PLAYER_DDLC = """
QMainWindow, QWidget {
    background-color: #FFC0CB;
    color: #4B0082;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #FFC0CB;
}

QFrame#cabecalho {
    background-color: #FFC0CB;
    border: none;
    border-bottom: 2px solid #4B0082;
    border-radius: 0px;
}

QLabel#logo {
    color: #4B0082;
    font-size: 22px;
    font-weight: bold;
}

QLabel#relogio {
    color: #4B0082;
    background-color: #FFF0F5;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 4px 10px;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #FFF5F7;
    border: 2px solid #4B0082;
    border-radius: 0px;
    color: #4B0082;
    font-size: 22px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #4B0082;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FF6961;
    color: #FFFFFF;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #FFB6C1;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 8px 18px;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 9px 22px;
}

QPushButton#botaoAuxiliar {
    padding: 6px 12px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FFA6B9;
    color: #4B0082;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FF6961;
    color: #FFFFFF;
}

QPushButton:disabled {
    color: #9D7BB8;
    border-color: #9D7BB8;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #FFB6C1;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #4B0082;
    color: #FFFFFF;
}

QTabBar::tab:hover {
    background-color: #FFA6B9;
    color: #4B0082;
}

QListWidget {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #FFE4E9;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #FF6961;
    color: #FFFFFF;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #E6A6B2;
    border: none;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #4B0082;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #4B0082;
    border: none;
    width: 14px;
    margin: -4px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    selection-background-color: #FF6961;
    selection-color: #FFFFFF;
    outline: none;
}

QStatusBar {
    background-color: #FFC0CB;
    color: #4B0082;
    border-top: 2px solid #4B0082;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #FFC0CB;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #4B0082;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    padding: 4px;
}
"""

TEMA_PLAYER_NEON_SYNTH = """
QMainWindow, QWidget {
    background-color: #0A0A14;
    color: #E0B0FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #0A0A14;
}

QFrame#cabecalho {
    background-color: #0A0A14;
    border: none;
    border-bottom: 2px solid #E0B0FF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
}

QLabel#logo {
    color: #00FFFF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #E0B0FF;
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
    border-radius: 0px;
    color: #E0B0FF;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FFFF;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #00FFFF;
    color: #0A0A14;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #0A0A14;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 14px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #00FFFF;
    color: #0A0A14;
    border-color: #00FFFF;
}

QPushButton:disabled {
    color: #6A4C7A;
    border-color: #6A4C7A;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QTabBar::tab:hover {
    background-color: #1A1A2E;
    color: #00FFFF;
}

QListWidget {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #1A1A2E;
    color: #00FFFF;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FFFF;
    color: #0A0A14;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #1A1A2E;
    border: none;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #00FFFF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FFFF;
    border: 2px solid #E0B0FF;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    selection-background-color: #00FFFF;
    selection-color: #0A0A14;
    outline: none;
}

QStatusBar {
    background-color: #0A0A14;
    color: #E0B0FF;
    border-top: 2px solid #E0B0FF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #0A0A14;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #E0B0FF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    padding: 4px;
}
"""

TEMA_PLAYER_MATRIX = """
QMainWindow, QWidget {
    background-color: #000000;
    color: #00FF00;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #000000;
}

QFrame#cabecalho {
    background-color: #000000;
    border: none;
    border-bottom: 1px solid #00FF00;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #000000;
    border: 1px solid #00FF00;
}

QLabel#logo {
    color: #00FF00;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #00FF00;
    background-color: #000000;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #000000;
    border: 1px solid #00FF00;
    border-radius: 0px;
    color: #00FF00;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #00FF00;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FF00;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FF00;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FF00;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #003B00;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 12px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #00FF00;
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #008800;
    color: #000000;
}

QPushButton:disabled {
    color: #006600;
    border-color: #006600;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-bottom: none;
    padding: 7px 16px;
}

QTabBar::tab:selected {
    background-color: #00FF00;
    color: #000000;
}

QTabBar::tab:hover {
    background-color: #003B00;
    color: #00FF00;
}

QListWidget {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #003B00;
    color: #00FF00;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FF00;
    color: #000000;
}

QSlider::groove:horizontal {
    height: 4px;
    background-color: #002200;
    border: 1px solid #00FF00;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #00FF00;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FF00;
    border: none;
    width: 12px;
    margin: -4px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    selection-background-color: #00FF00;
    selection-color: #000000;
    outline: none;
}

QStatusBar {
    background-color: #000000;
    color: #00FF00;
    border-top: 1px solid #00FF00;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #00FF00;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    padding: 4px;
}
"""

TEMA_PLAYER_LCD = """
QMainWindow, QWidget {
    background-color: #8bac0f;
    color: #000000;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #8bac0f;
}

QFrame#cabecalho {
    background-color: #8bac0f;
    border: none;
    border-bottom: 4px solid #000000;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #8bac0f;
    border: 4px solid #000000;
}

QLabel#logo {
    color: #000000;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #000000;
    background-color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    color: #8bac0f;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #000000;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #000000;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #000000;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #000000;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #000000;
    color: #00FF00;
    border: 2px solid #000000;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 6px 14px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 7px 16px;
}

QPushButton#botaoAuxiliar {
    padding: 5px 10px;
}

QPushButton#botaoMinimizar {
    padding: 4px 8px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #A3C414;
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #000000;
    color: #8bac0f;
}

QPushButton:disabled {
    color: #556B2F;
    border-color: #556B2F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-bottom: none;
    padding: 5px 12px;
}

QTabBar::tab:selected {
    background-color: #000000;
    color: #8bac0f;
}

QTabBar::tab:hover {
    background-color: #A3C414;
    color: #000000;
}

QListWidget {
    background-color: #000000;
    color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #003300;
    color: #00FF00;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #000000;
    color: #00FF00;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: #556B2F;
    border: 4px solid #000000;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #000000;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #000000;
    border: none;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
}

QComboBox QAbstractItemView {
    background-color: #000000;
    color: #8bac0f;
    border: 4px solid #000000;
    selection-background-color: #000000;
    selection-color: #00FF00;
    outline: none;
}

QStatusBar {
    background-color: #8bac0f;
    color: #000000;
    border-top: 4px solid #000000;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #8bac0f;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #000000;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #000000;
    color: #00FF00;
    border: 2px solid #8bac0f;
    padding: 4px;
} 
"""

TEMA_PLAYER_REDBLOOD = """
	QMainWindow {
		background-color: #0a0a0a; /* Preto quase puro */
	}
	QWidget {
		color: #ff3333; /* Vermelho sangue para os textos */
		font-family: 'Courier New'; /* Fonte estilo terminal */
		font-size: 14px
	}
	QListWidget {
		background-color: #1a0000; /* Vermelho muito escuro quase preto */
		border: 14px solid #ff0000;
		padding: 5px;
	}
	QListWidget::item:selected {
		background-color: #8b0000; /* Vermelho escuro para a música selecionada */
		color: #ffffff
	}
	QPushButton {
		background-color: #330000;
		border: 1px solid #ff0000;
		color: #ff3333;
		padding: 5px 10px;
		border-radius: 2px;
	}
	QPushButton:hover {
		background-color: #ff0000;
		color: #000000; /*Texto preto no botão vermelho para dar contraste */
	}
	QSlider::groove:horizontal {
		border: 1px solid #ff0000;
		height: 8px;
		background: #1a0000;
	}
	QSlider::handle:horizontal {
		background: #ff0000;
		width: 12px;
		margin: -2px 0;
	}
	QLabel {
		color: #ff3333;
	}
"""
# ---------------------------------------------------------------------------
# Paletas
# ---------------------------------------------------------------------------
MONO = "'JetBrains Mono', 'DejaVu Sans Mono', Consolas, monospace"

PALETAS = {
    "Matrix": {
        "fundo": "#070b09", "painel": "#0c1410", "destaque": "#3ddc84",
        "borda": "#1a2e22", "texto": "#c4e3cf", "fraco": "#5c7f69",
        "selecao": "#10241a", "fonte": MONO,
    },
    "Bocchi": {
        "fundo": "#2B1B24", "painel": "#352129", "destaque": "#E8A0BA",
        "borda": "#4a2f3c", "texto": "#F5EDF0", "fraco": "#b78a9c",
        "selecao": "#432a36", "fonte": MONO,
    },
    "Oyasumi Punpun": {
        "fundo": "#0b0b0b", "painel": "#151515", "destaque": "#EEEEAA",
        "borda": "#2a2a2a", "texto": "#e8e8e8", "fraco": "#8a8a80",
        "selecao": "#222218", "fonte": MONO,
    },
    "Hotline Miami": {
        "fundo": "#1A0B2E", "painel": "#221039", "destaque": "#FF3DCB",
        "borda": "#3a1d5a", "texto": "#7ff6ff", "fraco": "#9a6fc0",
        "selecao": "#2e1450", "fonte": MONO,
    },
    "DDLC": {
        "fundo": "#fff4f7", "painel": "#ffe6ee", "destaque": "#b0306a",
        "borda": "#f2c4d4", "texto": "#3d1a40", "fraco": "#9a6a8a",
        "selecao": "#ffd6e4", "fonte": MONO,
    },
    "Neon Synth": {
        "fundo": "#0A0A14", "painel": "#10101f", "destaque": "#00e5ff",
        "borda": "#25254a", "texto": "#e0c8ff", "fraco": "#7f74a8",
        "selecao": "#17172e", "fonte": MONO,
    },
    "Matrix (player)": {
        "fundo": "#000000", "painel": "#020d02", "destaque": "#00FF00",
        "borda": "#0f3a0f", "texto": "#33ff33", "fraco": "#00a000",
        "selecao": "#002800", "fonte": MONO,
    },
    "LCD": {
        "fundo": "#9bbc0f", "painel": "#8bac0f", "destaque": "#0F380F",
        "borda": "#6f8f0f", "texto": "#0F380F", "fraco": "#306230",
        "selecao": "#8bac0f", "fonte": MONO,
    },
    "Red Blood": {
        "fundo": "#0A0A0A", "painel": "#140606", "destaque": "#ff3b3b",
        "borda": "#3a1010", "texto": "#e8c8c8", "fraco": "#9a4a4a",
        "selecao": "#2a0a0a", "fonte": MONO,
    },
}


# Fonte da interface (sans) e dos comandos (mono). As paletas acima não
# mudam: o modelo abaixo usa só as cores de cada uma.
SANS = "'Inter', 'Segoe UI', 'Noto Sans', 'Ubuntu', 'Cantarell', sans-serif"

MODELO_QSS = Template(r"""
QWidget {
    color: $texto;
    font-family: $ui;
    font-size: 12px;
    background: transparent;
}
QToolTip {
    background: $painel; color: $texto;
    border: 1px solid $borda; border-radius: 6px; padding: 5px 8px;
}

/* ---------- janela ---------- */
#cartao {
    background: $fundo;
    border: 1px solid $borda;
    border-radius: 12px;
}
#cabecalho { background: transparent; border: none; }
#logo {
    background: $destaque; color: $fundo;
    border-radius: 6px;
    font-family: $fonte; font-size: 11px; font-weight: bold;
}
#titulo { color: $texto; font-size: 13px; font-weight: 600; }
#subtitulo { color: $fraco; font-size: 12px; }
#botao_tema {
    background: transparent; color: $fraco;
    border: 1px solid transparent; border-radius: 6px;
    padding: 3px 8px; font-size: 11px;
}
#botao_tema:hover { background: $painel; border-color: $borda; color: $texto; }
#botao_tema::menu-indicator { image: none; width: 0; }
#fechar {
    background: transparent; color: $fraco;
    border: none; border-radius: 6px; font-size: 12px; padding: 0;
}
#fechar:hover { background: $painel; color: $destaque; }
#apoio {
    background: transparent; color: $fraco;
    border: none; border-radius: 6px; font-size: 12px; padding: 0;
}
#apoio:hover { background: $painel; color: $destaque; }

/* ---------- menu de temas ---------- */
QMenu {
    background: $painel; color: $texto;
    border: 1px solid $borda; border-radius: 8px; padding: 5px;
}
QMenu::item { padding: 6px 24px 6px 10px; border-radius: 5px; }
QMenu::item:selected { background: $selecao; color: $destaque; }
QMenu::icon { padding-left: 8px; }
QMenu::indicator { width: 0; }
QMenu::item:checked { color: $destaque; font-weight: 600; }

/* ---------- busca ---------- */
#caixa_busca {
    background: $painel;
    border: 1px solid $borda;
    border-radius: 8px;
}
#caixa_busca[foco="true"] { border-color: $destaque; }
#icone_busca { color: $fraco; font-size: 16px; }
#busca {
    background: transparent; border: none; padding: 0;
    font-size: 13px; color: $texto;
    selection-background-color: $destaque; selection-color: $fundo;
}
#contador { color: $fraco; font-size: 11px; }
#tecla {
    color: $fraco; background: $fundo;
    border: 1px solid $borda; border-bottom-width: 2px; border-radius: 4px;
    padding: 0 5px; font-family: $fonte; font-size: 10px;
    min-width: 12px;
}
#dica { color: $fraco; font-size: 11px; }

/* ---------- segmentos ---------- */
#segmentos {
    background: $painel;
    border: 1px solid $borda;
    border-radius: 8px;
}
#segmento {
    background: transparent; color: $fraco;
    border: 1px solid transparent; border-radius: 6px;
    padding: 5px 8px; font-size: 12px; font-weight: 500;
}
#segmento:hover { color: $texto; }
#segmento:checked {
    background: $fundo; color: $destaque;
    border-color: $borda; font-weight: 600;
}

/* ---------- lista ---------- */
QListWidget, #resultados {
    background: transparent; border: none; outline: none;
}
QListWidget::item, #resultados::item {
    background: transparent; border: none; border-radius: 8px;
    padding: 0; margin: 0 2px 1px 0; color: $texto;
}
QListWidget::item:hover, #resultados::item:hover { background: $painel; }
QListWidget::item:selected, #resultados::item:selected {
    background: $selecao;
}

#item_comando { background: transparent; }
#texto_comando {
    color: $destaque; font-family: $fonte;
    font-size: 12px; font-weight: 600;
}
#texto_descricao { color: $fraco; font-size: 11px; }
#selo {
    color: $fraco; background: transparent;
    border: 1px solid $borda; border-radius: 4px;
    padding: 0 5px; font-size: 10px;
}
#estrela {
    background: transparent; border: none; color: $borda;
    font-size: 14px; padding: 0;
}
#estrela[ativo="true"] { color: $destaque; }
#estrela:hover { color: $texto; }

#grupo { color: $fraco; font-size: 10px; font-weight: 700; }
#grupo_contagem { color: $borda; font-size: 10px; font-weight: 600; }
#vazio_titulo { color: $texto; font-size: 13px; font-weight: 600; }
#vazio_dica { color: $fraco; font-size: 11px; }

/* ---------- exemplo ---------- */
#painel_exemplo {
    background: $painel;
    border: 1px solid $borda;
    border-radius: 8px;
}
#exemplo_titulo { color: $fraco; font-size: 10px; font-weight: 700; }
#exemplo_dica { color: $fraco; font-size: 10px; }
#texto_exemplo { color: $texto; font-family: $fonte; font-size: 12px; }
#texto_exemplo[vazio="true"] { color: $fraco; font-family: $ui; font-size: 11px; }

/* ---------- rodapé ---------- */
#status { color: $destaque; font-size: 11px; font-weight: 600; }
#adicionar {
    background: transparent; color: $texto;
    border: 1px solid $borda; border-radius: 6px;
    padding: 4px 10px; font-size: 11px; font-weight: 600;
}
#adicionar:hover { border-color: $destaque; color: $destaque; }
#alca_redimensionar { color: $borda; }
#alca_redimensionar:hover { color: $destaque; }

/* ---------- diálogo ---------- */
#dialogo_adicionar { background: $fundo; }
#dialogo_titulo { color: $texto; font-size: 15px; font-weight: 600; }
#dialogo_subtitulo { color: $fraco; font-size: 11px; }
#titulo_campo { color: $fraco; font-size: 11px; font-weight: 600; }
#campo_texto, QComboBox {
    background: $painel; color: $texto;
    border: 1px solid $borda; border-radius: 6px;
    padding: 6px 8px; font-size: 12px;
    selection-background-color: $destaque; selection-color: $fundo;
}
#campo_texto[mono="true"] { font-family: $fonte; }
#campo_texto:focus, QComboBox:focus { border-color: $destaque; }
QComboBox::drop-down { border: none; width: 18px; }
QComboBox QAbstractItemView {
    background: $painel; color: $texto; border: 1px solid $borda;
    selection-background-color: $selecao; selection-color: $destaque;
    outline: none;
}
QPushButton {
    background: transparent; color: $texto;
    border: 1px solid $borda; border-radius: 6px; padding: 6px 14px;
}
QPushButton:hover { border-color: $destaque; color: $destaque; }
#secundario { color: $fraco; }
#primario {
    background: $destaque; color: $fundo;
    border-color: $destaque; font-weight: 600;
}
#primario:hover { background: $texto; border-color: $texto; color: $fundo; }
QMessageBox { background: $fundo; }

/* ---------- rolagem ---------- */
QScrollBar:vertical {
    background: transparent; width: 8px; margin: 2px 0; border: none;
}
QScrollBar::handle:vertical {
    background: $borda; min-height: 28px; border-radius: 3px;
    margin: 0 2px;
}
QScrollBar::handle:vertical:hover { background: $fraco; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background: none; }
""")


TEMAS = {
    nome: MODELO_QSS.substitute(cores, ui=SANS) for nome, cores in PALETAS.items()
}

TEMA_PADRAO = "Matrix"


def folha_de_estilo(nome=TEMA_PADRAO):
    """QSS do tema pedido; cai no padrão se o nome não existir."""
    return TEMAS.get(nome, TEMAS[TEMA_PADRAO])


def cores_do_tema(nome=TEMA_PADRAO):
    """Paleta crua do tema (usada nas amostras da aba Temas)."""
    return PALETAS.get(nome, PALETAS[TEMA_PADRAO])


def nomes_dos_temas():
    return list(TEMAS)

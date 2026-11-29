import sys

from PyQt5.QtGui import QColor, QPalette
from PyQt5.QtWidgets import QApplication


# ===================================================================
# 1. ТЕМАТИЗАЦИЯ И СИСТЕМНЫЙ АКЦЕНТ WINDOWS (DWM)
# ===================================================================
DEFAULT_ACCENT = "#D71920"

STYLE_QSS = """
/* Global Settings */
QWidget {
    background-color: #080808;
    color: #FFFFFF;
    font-family: "Monocraft", "Silkscreen", "Consolas", monospace;
    font-size: 11px;
    selection-background-color: @ACCENT@;
    selection-color: #FFFFFF;
}

QLabel {
    background-color: transparent;
}

/* Frameless Window Border */
#centralWidget {
    background-color: #080808;
    border: 1px solid #2B2B2B;
}

#volValLabel {
    color: @ACCENT@;
    font-weight: bold;
}

#rewardsGlyph {
    color: @ACCENT@;
    font-weight: bold;
}

/* Title Bar */
#titleBar {
    background-color: #0C0C0C;
    border-bottom: 1px solid #242424;
    min-height: 38px;
    max-height: 38px;
}

#titleLabel {
    font-size: 11px;
    font-weight: bold;
    color: #FFFFFF;
    letter-spacing: 1px;
    padding-left: 8px;
}

#statusBadgeLive {
    background-color: @ACCENT@;
    color: #FFFFFF;
    border: 1px solid @ACCENT@;
    border-radius: 2px;
    padding: 3px 8px;
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 1px;
}

#statusBadgeIdle {
    background-color: #161616;
    color: #888888;
    border: 1px solid #333333;
    border-radius: 2px;
    padding: 3px 8px;
    font-size: 10px;
    letter-spacing: 1px;
}

#winBtnMin, #winBtnMax, #winBtnClose {
    background-color: transparent;
    border: none;
    color: #AAAAAA;
    font-size: 13px;
    font-weight: bold;
    min-width: 38px;
    min-height: 38px;
    padding: 0px;
}

#winBtnMin:hover, #winBtnMax:hover {
    background-color: #222222;
    color: #FFFFFF;
}

#winBtnClose:hover {
    background-color: @ACCENT@;
    color: #FFFFFF;
}

/* Panels */
QWidget[class="PixelCard"] {
    background-color: #101010;
    border: 1px solid #242424;
    border-radius: 0px;
}

QLabel[class="CardHeader"], .CardHeader {
    font-size: 11px;
    font-weight: bold;
    color: #888888;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 6px;
}

/* Buttons */
QPushButton {
    background-color: #181818;
    border: 1px solid #333333;
    border-radius: 0px;
    color: #FFFFFF;
    padding: 6px 12px;
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 0.5px;
}

QPushButton:hover {
    background-color: #262626;
    border: 1px solid #777777;
    color: #FFFFFF;
}

QPushButton:pressed {
    background-color: #FFFFFF;
    border: 1px solid #FFFFFF;
    color: #000000;
}

QPushButton:disabled {
    background-color: #101010;
    border: 1px solid #202020;
    color: #444444;
}

#startBtn {
    background-color: @ACCENT@;
    border: 1px solid @ACCENT@;
    color: #FFFFFF;
    font-weight: bold;
    font-size: 11px;
    padding: 8px 14px;
}

#startBtn:hover {
    background-color: @ACCENT_HOVER@;
    border: 1px solid #FFFFFF;
}

#startBtn:pressed {
    background-color: #FFFFFF;
    color: #000000;
}

#stopBtn {
    background-color: #181818;
    border: 1px solid @ACCENT@;
    color: @ACCENT@;
    font-weight: bold;
    font-size: 11px;
    padding: 8px 14px;
}

#stopBtn:hover {
    background-color: @ACCENT@;
    color: #FFFFFF;
}

#testBtn {
    background-color: #161616;
    border: 1px solid #3A3A3A;
    color: #CCCCCC;
}

#testBtn:hover {
    border: 1px solid @ACCENT@;
    color: #FFFFFF;
}

/* Segmented Buttons */
QPushButton.SegmentBtn {
    background-color: #101010;
    border: 1px solid #242424;
    color: #777777;
    padding: 6px 14px;
    font-size: 10px;
}

QPushButton.SegmentBtn:hover {
    color: #FFFFFF;
    border: 1px solid #444444;
}

QPushButton.SegmentBtn[active="true"] {
    background-color: #FFFFFF;
    border: 1px solid #FFFFFF;
    color: #000000;
    font-weight: bold;
}

/* Inputs & ComboBox */
QLineEdit {
    background-color: #0A0A0A;
    border: 1px solid #262626;
    border-radius: 0px;
    color: #FFFFFF;
    padding: 5px 8px;
    font-size: 11px;
}

QLineEdit:focus {
    border: 1px solid @ACCENT@;
}

QLineEdit:disabled {
    background-color: #060606;
    border: 1px solid #1A1A1A;
    color: #555555;
}

QComboBox {
    background-color: #0A0A0A;
    border: 1px solid #262626;
    border-radius: 0px;
    color: #FFFFFF;
    padding: 5px 8px;
    font-size: 11px;
}

QComboBox:focus, QComboBox:hover {
    border: 1px solid @ACCENT@;
}

QComboBox::drop-down {
    border: none;
    width: 20px;
}

QComboBox::down-arrow {
    image: none;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #FFFFFF;
    margin-right: 6px;
}

QComboBox QAbstractItemView {
    background-color: #121212;
    border: 1px solid #333333;
    color: #FFFFFF;
    selection-background-color: @ACCENT@;
    selection-color: #FFFFFF;
    outline: none;
    padding: 4px;
}

/* Checkbox */
QCheckBox {
    background-color: transparent;
    spacing: 8px;
    color: #888888;
    font-size: 10px;
}

QCheckBox:hover {
    color: #FFFFFF;
}

QCheckBox::indicator {
    width: 14px;
    height: 14px;
    background-color: #0A0A0A;
    border: 1px solid #333333;
    border-radius: 0px;
}

QCheckBox::indicator:hover {
    border: 1px solid #FFFFFF;
}

QCheckBox::indicator:checked {
    background-color: #FFFFFF;
    border: 3px solid @ACCENT@;
}

/* Slider */
QSlider::groove:horizontal {
    height: 4px;
    background: #202020;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background: @ACCENT@;
}

QSlider::handle:horizontal {
    background: #FFFFFF;
    border: 1px solid #000000;
    width: 10px;
    margin-top: -6px;
    margin-bottom: -6px;
    border-radius: 0px;
}

QSlider::handle:horizontal:hover {
    background: @ACCENT_HOVER@;
}

/* Lists and Text */
QPlainTextEdit {
    background-color: #0A0A0A;
    border: 1px solid #202020;
    color: #E6E6E6;
    font-size: 11px;
    line-height: 1.4;
    padding: 8px;
}

QListWidget {
    background-color: #0A0A0A;
    border: 1px solid #202020;
    color: #FFFFFF;
    padding: 6px;
}

QListWidget::item {
    padding: 4px 6px;
    border-bottom: 1px solid #161616;
}

QListWidget::item:hover {
    background-color: #1A1A1A;
}

QListWidget::item:selected {
    background-color: @ACCENT@;
    color: #FFFFFF;
}

/* Scrollbar */
QScrollBar:vertical {
    background-color: #080808;
    width: 8px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #242424;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::handle:vertical:hover {
    background-color: @ACCENT@;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QSizeGrip {
    background: transparent;
    width: 14px;
    height: 14px;
}
"""


def get_system_accent_color(default: str = DEFAULT_ACCENT) -> str:
    """Определяет акцентный цвет Windows из реестра DWM (AccentColor или ColorizationColor)."""
    if sys.platform == 'win32':
        try:
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\DWM")
            try:
                val, _ = winreg.QueryValueEx(key, "AccentColor")
                r = val & 0xFF
                g = (val >> 8) & 0xFF
                b = (val >> 16) & 0xFF
                return f"#{r:02x}{g:02x}{b:02x}"
            except FileNotFoundError:
                val, _ = winreg.QueryValueEx(key, "ColorizationColor")
                r = (val >> 16) & 0xFF
                g = (val >> 8) & 0xFF
                b = val & 0xFF
                return f"#{r:02x}{g:02x}{b:02x}"
            finally:
                winreg.CloseKey(key)
        except Exception:
            pass

    try:
        app = QApplication.instance()
        if app:
            col = app.palette().color(QPalette.Highlight)
            if col.isValid() and col.name().lower() not in ('#000000', '#ffffff'):
                return col.name()
    except Exception:
        pass

    return default


def get_accent_hover(hex_color: str) -> str:
    c = QColor(hex_color)
    if c.isValid():
        return c.lighter(120).name()
    return hex_color


def load_stylesheet_with_accent(accent_color: str = None) -> str:
    if not accent_color:
        accent_color = get_system_accent_color()
    hover_color = get_accent_hover(accent_color)

    qss = STYLE_QSS.replace('@ACCENT@', accent_color)
    qss = qss.replace('@ACCENT_HOVER@', hover_color)
    return qss

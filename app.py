import json
import os
import sys

from PyQt5.QtGui import QFont, QFontDatabase
from PyQt5.QtWidgets import QApplication

from localization import set_language
from paths import SETTINGS_PATH, resource_path
from theme import load_stylesheet_with_accent
from window import Window


def setup_application_fonts():
    font_paths = [
        resource_path(os.path.join('assets', 'fonts', 'Monocraft.ttf')),
    ]
    loaded = []
    for p in font_paths:
        if os.path.exists(p):
            fid = QFontDatabase.addApplicationFont(p)
            fams = QFontDatabase.applicationFontFamilies(fid)
            if fams:
                loaded.extend(fams)

    font_family = 'Monocraft' if 'Monocraft' in loaded else 'monospace'
    font = QFont(font_family, 10)
    font.setStyleHint(QFont.Monospace)
    QApplication.setFont(font)


def main():
    app = QApplication(sys.argv)

    lang_pref = 'auto'
    if os.path.exists(SETTINGS_PATH):
        try:
            with open(SETTINGS_PATH, 'r', encoding='utf-8') as f:
                saved = json.load(f)
                lang_pref = saved.get('language', 'auto')
        except Exception:
            pass
    set_language(lang_pref)

    setup_application_fonts()

    qss = load_stylesheet_with_accent()
    if qss:
        app.setStyleSheet(qss)

    w = Window()
    w.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()

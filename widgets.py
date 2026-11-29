from datetime import datetime

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QCheckBox, QComboBox, QHBoxLayout, QLabel, QLineEdit, QListWidget,
    QPlainTextEdit, QPushButton, QSlider, QVBoxLayout, QWidget,
)

from localization import t
from tts import default_voice


# ===================================================================
# 4. ПОЛЬЗОВАТЕЛЬСКИЙ ИНТЕРФЕЙС (ПИКСЕЛЬНЫЙ ДИЗАЙН)
# ===================================================================
class AppTitleBar(QWidget):
    """Безрамочный заголовок с кнопками управления окном и статусом."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName('titleBar')
        self._drag_pos = None
        self._is_live = False

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 8, 0)
        layout.setSpacing(10)

        self.title_label = QLabel(t('title'))
        self.title_label.setObjectName('titleLabel')
        layout.addWidget(self.title_label)

        layout.addStretch()

        self.status_badge = QLabel(t('offline'))
        self.status_badge.setObjectName('statusBadgeIdle')
        layout.addWidget(self.status_badge)

        self.min_btn = QPushButton('—')
        self.min_btn.setObjectName('winBtnMin')
        self.min_btn.setCursor(Qt.PointingHandCursor)
        self.min_btn.clicked.connect(self._minimize_window)
        layout.addWidget(self.min_btn)

        self.max_btn = QPushButton('□')
        self.max_btn.setObjectName('winBtnMax')
        self.max_btn.setCursor(Qt.PointingHandCursor)
        self.max_btn.clicked.connect(self._toggle_maximize)
        layout.addWidget(self.max_btn)

        self.close_btn = QPushButton('✕')
        self.close_btn.setObjectName('winBtnClose')
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.clicked.connect(self._close_window)
        layout.addWidget(self.close_btn)

    def set_status(self, is_live: bool, text: str = None):
        self._is_live = is_live
        if is_live:
            self.status_badge.setText(text or t('live'))
            self.status_badge.setObjectName('statusBadgeLive')
        else:
            self.status_badge.setText(text or t('offline'))
            self.status_badge.setObjectName('statusBadgeIdle')

        self.status_badge.style().unpolish(self.status_badge)
        self.status_badge.style().polish(self.status_badge)

    def update_texts(self):
        self.title_label.setText(t('title'))
        self.set_status(self._is_live)

    def _minimize_window(self):
        w = self.window()
        if w:
            w.showMinimized()

    def _toggle_maximize(self):
        w = self.window()
        if w:
            if w.isMaximized():
                w.showNormal()
                self.max_btn.setText('□')
            else:
                w.showMaximized()
                self.max_btn.setText('❐')

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._toggle_maximize()
            event.accept()

    def _close_window(self):
        w = self.window()
        if w:
            w.close()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            w = self.window()
            handle = w.windowHandle() if w else None
            if handle and hasattr(handle, 'startSystemMove'):
                handle.startSystemMove()
                event.accept()
                return
            self._drag_pos = event.globalPos() - self.window().pos()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self._drag_pos is not None:
            self.window().move(event.globalPos() - self._drag_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self._drag_pos = None


class SegmentedSwitch(QWidget):
    tab_changed = pyqtSignal(int)

    def __init__(self, tabs, parent=None):
        super().__init__(parent)
        self.buttons = []
        self.current_index = 0

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        for i, text in enumerate(tabs):
            btn = QPushButton(text)
            btn.setProperty('class', 'SegmentBtn')
            btn.setCursor(Qt.PointingHandCursor)
            btn.setProperty('active', 'true' if i == 0 else 'false')
            btn.clicked.connect(lambda _, idx=i: self.set_index(idx))
            layout.addWidget(btn)
            self.buttons.append(btn)

    def set_index(self, index: int):
        if index == self.current_index:
            return
        self.current_index = index
        for i, btn in enumerate(self.buttons):
            is_active = (i == index)
            btn.setProperty('active', 'true' if is_active else 'false')
            btn.style().unpolish(btn)
            btn.style().polish(btn)
        self.tab_changed.emit(index)

    def update_texts(self, tabs):
        for i, text in enumerate(tabs):
            if i < len(self.buttons):
                self.buttons[i].setText(text)


class ControlsPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setProperty('class', 'PixelCard')

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(8)

        self.hdr = QLabel(t('config_controls'))
        self.hdr.setProperty('class', 'CardHeader')
        layout.addWidget(self.hdr)

        self.lang_lbl = QLabel(t('language'))
        layout.addWidget(self.lang_lbl)

        self.lang_box = QComboBox()
        self.lang_box.addItem(f"[ · ] {t('lang_system')}", 'auto')
        self.lang_box.addItem(f"[ RU ] {t('lang_ru')}", 'ru')
        self.lang_box.addItem(f"[ EN ] {t('lang_en')}", 'en')
        layout.addWidget(self.lang_box)

        layout.addSpacing(4)

        self.token_lbl = QLabel(t('oauth_token'))
        layout.addWidget(self.token_lbl)

        self.token_edit = QLineEdit()
        self.token_edit.setEchoMode(QLineEdit.Password)
        self.token_edit.setPlaceholderText(t('token_placeholder'))
        layout.addWidget(self.token_edit)

        self.remember_check = QCheckBox(t('remember_token'))
        layout.addWidget(self.remember_check)

        layout.addSpacing(4)

        self.channel_lbl = QLabel(t('twitch_channel'))
        layout.addWidget(self.channel_lbl)

        self.channel_edit = QLineEdit()
        self.channel_edit.setPlaceholderText(t('channel_placeholder'))
        layout.addWidget(self.channel_edit)

        layout.addSpacing(4)

        self.voice_ru_lbl = QLabel(t('voice_ru'))
        layout.addWidget(self.voice_ru_lbl)
        self.voice_ru_box = QComboBox()
        layout.addWidget(self.voice_ru_box)

        self.voice_en_lbl = QLabel(t('voice_en'))
        layout.addWidget(self.voice_en_lbl)
        self.voice_en_box = QComboBox()
        layout.addWidget(self.voice_en_box)

        self.voice_box = self.voice_ru_box

        layout.addSpacing(4)

        vol_header = QHBoxLayout()
        self.vol_lbl = QLabel(t('volume'))
        vol_header.addWidget(self.vol_lbl)
        vol_header.addStretch()

        self.vol_val_lbl = QLabel('25%')
        self.vol_val_lbl.setObjectName('volValLabel')
        vol_header.addWidget(self.vol_val_lbl)
        layout.addLayout(vol_header)

        self.volume_slider = QSlider(Qt.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(25)
        self.volume_slider.valueChanged.connect(lambda v: self.vol_val_lbl.setText(f'{v}%'))
        layout.addWidget(self.volume_slider)

        self.test_btn = QPushButton(t('test_voice'))
        self.test_btn.setObjectName('testBtn')
        self.test_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.test_btn)

        layout.addStretch()

        self.start_btn = QPushButton(t('start_bot'))
        self.start_btn.setObjectName('startBtn')
        self.start_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.start_btn)

    def set_voices(self, by_lang, all_voices, saved=None):
        saved = saved or {}
        for box, lang in ((self.voice_ru_box, 'ru'), (self.voice_en_box, 'en')):
            names = by_lang.get(lang) or all_voices
            box.clear()
            box.addItems(names)
            want = saved.get(lang) or default_voice(names, lang)
            idx = box.findText(want)
            box.setCurrentIndex(idx if idx >= 0 else 0)

    def update_texts(self, is_running=False):
        self.hdr.setText(t('config_controls'))
        self.lang_lbl.setText(t('language'))

        curr_data = self.lang_box.currentData()
        self.lang_box.blockSignals(True)
        self.lang_box.setItemText(0, f"[ · ] {t('lang_system')}")
        self.lang_box.setItemText(1, f"[ RU ] {t('lang_ru')}")
        self.lang_box.setItemText(2, f"[ EN ] {t('lang_en')}")
        idx = self.lang_box.findData(curr_data)
        if idx >= 0:
            self.lang_box.setCurrentIndex(idx)
        self.lang_box.blockSignals(False)

        self.token_lbl.setText(t('oauth_token'))
        self.token_edit.setPlaceholderText(t('token_placeholder'))
        self.remember_check.setText(t('remember_token'))
        self.channel_lbl.setText(t('twitch_channel'))
        self.channel_edit.setPlaceholderText(t('channel_placeholder'))
        self.voice_ru_lbl.setText(t('voice_ru'))
        self.voice_en_lbl.setText(t('voice_en'))
        self.vol_lbl.setText(t('volume'))
        self.test_btn.setText(t('test_voice'))

        if is_running:
            self.start_btn.setText(t('stop_bot'))
            self.start_btn.setObjectName('stopBtn')
        else:
            self.start_btn.setText(t('start_bot'))
            self.start_btn.setObjectName('startBtn')

        self.start_btn.style().unpolish(self.start_btn)
        self.start_btn.style().polish(self.start_btn)


class LogPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setProperty('class', 'PixelCard')

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        top_layout = QHBoxLayout()
        self.hdr = QLabel(t('live_chat_log'))
        self.hdr.setProperty('class', 'CardHeader')
        top_layout.addWidget(self.hdr)
        top_layout.addStretch()

        self.auto_scroll_check = QCheckBox(t('auto_scroll'))
        self.auto_scroll_check.setChecked(True)
        top_layout.addWidget(self.auto_scroll_check)

        self.clear_btn = QPushButton(t('clear_log'))
        self.clear_btn.setCursor(Qt.PointingHandCursor)
        self.clear_btn.clicked.connect(self.clear_log)
        top_layout.addWidget(self.clear_btn)

        layout.addLayout(top_layout)

        self.log_text = QPlainTextEdit()
        self.log_text.setReadOnly(True)
        layout.addWidget(self.log_text)

    def append_message(self, message: str):
        now = datetime.now().strftime('%H:%M:%S')
        self.log_text.appendPlainText(f'[{now}] {message}')
        if self.auto_scroll_check.isChecked():
            sb = self.log_text.verticalScrollBar()
            sb.setValue(sb.maximum())

    def clear_log(self):
        self.log_text.clear()

    def update_texts(self):
        self.hdr.setText(t('live_chat_log'))
        self.auto_scroll_check.setText(t('auto_scroll'))
        self.clear_btn.setText(t('clear_log'))


class BlacklistListWidget(QListWidget):
    delete_pressed = pyqtSignal()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Delete:
            self.delete_pressed.emit()
            event.accept()
        else:
            super().keyPressEvent(event)


class BlacklistPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setProperty('class', 'PixelCard')

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)

        self.hdr = QLabel(t('blacklist_title'))
        self.hdr.setProperty('class', 'CardHeader')
        layout.addWidget(self.hdr)

        add_layout = QHBoxLayout()
        add_layout.setSpacing(6)

        self.user_edit = QLineEdit()
        self.user_edit.setPlaceholderText(t('username_placeholder'))
        add_layout.addWidget(self.user_edit)

        self.add_btn = QPushButton(t('add_user'))
        self.add_btn.setCursor(Qt.PointingHandCursor)
        add_layout.addWidget(self.add_btn)

        layout.addLayout(add_layout)

        self.users_list = BlacklistListWidget()
        layout.addWidget(self.users_list)

        self.remove_btn = QPushButton(t('remove_selected'))
        self.remove_btn.setCursor(Qt.PointingHandCursor)
        layout.addWidget(self.remove_btn)

    def update_texts(self):
        self.hdr.setText(t('blacklist_title'))
        self.user_edit.setPlaceholderText(t('username_placeholder'))
        self.add_btn.setText(t('add_user'))
        self.remove_btn.setText(t('remove_selected'))


class RewardsPlaceholder(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setProperty('class', 'PixelCard')

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 30, 20, 30)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(12)

        glyph = QLabel(
            "   [ · · · · · ]\n"
            " [ · ·       · · ]\n"
            " [ ·   REWARD  · ]\n"
            " [ · ·       · · ]\n"
            "   [ · · · · · ]"
        )
        glyph.setObjectName('rewardsGlyph')
        glyph.setAlignment(Qt.AlignCenter)
        layout.addWidget(glyph)

        self.title = QLabel(t('rewards_title'))
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setStyleSheet('font-size: 13px; font-weight: bold; color: #FFFFFF; letter-spacing: 2px;')
        layout.addWidget(self.title)

        self.desc = QLabel(t('rewards_desc'))
        self.desc.setAlignment(Qt.AlignCenter)
        self.desc.setStyleSheet('color: #666666; font-size: 10px; line-height: 1.6;')
        layout.addWidget(self.desc)

    def update_texts(self):
        self.title.setText(t('rewards_title'))
        self.desc.setText(t('rewards_desc'))

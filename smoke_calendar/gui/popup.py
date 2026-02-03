"""Popup: «Курил сегодня? Да / Нет» — запись в БД и закрытие."""
from datetime import date
from typing import Optional

from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QHBoxLayout,
    QPushButton,
    QWidget,
)
from PySide6.QtCore import Qt, Signal

from ..storage.db import set_entry


class SmokePopup(QDialog):
    """Small dialog: «Ты сегодня курил?» with [Да] [Нет]. On click: write to DB and close."""

    answered = Signal()  # Emit so MainWindow can refresh calendar

    def __init__(self, for_date: date, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._date = for_date
        self.setWindowTitle("Smoke Calendar")
        self.setModal(True)

        layout = QVBoxLayout(self)
        # e.g. "2 февраля" or use locale
        day_label = for_date.strftime("%d.%m.%Y")
        title = QLabel(f"📅 {day_label}\n\nТы сегодня курил?")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        btn_layout = QHBoxLayout()
        btn_yes = QPushButton("❌ Да")
        btn_no = QPushButton("✅ Нет")
        btn_yes.clicked.connect(self._on_yes)
        btn_no.clicked.connect(self._on_no)
        btn_layout.addWidget(btn_yes)
        btn_layout.addWidget(btn_no)
        layout.addLayout(btn_layout)

        self.adjustSize()
        self.setFixedSize(self.sizeHint().width() + 40, self.sizeHint().height() + 20)

    def _on_yes(self) -> None:
        set_entry(self._date, True)
        self.answered.emit()
        self.accept()

    def _on_no(self) -> None:
        set_entry(self._date, False)
        self.answered.emit()
        self.accept()

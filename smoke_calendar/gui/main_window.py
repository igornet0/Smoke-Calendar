"""Main window with QCalendarWidget; click on day opens popup; coloring from DB."""
from datetime import date
from typing import Optional

from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout
from PySide6.QtCore import QDate
from PySide6.QtGui import QCloseEvent

from .calendar import apply_day_formats
from .popup import SmokePopup


class MainWindow(QMainWindow):
    """Main window: calendar; on day click show popup; refresh colors from DB."""

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setWindowTitle("Smoke Calendar")

        from PySide6.QtWidgets import QCalendarWidget

        self._calendar = QCalendarWidget()
        self._calendar.clicked.connect(self._on_date_clicked)
        self._calendar.currentPageChanged.connect(self._on_page_changed)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.addWidget(self._calendar)

        apply_day_formats(self._calendar)

        self.setMinimumSize(400, 380)
        self.resize(420, 400)

    def _on_date_clicked(self, qdate: QDate) -> None:
        d = date(qdate.year(), qdate.month(), qdate.day())
        popup = SmokePopup(d, self)
        popup.answered.connect(self.refresh_calendar)
        popup.exec()

    def _on_page_changed(self, year: int, month: int) -> None:
        self.refresh_calendar()

    def refresh_calendar(self) -> None:
        """Reload DB and re-apply day formats for visible month."""
        apply_day_formats(self._calendar)

    def closeEvent(self, event: QCloseEvent) -> None:
        """Hide to tray instead of quitting."""
        self.hide()
        event.ignore()

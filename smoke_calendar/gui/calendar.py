"""Calendar styling: QTextCharFormat for smoked / not smoked / unmarked."""
from datetime import date

from PySide6.QtWidgets import QCalendarWidget
from PySide6.QtGui import QTextCharFormat, QColor, QBrush
from PySide6.QtCore import QDate

from ..storage.db import get


def _format_smoked() -> QTextCharFormat:
    f = QTextCharFormat()
    f.setBackground(QBrush(QColor(255, 200, 200)))
    f.setForeground(QBrush(QColor(180, 0, 0)))
    return f


def _format_not_smoked() -> QTextCharFormat:
    f = QTextCharFormat()
    f.setBackground(QBrush(QColor(200, 255, 200)))
    f.setForeground(QBrush(QColor(0, 120, 0)))
    return f


def _format_unmarked() -> QTextCharFormat:
    f = QTextCharFormat()
    f.setBackground(QBrush(QColor(240, 240, 240)))
    f.setForeground(QBrush(QColor(100, 100, 100)))
    return f


def apply_day_formats(calendar: QCalendarWidget) -> None:
    """Set QTextCharFormat for each day of the visible month from DB."""
    fmt_smoked = _format_smoked()
    fmt_not_smoked = _format_not_smoked()
    fmt_unmarked = _format_unmarked()

    from calendar import monthrange

    year = calendar.yearShown()
    month = calendar.monthShown()
    _, last_day_num = monthrange(year, month)

    for day in range(1, last_day_num + 1):
        d = date(year, month, day)
        qd = QDate(year, month, day)
        val = get(d)
        if val is True:
            calendar.setDateTextFormat(qd, fmt_smoked)
        elif val is False:
            calendar.setDateTextFormat(qd, fmt_not_smoked)
        else:
            calendar.setDateTextFormat(qd, fmt_unmarked)

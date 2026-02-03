"""QTimer every minute; at 22:00 if today has no record, call on_trigger (show popup)."""
from collections.abc import Callable
from datetime import date, datetime
from typing import Optional

from PySide6.QtCore import QTimer

from ..storage.db import get


class Reminder:
    """Checks every 60s; if 22:00 and get(today) is None, calls on_trigger once per day."""

    def __init__(self, on_trigger: Callable[[], None]):
        self._on_trigger = on_trigger
        self._timer = QTimer()
        self._timer.timeout.connect(self._check)
        self._last_trigger_date: Optional[date] = None

    def start(self) -> None:
        self._timer.start(60 * 1000)  # 60 seconds
        self._check()  # run once immediately in case we're already at 22:00

    def stop(self) -> None:
        self._timer.stop()

    def _check(self) -> None:
        now = datetime.now()
        if now.hour != 22:
            return
        today = date.today()
        if self._last_trigger_date == today:
            return
        if get(today) is not None:
            return
        self._last_trigger_date = today
        self._on_trigger()

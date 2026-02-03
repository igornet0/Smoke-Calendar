"""Entry point: QApplication, DB, MainWindow, tray, reminder."""
from datetime import date
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QStyle
from PySide6.QtGui import QAction, QIcon

from smoke_calendar.storage import init_db, close_db
from smoke_calendar.gui import MainWindow, SmokePopup
from smoke_calendar.scheduler import Reminder


def _resource_path(relative: str) -> Path:
    """Путь к файлу в resources: из исходников или из собранного бандла."""
    if getattr(sys, "frozen", False):
        base = Path(sys._MEIPASS)
    else:
        base = Path(__file__).resolve().parent.parent
    return base / "resources" / relative

# Запуск в фоне: только иконка в трее, окно не показывать при старте
START_MINIMIZED = "--minimized" in sys.argv or "--tray" in sys.argv


def main() -> None:
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    icon_path = _resource_path("icon.png")
    if icon_path.is_file():
        app_icon = QIcon(str(icon_path))
        app.setWindowIcon(app_icon)

    init_db()

    main_window = MainWindow()
    if icon_path.is_file():
        main_window.setWindowIcon(app_icon)

    def show_popup_for_today() -> None:
        popup = SmokePopup(date.today(), main_window)
        popup.answered.connect(main_window.refresh_calendar)
        popup.show()
        popup.raise_()
        popup.activateWindow()
        popup.exec()

    def stop_and_quit() -> None:
        reminder.stop()
        close_db()
        app.quit()

    # Tray (macOS Menu Bar)
    tray = QSystemTrayIcon(parent=app)
    if QSystemTrayIcon.isSystemTrayAvailable():
        if icon_path.is_file():
            tray.setIcon(app_icon)
        else:
            tray.setIcon(app.style().standardIcon(QStyle.StandardPixmap.SP_DesktopIcon))
        menu = QMenu()
        show_action = QAction("Показать календарь", parent=menu)
        show_action.triggered.connect(main_window.show)
        show_action.triggered.connect(main_window.raise_)
        show_action.triggered.connect(main_window.activateWindow)
        quit_action = QAction("Выход", parent=menu)
        quit_action.triggered.connect(stop_and_quit)
        menu.addAction(show_action)
        menu.addAction(quit_action)
        tray.setContextMenu(menu)

        def on_activated(reason: QSystemTrayIcon.ActivationReason) -> None:
            if reason in (QSystemTrayIcon.ActivationReason.DoubleClick, QSystemTrayIcon.ActivationReason.Trigger):
                main_window.show()
                main_window.raise_()
                main_window.activateWindow()

        tray.activated.connect(on_activated)
        tray.show()

    def on_reminder_trigger() -> None:
        if QSystemTrayIcon.isSystemTrayAvailable():
            tray.showMessage(
                "Smoke Calendar",
                "Ты сегодня курил? Отметь в приложении.",
                QSystemTrayIcon.MessageIcon.Information,
                5000,
            )
        show_popup_for_today()

    reminder = Reminder(on_reminder_trigger)
    reminder.start()

    if not START_MINIMIZED:
        main_window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

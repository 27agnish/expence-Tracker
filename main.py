#!/usr/bin/env python3
"""
Expense Tracker — Desktop Personal Finance Manager

Entry point for the PyQt5 application.
Run with: python main.py
"""

import sys

from PyQt5.QtWidgets import QApplication, QMessageBox

from ui.main_window import MainWindow


def main() -> int:
    """Launch the Expense Tracker application."""
    app = QApplication(sys.argv)
    app.setApplicationName("Expense Tracker")
    app.setOrganizationName("ExpenseTracker")

    try:
        window = MainWindow()
        window.show()
        return app.exec_()
    except Exception as exc:
        QMessageBox.critical(
            None,
            "Startup Error",
            f"Failed to start the application:\n\n{exc}",
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())

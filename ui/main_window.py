"""Main application window."""

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHBoxLayout, QMainWindow, QStackedWidget, QWidget

from database.db_manager import DatabaseManager
from services.expense_service import ExpenseService
from services.import_export_service import ImportExportService
from ui.analytics_page import AnalyticsPage
from ui.dashboard import DashboardPage
from ui.expenses_page import ExpensesPage
from ui.settings_page import SettingsPage
from ui.sidebar import Sidebar
from ui.styles import APP_STYLESHEET


class MainWindow(QMainWindow):
    """Top-level window hosting sidebar navigation and page content."""

    PAGE_INDEX = {
        "Dashboard": 0,
        "Expenses": 1,
        "Analytics": 2,
        "Settings": 3,
    }

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Expense Tracker")
        self.setMinimumSize(1100, 700)
        self.resize(1280, 800)

        self.db_manager = DatabaseManager()
        self.expense_service = ExpenseService(self.db_manager)
        self.import_export_service = ImportExportService(self.expense_service)

        self._build_ui()
        self.setStyleSheet(APP_STYLESHEET)
        self._seed_sample_data_if_empty()
        self.refresh_all_pages()

    def _build_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)

        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.page_changed.connect(self._on_page_changed)
        layout.addWidget(self.sidebar)

        self.page_stack = QStackedWidget()
        self.dashboard_page = DashboardPage(self.expense_service)
        self.expenses_page = ExpensesPage(self.expense_service)
        self.analytics_page = AnalyticsPage(self.expense_service)
        self.settings_page = SettingsPage(
            self.expense_service,
            self.import_export_service,
            on_data_changed=self.refresh_all_pages,
        )

        self.page_stack.addWidget(self.dashboard_page)
        self.page_stack.addWidget(self.expenses_page)
        self.page_stack.addWidget(self.analytics_page)
        self.page_stack.addWidget(self.settings_page)

        layout.addWidget(self.page_stack, stretch=1)

    def _on_page_changed(self, page_name: str) -> None:
        """Switch to the selected page and refresh its data."""
        index = self.PAGE_INDEX.get(page_name, 0)
        self.page_stack.setCurrentIndex(index)
        self._refresh_page(page_name)

    def _refresh_page(self, page_name: str) -> None:
        """Refresh a specific page by name."""
        pages = {
            "Dashboard": self.dashboard_page,
            "Expenses": self.expenses_page,
            "Analytics": self.analytics_page,
            "Settings": self.settings_page,
        }
        page = pages.get(page_name)
        if page:
            page.refresh()

    def refresh_all_pages(self) -> None:
        """Refresh every page after data changes."""
        for page in (
            self.dashboard_page,
            self.expenses_page,
            self.analytics_page,
            self.settings_page,
        ):
            page.refresh()

    def _seed_sample_data_if_empty(self) -> None:
        """Insert demo expenses on first launch so charts are not empty."""
        if self.expense_service.get_all_expenses():
            return

        from datetime import date

        from models.expense import Expense

        sample_expenses = [
            Expense(date(2026, 8, 1), 350.0, "Food", "Groceries", "UPI"),
            Expense(date(2026, 8, 2), 120.0, "Travel", "Auto fare", "Cash"),
            Expense(date(2026, 8, 3), 899.0, "Shopping", "Headphones", "Credit Card"),
            Expense(date(2026, 8, 5), 500.0, "Education", "Online course", "Net Banking"),
            Expense(date(2026, 8, 7), 250.0, "Entertainment", "Movie tickets", "UPI"),
            Expense(date(2026, 8, 8), 1500.0, "Bills", "Electricity bill", "Net Banking"),
            Expense(date(2026, 8, 9), 299.0, "Subscriptions", "Streaming plan", "Debit Card"),
            Expense(date(2026, 8, 10), 450.0, "Healthcare", "Pharmacy", "UPI"),
            Expense(date(2026, 7, 15), 2000.0, "Travel", "Bus tickets", "UPI"),
            Expense(date(2026, 7, 20), 800.0, "Food", "Restaurant dinner", "Credit Card"),
        ]

        try:
            self.db_manager.bulk_insert_expenses(sample_expenses)
        except Exception:
            pass  # Non-critical; app works fine without sample data

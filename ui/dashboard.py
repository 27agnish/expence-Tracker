"""Dashboard page showing summary cards and recent transactions."""

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from services.expense_service import ExpenseService
from ui.widgets.summary_card import SummaryCard


class DashboardPage(QWidget):
    """Main dashboard with spending summaries and recent activity."""

    def __init__(self, expense_service: ExpenseService, parent=None):
        super().__init__(parent)
        self.expense_service = expense_service
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        header = QVBoxLayout()
        title = QLabel("Dashboard")
        title.setProperty("class", "pageTitle")
        subtitle = QLabel("Overview of your spending activity")
        subtitle.setProperty("class", "pageSubtitle")
        header.addWidget(title)
        header.addWidget(subtitle)
        layout.addLayout(header)

        cards_layout = QGridLayout()
        cards_layout.setSpacing(16)

        self.total_card = SummaryCard("Total Spending", "₹0.00", "💰")
        self.month_card = SummaryCard("This Month", "₹0.00", "📅")
        self.today_card = SummaryCard("Today", "₹0.00", "☀️")
        self.avg_card = SummaryCard("Avg Daily (Month)", "₹0.00", "📊")

        cards_layout.addWidget(self.total_card, 0, 0)
        cards_layout.addWidget(self.month_card, 0, 1)
        cards_layout.addWidget(self.today_card, 1, 0)
        cards_layout.addWidget(self.avg_card, 1, 1)
        layout.addLayout(cards_layout)

        recent_panel = QFrame()
        recent_panel.setProperty("class", "contentPanel")
        recent_layout = QVBoxLayout(recent_panel)
        recent_layout.setContentsMargins(20, 20, 20, 20)

        recent_title = QLabel("Recent Transactions")
        recent_title.setProperty("class", "pageTitle")
        recent_title.setStyleSheet("font-size: 16px;")
        recent_layout.addWidget(recent_title)

        self.recent_table = QTableWidget()
        self.recent_table.setColumnCount(6)
        self.recent_table.setHorizontalHeaderLabels(
            ["ID", "Date", "Amount", "Category", "Description", "Payment"]
        )
        self.recent_table.setAlternatingRowColors(True)
        self.recent_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.recent_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.recent_table.verticalHeader().setVisible(False)
        self.recent_table.setShowGrid(False)
        self.recent_table.horizontalHeader().setStretchLastSection(True)

        recent_layout.addWidget(self.recent_table)
        layout.addWidget(recent_panel, stretch=1)

    def refresh(self) -> None:
        """Reload dashboard data from the database."""
        summary = self.expense_service.get_dashboard_summary()
        self.total_card.set_value(f"₹{summary['total_spending']:,.2f}")
        self.month_card.set_value(f"₹{summary['month_spending']:,.2f}")
        self.today_card.set_value(f"₹{summary['today_spending']:,.2f}")
        self.avg_card.set_value(f"₹{summary['avg_daily_spending']:,.2f}")

        recent = self.expense_service.get_recent_expenses(limit=10)
        self.recent_table.setRowCount(len(recent))

        for row_index, expense in enumerate(recent):
            values = [
                str(expense.expense_id),
                expense.date.isoformat(),
                f"₹{expense.amount:,.2f}",
                expense.category,
                expense.description,
                expense.payment_method,
            ]
            for col_index, value in enumerate(values):
                item = QTableWidgetItem(value)
                item.setTextAlignment(
                    Qt.AlignRight | Qt.AlignVCenter
                    if col_index == 2
                    else Qt.AlignLeft | Qt.AlignVCenter
                )
                self.recent_table.setItem(row_index, col_index, item)

        self.recent_table.resizeColumnsToContents()

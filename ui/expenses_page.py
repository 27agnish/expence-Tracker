"""Expense management page with CRUD, search, and filter."""

from datetime import date

from PyQt5.QtCore import QDate, Qt
from PyQt5.QtWidgets import (
    QComboBox,
    QDateEdit,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from models.constants import CATEGORIES, PAYMENT_METHODS
from services.expense_service import ExpenseService
from ui.widgets.expense_dialog import ExpenseDialog


class ExpensesPage(QWidget):
    """Page for managing expense records."""

    def __init__(self, expense_service: ExpenseService, parent=None):
        super().__init__(parent)
        self.expense_service = expense_service
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        header = QHBoxLayout()
        title_block = QVBoxLayout()
        title = QLabel("Expenses")
        title.setProperty("class", "pageTitle")
        subtitle = QLabel("Add, edit, search, and filter your expenses")
        subtitle.setProperty("class", "pageSubtitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)
        header.addLayout(title_block)
        header.addStretch()

        add_button = QPushButton("+ Add Expense")
        add_button.setProperty("class", "primaryButton")
        add_button.clicked.connect(self._on_add_expense)
        header.addWidget(add_button)
        layout.addLayout(header)

        filter_panel = QFrame()
        filter_panel.setProperty("class", "contentPanel")
        filter_layout = QHBoxLayout(filter_panel)
        filter_layout.setContentsMargins(16, 12, 16, 12)
        filter_layout.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search description, category, payment...")
        self.search_input.textChanged.connect(self.refresh)

        self.category_filter = QComboBox()
        self.category_filter.addItem("All Categories")
        self.category_filter.addItems(CATEGORIES)
        self.category_filter.currentIndexChanged.connect(self.refresh)

        self.payment_filter = QComboBox()
        self.payment_filter.addItem("All Methods")
        self.payment_filter.addItems(PAYMENT_METHODS)
        self.payment_filter.currentIndexChanged.connect(self.refresh)

        self.start_date = QDateEdit()
        self.start_date.setCalendarPopup(True)
        self.start_date.setDisplayFormat("yyyy-MM-dd")
        self.start_date.setDate(QDate(2020, 1, 1))
        self.start_date.dateChanged.connect(self.refresh)

        self.end_date = QDateEdit()
        self.end_date.setCalendarPopup(True)
        self.end_date.setDisplayFormat("yyyy-MM-dd")
        self.end_date.setDate(QDate.currentDate())
        self.end_date.dateChanged.connect(self.refresh)

        clear_button = QPushButton("Clear Filters")
        clear_button.setProperty("class", "secondaryButton")
        clear_button.clicked.connect(self._clear_filters)

        filter_layout.addWidget(self.search_input, stretch=2)
        filter_layout.addWidget(self.category_filter)
        filter_layout.addWidget(self.payment_filter)
        filter_layout.addWidget(QLabel("From"))
        filter_layout.addWidget(self.start_date)
        filter_layout.addWidget(QLabel("To"))
        filter_layout.addWidget(self.end_date)
        filter_layout.addWidget(clear_button)
        layout.addWidget(filter_panel)

        table_panel = QFrame()
        table_panel.setProperty("class", "contentPanel")
        table_layout = QVBoxLayout(table_panel)
        table_layout.setContentsMargins(16, 16, 16, 16)

        self.expense_table = QTableWidget()
        self.expense_table.setColumnCount(7)
        self.expense_table.setHorizontalHeaderLabels(
            ["ID", "Date", "Amount", "Category", "Description", "Payment", "Actions"]
        )
        self.expense_table.setAlternatingRowColors(True)
        self.expense_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.expense_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.expense_table.verticalHeader().setVisible(False)
        self.expense_table.setShowGrid(False)
        self.expense_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )
        self.expense_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.expense_table.horizontalHeader().setSectionResizeMode(6, QHeaderView.ResizeToContents)

        table_layout.addWidget(self.expense_table)
        layout.addWidget(table_panel, stretch=1)

    def _clear_filters(self) -> None:
        """Reset all search and filter controls."""
        self.search_input.clear()
        self.category_filter.setCurrentIndex(0)
        self.payment_filter.setCurrentIndex(0)
        self.start_date.setDate(QDate(2020, 1, 1))
        self.end_date.setDate(QDate.currentDate())
        self.refresh()

    def _get_filter_dates(self) -> tuple[date, date]:
        """Return start and end dates from filter controls."""
        start_qdate = self.start_date.date()
        end_qdate = self.end_date.date()
        return (
            date(start_qdate.year(), start_qdate.month(), start_qdate.day()),
            date(end_qdate.year(), end_qdate.month(), end_qdate.day()),
        )

    def refresh(self) -> None:
        """Reload the expense table with current filters."""
        start_date, end_date = self._get_filter_dates()
        expenses = self.expense_service.search_expenses(
            search_text=self.search_input.text(),
            category=self.category_filter.currentText(),
            payment_method=self.payment_filter.currentText(),
            start_date=start_date,
            end_date=end_date,
        )

        self.expense_table.setRowCount(len(expenses))

        for row_index, expense in enumerate(expenses):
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
                self.expense_table.setItem(row_index, col_index, item)

            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(4, 2, 4, 2)
            actions_layout.setSpacing(6)

            edit_button = QPushButton("Edit")
            edit_button.setProperty("class", "iconButton")
            edit_button.clicked.connect(
                lambda checked, exp=expense: self._on_edit_expense(exp)
            )

            delete_button = QPushButton("Delete")
            delete_button.setProperty("class", "dangerButton")
            delete_button.setStyleSheet("padding: 4px 8px; font-size: 11px;")
            delete_button.clicked.connect(
                lambda checked, exp=expense: self._on_delete_expense(exp)
            )

            actions_layout.addWidget(edit_button)
            actions_layout.addWidget(delete_button)
            self.expense_table.setCellWidget(row_index, 6, actions_widget)

    def _on_add_expense(self) -> None:
        """Open dialog to add a new expense."""
        dialog = ExpenseDialog(self.expense_service, parent=self)
        if dialog.exec_():
            self.refresh()

    def _on_edit_expense(self, expense) -> None:
        """Open dialog to edit an existing expense."""
        dialog = ExpenseDialog(self.expense_service, expense=expense, parent=self)
        if dialog.exec_():
            self.refresh()

    def _on_delete_expense(self, expense) -> None:
        """Confirm and delete an expense."""
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Delete expense #{expense.expense_id} ({expense.description or expense.category})?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            success, message = self.expense_service.delete_expense(expense.expense_id)
            if success:
                self.refresh()
            else:
                QMessageBox.warning(self, "Error", message)

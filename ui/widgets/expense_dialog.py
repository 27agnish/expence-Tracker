"""Dialog for adding and editing expenses."""

from datetime import date

from PyQt5.QtCore import QDate
from PyQt5.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QVBoxLayout,
)

from models.constants import CATEGORIES, PAYMENT_METHODS
from models.expense import Expense
from services.expense_service import ExpenseService


class ExpenseDialog(QDialog):
    """Modal dialog to create or edit an expense."""

    def __init__(self, expense_service: ExpenseService, expense: Expense = None, parent=None):
        super().__init__(parent)
        self.expense_service = expense_service
        self.expense = expense
        self.is_edit_mode = expense is not None

        self.setWindowTitle("Edit Expense" if self.is_edit_mode else "Add Expense")
        self.setMinimumWidth(420)
        self._build_ui()

        if self.is_edit_mode:
            self._populate_fields()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setSpacing(16)

        title = QLabel("Edit Expense Details" if self.is_edit_mode else "Add New Expense")
        title.setProperty("class", "pageTitle")
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(12)

        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDisplayFormat("yyyy-MM-dd")
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setMaximumDate(QDate.currentDate())

        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0.01, 10_000_000)
        self.amount_input.setDecimals(2)
        self.amount_input.setPrefix("₹ ")
        self.amount_input.setSingleStep(50)

        self.category_input = QComboBox()
        self.category_input.addItems(CATEGORIES)

        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Brief description (optional)")

        self.payment_input = QComboBox()
        self.payment_input.addItems(PAYMENT_METHODS)

        form.addRow("Date *", self.date_input)
        form.addRow("Amount *", self.amount_input)
        form.addRow("Category *", self.category_input)
        form.addRow("Description", self.description_input)
        form.addRow("Payment Method *", self.payment_input)

        layout.addLayout(form)

        self.button_box = QDialogButtonBox(
            QDialogButtonBox.Save | QDialogButtonBox.Cancel
        )
        self.button_box.accepted.connect(self._on_save)
        self.button_box.rejected.connect(self.reject)
        layout.addWidget(self.button_box)

    def _populate_fields(self) -> None:
        """Fill form fields when editing an existing expense."""
        self.date_input.setDate(
            QDate(self.expense.date.year, self.expense.date.month, self.expense.date.day)
        )
        self.amount_input.setValue(self.expense.amount)
        self.category_input.setCurrentText(self.expense.category)
        self.description_input.setText(self.expense.description)
        self.payment_input.setCurrentText(self.expense.payment_method)

    def _on_save(self) -> None:
        """Validate and save the expense."""
        qdate = self.date_input.date()
        expense_date = date(qdate.year(), qdate.month(), qdate.day())
        amount = self.amount_input.value()
        category = self.category_input.currentText()
        description = self.description_input.text().strip()
        payment_method = self.payment_input.currentText()

        expense = Expense(
            expense_id=self.expense.expense_id if self.is_edit_mode else None,
            date=expense_date,
            amount=amount,
            category=category,
            description=description,
            payment_method=payment_method,
        )

        if self.is_edit_mode:
            success, message = self.expense_service.update_expense(expense)
        else:
            success, message, _ = self.expense_service.add_expense(expense)

        if success:
            self.accept()
        else:
            QMessageBox.warning(self, "Validation Error", message)

    def get_saved_expense(self) -> Expense:
        """Return the expense object after a successful save."""
        qdate = self.date_input.date()
        return Expense(
            expense_id=self.expense.expense_id if self.is_edit_mode else None,
            date=date(qdate.year(), qdate.month(), qdate.day()),
            amount=self.amount_input.value(),
            category=self.category_input.currentText(),
            description=self.description_input.text().strip(),
            payment_method=self.payment_input.currentText(),
        )

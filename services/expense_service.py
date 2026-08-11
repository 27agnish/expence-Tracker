"""Business logic and validation for expense operations."""

from datetime import date, datetime
from typing import List, Optional, Tuple

from database.db_manager import DatabaseManager
from models.constants import CATEGORIES, PAYMENT_METHODS
from models.expense import Expense


class ExpenseService:
    """Provides validated expense operations on top of the database layer."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None) -> None:
        self.db = db_manager or DatabaseManager()

    @staticmethod
    def validate_expense(
        expense_date: date,
        amount: float,
        category: str,
        description: str,
        payment_method: str,
    ) -> Tuple[bool, str]:
        """Validate expense fields and return (is_valid, error_message)."""
        if expense_date > date.today():
            return False, "Date cannot be in the future."

        if amount <= 0:
            return False, "Amount must be greater than zero."

        if amount > 10_000_000:
            return False, "Amount seems unreasonably large. Please check the value."

        if category not in CATEGORIES:
            return False, f"Invalid category. Choose from: {', '.join(CATEGORIES)}"

        if payment_method not in PAYMENT_METHODS:
            return False, (
                f"Invalid payment method. Choose from: {', '.join(PAYMENT_METHODS)}"
            )

        if len(description.strip()) > 200:
            return False, "Description must be 200 characters or fewer."

        return True, ""

    @staticmethod
    def parse_date(date_text: str) -> Tuple[Optional[date], str]:
        """Parse a date string in YYYY-MM-DD format."""
        try:
            parsed = datetime.strptime(date_text.strip(), "%Y-%m-%d").date()
            return parsed, ""
        except ValueError:
            return None, "Invalid date format. Please use YYYY-MM-DD."

    @staticmethod
    def parse_amount(amount_text: str) -> Tuple[Optional[float], str]:
        """Parse and validate an amount string."""
        try:
            amount = float(amount_text.strip())
        except ValueError:
            return None, "Amount must be a valid number."

        if amount <= 0:
            return None, "Amount must be greater than zero."

        return round(amount, 2), ""

    def add_expense(self, expense: Expense) -> Tuple[bool, str, Optional[int]]:
        """Add a validated expense to the database."""
        is_valid, message = self.validate_expense(
            expense.date,
            expense.amount,
            expense.category,
            expense.description,
            expense.payment_method,
        )
        if not is_valid:
            return False, message, None

        try:
            expense_id = self.db.add_expense(expense)
            return True, "Expense added successfully.", expense_id
        except Exception as exc:
            return False, f"Failed to add expense: {exc}", None

    def update_expense(self, expense: Expense) -> Tuple[bool, str]:
        """Update an existing expense after validation."""
        if expense.expense_id is None:
            return False, "Expense ID is required for editing."

        is_valid, message = self.validate_expense(
            expense.date,
            expense.amount,
            expense.category,
            expense.description,
            expense.payment_method,
        )
        if not is_valid:
            return False, message

        try:
            self.db.update_expense(expense)
            return True, "Expense updated successfully."
        except Exception as exc:
            return False, f"Failed to update expense: {exc}"

    def delete_expense(self, expense_id: int) -> Tuple[bool, str]:
        """Delete an expense by ID."""
        try:
            self.db.delete_expense(expense_id)
            return True, "Expense deleted successfully."
        except Exception as exc:
            return False, f"Failed to delete expense: {exc}"

    def get_dashboard_summary(self) -> dict:
        """Calculate summary statistics for the dashboard."""
        expenses = self.db.get_all_expenses()
        today = date.today()
        current_month = today.month
        current_year = today.year

        total_spending = sum(expense.amount for expense in expenses)
        today_spending = sum(
            expense.amount for expense in expenses if expense.date == today
        )
        month_spending = sum(
            expense.amount
            for expense in expenses
            if expense.date.month == current_month and expense.date.year == current_year
        )

        # Average daily spending for the current month (days elapsed including today)
        days_elapsed = today.day
        avg_daily = month_spending / days_elapsed if days_elapsed > 0 else 0.0

        return {
            "total_spending": round(total_spending, 2),
            "today_spending": round(today_spending, 2),
            "month_spending": round(month_spending, 2),
            "avg_daily_spending": round(avg_daily, 2),
            "transaction_count": len(expenses),
        }

    def get_recent_expenses(self, limit: int = 10) -> List[Expense]:
        """Return recent expenses for dashboard display."""
        return self.db.get_recent_expenses(limit)

    def search_expenses(self, **filters) -> List[Expense]:
        """Proxy search/filter requests to the database layer."""
        return self.db.search_expenses(**filters)

    def get_all_expenses(self) -> List[Expense]:
        """Return all expenses."""
        return self.db.get_all_expenses()

    def get_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Fetch a single expense."""
        return self.db.get_expense_by_id(expense_id)

    def get_expenses_for_analytics(self) -> List[dict]:
        """Return expense data as dictionaries for analytics processing."""
        return self.db.get_expenses_as_dicts()

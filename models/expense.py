"""Expense data model."""

from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Expense:
    """Represents a single expense record."""

    date: date
    amount: float
    category: str
    description: str
    payment_method: str
    expense_id: Optional[int] = None

    def to_dict(self) -> dict:
        """Convert expense to a dictionary for database or export operations."""
        return {
            "id": self.expense_id,
            "date": self.date.isoformat(),
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "payment_method": self.payment_method,
        }

    @classmethod
    def from_row(cls, row: dict) -> "Expense":
        """Create an Expense instance from a database row dictionary."""
        expense_date = row["date"]
        if isinstance(expense_date, str):
            expense_date = date.fromisoformat(expense_date)

        return cls(
            expense_id=row.get("id"),
            date=expense_date,
            amount=float(row["amount"]),
            category=row["category"],
            description=row.get("description", ""),
            payment_method=row["payment_method"],
        )

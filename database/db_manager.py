"""SQLite database manager for expense storage."""

import sqlite3
from datetime import date
from pathlib import Path
from typing import List, Optional

from models.expense import Expense


class DatabaseManager:
    """Handles all SQLite database operations for expenses."""

    def __init__(self, db_path: Optional[str] = None) -> None:
        if db_path is None:
            db_path = str(Path.home() / ".expense_tracker" / "expenses.db")

        self.db_path = db_path
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

        self._connection = sqlite3.connect(self.db_path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._initialize_database()

    def _get_connection(self) -> sqlite3.Connection:
        """Return the persistent database connection."""
        return self._connection

    def close(self) -> None:
        """Close the database connection."""
        if self._connection:
            self._connection.close()

    def _initialize_database(self) -> None:
        """Create the expenses table if it does not exist."""
        connection = self._get_connection()
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                payment_method TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()

    def add_expense(self, expense: Expense) -> int:
        """Insert a new expense and return its generated ID."""
        connection = self._get_connection()
        cursor = connection.execute(
            """
            INSERT INTO expenses (date, amount, category, description, payment_method)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                expense.date.isoformat(),
                expense.amount,
                expense.category,
                expense.description,
                expense.payment_method,
            ),
        )
        connection.commit()
        return cursor.lastrowid

    def update_expense(self, expense: Expense) -> None:
        """Update an existing expense record."""
        if expense.expense_id is None:
            raise ValueError("Expense ID is required for update.")

        connection = self._get_connection()
        connection.execute(
            """
            UPDATE expenses
            SET date = ?, amount = ?, category = ?, description = ?, payment_method = ?
            WHERE id = ?
            """,
            (
                expense.date.isoformat(),
                expense.amount,
                expense.category,
                expense.description,
                expense.payment_method,
                expense.expense_id,
            ),
        )
        connection.commit()

    def delete_expense(self, expense_id: int) -> None:
        """Delete an expense by ID."""
        connection = self._get_connection()
        connection.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        connection.commit()

    def get_expense_by_id(self, expense_id: int) -> Optional[Expense]:
        """Fetch a single expense by ID."""
        connection = self._get_connection()
        row = connection.execute(
            "SELECT * FROM expenses WHERE id = ?", (expense_id,)
        ).fetchone()

        if row is None:
            return None
        return Expense.from_row(dict(row))

    def get_all_expenses(self) -> List[Expense]:
        """Return all expenses ordered by date (newest first)."""
        connection = self._get_connection()
        rows = connection.execute(
            "SELECT * FROM expenses ORDER BY date DESC, id DESC"
        ).fetchall()
        return [Expense.from_row(dict(row)) for row in rows]

    def get_recent_expenses(self, limit: int = 10) -> List[Expense]:
        """Return the most recent expenses."""
        connection = self._get_connection()
        rows = connection.execute(
            """
            SELECT * FROM expenses
            ORDER BY date DESC, id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [Expense.from_row(dict(row)) for row in rows]

    def search_expenses(
        self,
        search_text: str = "",
        category: str = "",
        payment_method: str = "",
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
    ) -> List[Expense]:
        """Search and filter expenses using optional criteria."""
        query = "SELECT * FROM expenses WHERE 1=1"
        params: list = []

        if search_text.strip():
            query += " AND (description LIKE ? OR category LIKE ? OR payment_method LIKE ?)"
            pattern = f"%{search_text.strip()}%"
            params.extend([pattern, pattern, pattern])

        if category and category != "All Categories":
            query += " AND category = ?"
            params.append(category)

        if payment_method and payment_method != "All Methods":
            query += " AND payment_method = ?"
            params.append(payment_method)

        if start_date:
            query += " AND date >= ?"
            params.append(start_date.isoformat())

        if end_date:
            query += " AND date <= ?"
            params.append(end_date.isoformat())

        query += " ORDER BY date DESC, id DESC"

        connection = self._get_connection()
        rows = connection.execute(query, params).fetchall()
        return [Expense.from_row(dict(row)) for row in rows]

    def get_expenses_as_dicts(self) -> List[dict]:
        """Return all expenses as plain dictionaries for analytics/export."""
        connection = self._get_connection()
        rows = connection.execute(
            "SELECT id, date, amount, category, description, payment_method FROM expenses"
        ).fetchall()
        return [dict(row) for row in rows]

    def clear_all_expenses(self) -> None:
        """Remove all expense records from the database."""
        connection = self._get_connection()
        connection.execute("DELETE FROM expenses")
        connection.commit()

    def bulk_insert_expenses(self, expenses: List[Expense]) -> int:
        """Insert multiple expenses in a single transaction."""
        connection = self._get_connection()
        connection.executemany(
            """
            INSERT INTO expenses (date, amount, category, description, payment_method)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (
                    expense.date.isoformat(),
                    expense.amount,
                    expense.category,
                    expense.description,
                    expense.payment_method,
                )
                for expense in expenses
            ],
        )
        connection.commit()
        return len(expenses)

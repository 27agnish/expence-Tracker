"""Import and export functionality using Pandas."""

from datetime import datetime
from pathlib import Path
from typing import List, Tuple

import pandas as pd

from models.constants import CATEGORIES, PAYMENT_METHODS, REQUIRED_CSV_COLUMNS
from models.expense import Expense
from services.expense_service import ExpenseService


class ImportExportService:
    """Handles CSV and Excel import/export operations."""

    def __init__(self, expense_service: ExpenseService) -> None:
        self.expense_service = expense_service

    def export_to_csv(self, file_path: str) -> Tuple[bool, str]:
        """Export all expenses to a CSV file."""
        try:
            data = self.expense_service.get_expenses_for_analytics()
            if not data:
                return False, "No expenses available to export."

            df = pd.DataFrame(data)
            df = df[["id", "date", "amount", "category", "description", "payment_method"]]
            df.to_csv(file_path, index=False)
            return True, f"Exported {len(df)} expenses to CSV."
        except Exception as exc:
            return False, f"CSV export failed: {exc}"

    def export_to_excel(self, file_path: str) -> Tuple[bool, str]:
        """Export all expenses to an Excel file."""
        try:
            data = self.expense_service.get_expenses_for_analytics()
            if not data:
                return False, "No expenses available to export."

            df = pd.DataFrame(data)
            df = df[["id", "date", "amount", "category", "description", "payment_method"]]
            df.to_excel(file_path, index=False, sheet_name="Expenses")
            return True, f"Exported {len(df)} expenses to Excel."
        except Exception as exc:
            return False, f"Excel export failed: {exc}"

    def import_from_csv(self, file_path: str) -> Tuple[bool, str, int]:
        """Import expenses from a CSV file with validation."""
        try:
            df = pd.read_csv(file_path)
        except Exception as exc:
            return False, f"Could not read CSV file: {exc}", 0

        missing_columns = [
            column for column in REQUIRED_CSV_COLUMNS if column not in df.columns
        ]
        if missing_columns:
            return False, f"Missing required columns: {', '.join(missing_columns)}", 0

        valid_expenses: List[Expense] = []
        errors: List[str] = []

        for index, row in df.iterrows():
            row_number = index + 2  # account for header row
            parsed_date, date_error = ExpenseService.parse_date(str(row["date"]))
            if date_error:
                errors.append(f"Row {row_number}: {date_error}")
                continue

            amount, amount_error = ExpenseService.parse_amount(str(row["amount"]))
            if amount_error:
                errors.append(f"Row {row_number}: {amount_error}")
                continue

            category = str(row["category"]).strip()
            payment_method = str(row["payment_method"]).strip()
            description = str(row.get("description", "")).strip()

            is_valid, validation_error = ExpenseService.validate_expense(
                parsed_date, amount, category, description, payment_method
            )
            if not is_valid:
                errors.append(f"Row {row_number}: {validation_error}")
                continue

            valid_expenses.append(
                Expense(
                    date=parsed_date,
                    amount=amount,
                    category=category,
                    description=description,
                    payment_method=payment_method,
                )
            )

        if not valid_expenses:
            error_summary = "\n".join(errors[:5])
            if len(errors) > 5:
                error_summary += f"\n... and {len(errors) - 5} more errors."
            return False, f"No valid rows to import.\n{error_summary}", 0

        try:
            imported_count = self.expense_service.db.bulk_insert_expenses(valid_expenses)
            message = f"Successfully imported {imported_count} expense(s)."
            if errors:
                message += f" Skipped {len(errors)} invalid row(s)."
            return True, message, imported_count
        except Exception as exc:
            return False, f"Import failed while saving to database: {exc}", 0

    @staticmethod
    def generate_sample_csv(file_path: str) -> Tuple[bool, str]:
        """Create a sample CSV template for users."""
        try:
            sample_data = {
                "date": ["2026-08-01", "2026-08-05"],
                "amount": [250.50, 1200.00],
                "category": ["Food", "Travel"],
                "description": ["Lunch", "Train ticket"],
                "payment_method": ["UPI", "Debit Card"],
            }
            df = pd.DataFrame(sample_data)
            df.to_csv(file_path, index=False)
            return True, "Sample CSV template created."
        except Exception as exc:
            return False, f"Failed to create sample CSV: {exc}"

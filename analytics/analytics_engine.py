"""Analytics engine using Pandas and NumPy."""

from datetime import date, datetime
from typing import Dict, List, Optional

import numpy as np
import pandas as pd


class AnalyticsEngine:
    """Computes spending statistics and chart-ready datasets."""

    def __init__(self, expense_records: List[dict]) -> None:
        self.df = self._build_dataframe(expense_records)

    @staticmethod
    def _build_dataframe(expense_records: List[dict]) -> pd.DataFrame:
        """Convert raw expense records into a cleaned Pandas DataFrame."""
        if not expense_records:
            return pd.DataFrame(
                columns=[
                    "id",
                    "date",
                    "amount",
                    "category",
                    "description",
                    "payment_method",
                ]
            )

        df = pd.DataFrame(expense_records)
        df["date"] = pd.to_datetime(df["date"])
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
        return df.sort_values("date")

    @property
    def has_data(self) -> bool:
        """Return True when analytics data is available."""
        return not self.df.empty

    def get_summary_stats(self, month: Optional[str] = None) -> Dict[str, float]:
        """Return key summary statistics, optionally filtered by month (YYYY-MM)."""
        filtered_df = self._filter_by_month(month)

        if filtered_df.empty:
            return {
                "total_expenses": 0.0,
                "average_expense": 0.0,
                "highest_expense": 0.0,
                "transaction_count": 0,
            }

        amounts = filtered_df["amount"].values
        return {
            "total_expenses": round(float(np.sum(amounts)), 2),
            "average_expense": round(float(np.mean(amounts)), 2),
            "highest_expense": round(float(np.max(amounts)), 2),
            "transaction_count": int(len(amounts)),
        }

    def get_category_spending(self, month: Optional[str] = None) -> pd.Series:
        """Return total spending grouped by category."""
        filtered_df = self._filter_by_month(month)
        if filtered_df.empty:
            return pd.Series(dtype=float)

        grouped = filtered_df.groupby("category")["amount"].sum().sort_values(ascending=False)
        return grouped.round(2)

    def get_monthly_spending(self) -> pd.Series:
        """Return total spending grouped by month (YYYY-MM)."""
        if self.df.empty:
            return pd.Series(dtype=float)

        monthly = (
            self.df.set_index("date")
            .resample("ME")["amount"]
            .sum()
        )
        monthly.index = monthly.index.strftime("%Y-%m")
        return monthly.round(2)

    def get_daily_spending(self, month: Optional[str] = None) -> pd.Series:
        """Return daily spending totals, optionally for a selected month."""
        filtered_df = self._filter_by_month(month)
        if filtered_df.empty:
            return pd.Series(dtype=float)

        daily = (
            filtered_df.set_index("date")
            .resample("D")["amount"]
            .sum()
        )
        daily.index = daily.index.strftime("%Y-%m-%d")
        return daily.round(2)

    def get_payment_method_spending(self, month: Optional[str] = None) -> pd.Series:
        """Return spending grouped by payment method."""
        filtered_df = self._filter_by_month(month)
        if filtered_df.empty:
            return pd.Series(dtype=float)

        grouped = (
            filtered_df.groupby("payment_method")["amount"]
            .sum()
            .sort_values(ascending=False)
        )
        return grouped.round(2)

    def get_available_months(self) -> List[str]:
        """Return a sorted list of months present in the data (YYYY-MM)."""
        if self.df.empty:
            today = date.today()
            return [today.strftime("%Y-%m")]

        months = self.df["date"].dt.strftime("%Y-%m").unique().tolist()
        months.sort(reverse=True)
        return months

    def get_month_details(self, month: str) -> Dict[str, object]:
        """Return detailed statistics for a specific month."""
        filtered_df = self._filter_by_month(month)
        stats = self.get_summary_stats(month)

        top_category = "N/A"
        category_data = self.get_category_spending(month)
        if not category_data.empty:
            top_category = category_data.idxmax()

        return {
            **stats,
            "top_category": top_category,
            "category_breakdown": category_data.to_dict(),
            "daily_spending": self.get_daily_spending(month).to_dict(),
        }

    def _filter_by_month(self, month: Optional[str]) -> pd.DataFrame:
        """Filter dataframe to a specific month string (YYYY-MM)."""
        if self.df.empty:
            return self.df.copy()

        if not month or month == "All Time":
            return self.df.copy()

        try:
            month_start = datetime.strptime(month, "%Y-%m")
        except ValueError:
            return self.df.copy()

        month_end = month_start + pd.offsets.MonthEnd(0)
        mask = (self.df["date"] >= month_start) & (self.df["date"] <= month_end)
        return self.df.loc[mask].copy()

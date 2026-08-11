"""Matplotlib chart generators for the analytics page."""

from typing import Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


# Consistent color palette for a polished look
CHART_COLORS = [
    "#4F46E5",
    "#06B6D4",
    "#10B981",
    "#F59E0B",
    "#EF4444",
    "#8B5CF6",
    "#EC4899",
    "#64748B",
    "#14B8A6",
    "#F97316",
]


class ChartGenerator:
    """Creates Matplotlib figures embedded in PyQt widgets."""

    @staticmethod
    def _create_figure(width: float = 5, height: float = 3.5) -> Figure:
        """Create a blank figure with consistent styling."""
        figure = Figure(figsize=(width, height), dpi=100)
        figure.patch.set_facecolor("#FFFFFF")
        return figure

    @staticmethod
    def _style_axes(ax) -> None:
        """Apply clean styling to chart axes."""
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#CBD5E1")
        ax.spines["bottom"].set_color("#CBD5E1")
        ax.tick_params(colors="#64748B", labelsize=9)
        ax.set_facecolor("#FAFBFC")

    @classmethod
    def create_donut_chart(cls, data: pd.Series, title: str = "Category Spending") -> FigureCanvas:
        """Create a donut chart for category-wise spending."""
        figure = cls._create_figure()
        ax = figure.add_subplot(111)

        if data.empty:
            ax.text(0.5, 0.5, "No data available", ha="center", va="center", color="#94A3B8")
            ax.axis("off")
        else:
            labels = data.index.tolist()
            values = data.values
            colors = CHART_COLORS[: len(labels)]

            wedges, texts, autotexts = ax.pie(
                values,
                labels=labels,
                autopct="%1.1f%%",
                startangle=90,
                colors=colors,
                pctdistance=0.78,
                textprops={"fontsize": 8},
            )

            centre_circle = plt.Circle((0, 0), 0.55, fc="white")
            ax.add_artist(centre_circle)

            for autotext in autotexts:
                autotext.set_color("#1E293B")
                autotext.set_fontsize(7)

        ax.set_title(title, fontsize=11, fontweight="bold", color="#1E293B", pad=12)
        figure.tight_layout()
        return FigureCanvas(figure)

    @classmethod
    def create_bar_chart(
        cls, data: pd.Series, title: str = "Monthly Spending", xlabel: str = "Month"
    ) -> FigureCanvas:
        """Create a bar chart for monthly or categorical data."""
        figure = cls._create_figure()
        ax = figure.add_subplot(111)

        if data.empty:
            ax.text(0.5, 0.5, "No data available", ha="center", va="center", color="#94A3B8")
            ax.axis("off")
        else:
            x_positions = np.arange(len(data))
            bars = ax.bar(x_positions, data.values, color=CHART_COLORS[0], width=0.6)
            ax.set_xticks(x_positions)
            ax.set_xticklabels(data.index, rotation=45, ha="right")
            ax.set_xlabel(xlabel, fontsize=9, color="#64748B")
            ax.set_ylabel("Amount (₹)", fontsize=9, color="#64748B")

            for bar in bars:
                height = bar.get_height()
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    height,
                    f"₹{height:,.0f}",
                    ha="center",
                    va="bottom",
                    fontsize=7,
                    color="#475569",
                )

            cls._style_axes(ax)

        ax.set_title(title, fontsize=11, fontweight="bold", color="#1E293B", pad=12)
        figure.tight_layout()
        return FigureCanvas(figure)

    @classmethod
    def create_line_chart(
        cls, data: pd.Series, title: str = "Daily Spending", xlabel: str = "Date"
    ) -> FigureCanvas:
        """Create a line chart for daily spending trends."""
        figure = cls._create_figure()
        ax = figure.add_subplot(111)

        if data.empty:
            ax.text(0.5, 0.5, "No data available", ha="center", va="center", color="#94A3B8")
            ax.axis("off")
        else:
            x_positions = np.arange(len(data))
            ax.plot(
                x_positions,
                data.values,
                color=CHART_COLORS[1],
                linewidth=2,
                marker="o",
                markersize=4,
                markerfacecolor="white",
                markeredgewidth=1.5,
            )
            ax.fill_between(x_positions, data.values, alpha=0.12, color=CHART_COLORS[1])
            ax.set_xticks(x_positions)
            ax.set_xticklabels(data.index, rotation=45, ha="right")
            ax.set_xlabel(xlabel, fontsize=9, color="#64748B")
            ax.set_ylabel("Amount (₹)", fontsize=9, color="#64748B")
            cls._style_axes(ax)

        ax.set_title(title, fontsize=11, fontweight="bold", color="#1E293B", pad=12)
        figure.tight_layout()
        return FigureCanvas(figure)

    @classmethod
    def create_horizontal_bar_chart(
        cls, data: pd.Series, title: str = "Payment Methods"
    ) -> FigureCanvas:
        """Create a horizontal bar chart."""
        figure = cls._create_figure()
        ax = figure.add_subplot(111)

        if data.empty:
            ax.text(0.5, 0.5, "No data available", ha="center", va="center", color="#94A3B8")
            ax.axis("off")
        else:
            y_positions = np.arange(len(data))
            colors = CHART_COLORS[: len(data)]
            ax.barh(y_positions, data.values, color=colors, height=0.6)
            ax.set_yticks(y_positions)
            ax.set_yticklabels(data.index)
            ax.set_xlabel("Amount (₹)", fontsize=9, color="#64748B")
            cls._style_axes(ax)

        ax.set_title(title, fontsize=11, fontweight="bold", color="#1E293B", pad=12)
        figure.tight_layout()
        return FigureCanvas(figure)

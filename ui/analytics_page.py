"""Analytics page with statistics and charts."""

from PyQt5.QtWidgets import (
    QComboBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from analytics.analytics_engine import AnalyticsEngine
from charts.chart_generator import ChartGenerator
from services.expense_service import ExpenseService


class AnalyticsPage(QWidget):
    """Analytics dashboard with Pandas/NumPy stats and Matplotlib charts."""

    def __init__(self, expense_service: ExpenseService, parent=None):
        super().__init__(parent)
        self.expense_service = expense_service
        self.chart_generator = ChartGenerator()
        self._stat_labels: dict[str, QLabel] = {}
        self._chart_containers: dict[str, QVBoxLayout] = {}
        self._build_ui()

    def _build_ui(self) -> None:
        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(24, 24, 24, 24)
        outer_layout.setSpacing(16)

        header = QHBoxLayout()
        title_block = QVBoxLayout()
        title = QLabel("Analytics")
        title.setProperty("class", "pageTitle")
        subtitle = QLabel("Visualize spending patterns with charts and statistics")
        subtitle.setProperty("class", "pageSubtitle")
        title_block.addWidget(title)
        title_block.addWidget(subtitle)
        header.addLayout(title_block)
        header.addStretch()

        header.addWidget(QLabel("Month:"))
        self.month_selector = QComboBox()
        self.month_selector.setMinimumWidth(140)
        self.month_selector.currentIndexChanged.connect(self.refresh)
        header.addWidget(self.month_selector)
        outer_layout.addLayout(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(16)

        stats_panel = QFrame()
        stats_panel.setProperty("class", "contentPanel")
        stats_layout = QGridLayout(stats_panel)
        stats_layout.setContentsMargins(16, 16, 16, 16)
        stats_layout.setSpacing(12)

        stat_definitions = [
            ("total_expenses", "Total Expenses"),
            ("average_expense", "Average Expense"),
            ("highest_expense", "Highest Expense"),
            ("transaction_count", "Transactions"),
        ]

        for index, (key, label_text) in enumerate(stat_definitions):
            box = QFrame()
            box.setProperty("class", "statBox")
            box_layout = QVBoxLayout(box)
            box_layout.setContentsMargins(12, 10, 12, 10)

            label = QLabel(label_text)
            label.setProperty("class", "statLabel")
            value = QLabel("—")
            value.setProperty("class", "statValue")
            self._stat_labels[key] = value

            box_layout.addWidget(label)
            box_layout.addWidget(value)
            stats_layout.addWidget(box, 0, index)

        scroll_layout.addWidget(stats_panel)

        charts_grid = QGridLayout()
        charts_grid.setSpacing(16)

        self._chart_containers["donut"] = self._create_chart_panel("Category Spending (Donut)")
        self._chart_containers["bar"] = self._create_chart_panel("Monthly Spending (Bar)")
        self._chart_containers["line"] = self._create_chart_panel("Daily Spending (Line)")
        self._chart_containers["payment"] = self._create_chart_panel("Payment Methods")

        charts_grid.addWidget(self._chart_containers["donut"]["panel"], 0, 0)
        charts_grid.addWidget(self._chart_containers["bar"]["panel"], 0, 1)
        charts_grid.addWidget(self._chart_containers["line"]["panel"], 1, 0)
        charts_grid.addWidget(self._chart_containers["payment"]["panel"], 1, 1)

        scroll_layout.addLayout(charts_grid)
        scroll.setWidget(scroll_content)
        outer_layout.addWidget(scroll)

    def _create_chart_panel(self, title: str) -> dict:
        """Create a panel container for embedding a chart."""
        panel = QFrame()
        panel.setProperty("class", "contentPanel")
        panel.setMinimumHeight(320)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(12, 12, 12, 12)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-weight: bold; color: #475569;")
        layout.addWidget(title_label)

        chart_layout = QVBoxLayout()
        layout.addLayout(chart_layout, stretch=1)

        return {"panel": panel, "layout": chart_layout}

    def _clear_layout(self, layout: QVBoxLayout) -> None:
        """Remove all widgets from a layout."""
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def refresh(self) -> None:
        """Reload analytics data and redraw charts."""
        records = self.expense_service.get_expenses_for_analytics()
        engine = AnalyticsEngine(records)

        available_months = engine.get_available_months()
        current_selection = self.month_selector.currentText()

        self.month_selector.blockSignals(True)
        self.month_selector.clear()
        self.month_selector.addItem("All Time")
        self.month_selector.addItems(available_months)

        if current_selection and self.month_selector.findText(current_selection) >= 0:
            self.month_selector.setCurrentText(current_selection)
        else:
            self.month_selector.setCurrentIndex(0)
        self.month_selector.blockSignals(False)

        selected_month = self.month_selector.currentText()
        month_filter = None if selected_month == "All Time" else selected_month

        stats = engine.get_summary_stats(month_filter)
        self._stat_labels["total_expenses"].setText(f"₹{stats['total_expenses']:,.2f}")
        self._stat_labels["average_expense"].setText(f"₹{stats['average_expense']:,.2f}")
        self._stat_labels["highest_expense"].setText(f"₹{stats['highest_expense']:,.2f}")
        self._stat_labels["transaction_count"].setText(str(stats["transaction_count"]))

        category_data = engine.get_category_spending(month_filter)
        monthly_data = engine.get_monthly_spending()
        daily_data = engine.get_daily_spending(month_filter)
        payment_data = engine.get_payment_method_spending(month_filter)

        chart_data = [
            ("donut", self.chart_generator.create_donut_chart(category_data)),
            ("bar", self.chart_generator.create_bar_chart(monthly_data, "Monthly Spending")),
            (
                "line",
                self.chart_generator.create_line_chart(
                    daily_data,
                    f"Daily Spending — {selected_month}",
                ),
            ),
            (
                "payment",
                self.chart_generator.create_horizontal_bar_chart(
                    payment_data, "Payment Method Breakdown"
                ),
            ),
        ]

        for key, canvas in chart_data:
            layout = self._chart_containers[key]["layout"]
            self._clear_layout(layout)
            layout.addWidget(canvas)

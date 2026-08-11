"""Reusable summary card widget for the dashboard."""

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


class SummaryCard(QFrame):
    """A card displaying a single summary statistic."""

    def __init__(self, title: str, value: str = "₹0.00", icon: str = "💰", parent=None):
        super().__init__(parent)
        self.setObjectName("summaryCard")
        self.setProperty("class", "summaryCard")
        self.setFrameShape(QFrame.StyledPanel)
        self.setMinimumHeight(100)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)

        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)

        self.title_label = QLabel(title)
        self.title_label.setProperty("class", "cardTitle")

        self.value_label = QLabel(value)
        self.value_label.setProperty("class", "cardValue")

        text_layout.addWidget(self.title_label)
        text_layout.addWidget(self.value_label)
        text_layout.addStretch()

        self.icon_label = QLabel(icon)
        self.icon_label.setProperty("class", "cardIcon")
        self.icon_label.setAlignment(Qt.AlignCenter)

        layout.addLayout(text_layout, stretch=1)
        layout.addWidget(self.icon_label)

    def set_value(self, value: str) -> None:
        """Update the displayed value."""
        self.value_label.setText(value)

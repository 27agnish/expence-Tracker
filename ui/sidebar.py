"""Sidebar navigation widget."""

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout, QWidget


class Sidebar(QFrame):
    """Left sidebar with navigation buttons."""

    page_changed = pyqtSignal(str)

    NAV_ITEMS = [
        ("Dashboard", "📊"),
        ("Expenses", "💳"),
        ("Analytics", "📈"),
        ("Settings", "⚙️"),
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setFixedWidth(220)
        self._buttons: dict[str, QPushButton] = {}
        self._active_page = "Dashboard"
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 24, 16, 20)
        layout.setSpacing(8)

        header = QWidget()
        header.setObjectName("sidebarHeader")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(10, 0, 10, 20)
        header_layout.setSpacing(4)

        title = QLabel("Expense Tracker")
        title.setObjectName("sidebarTitle")

        subtitle = QLabel("Personal Finance Manager")
        subtitle.setObjectName("sidebarTagline")

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        layout.addWidget(header)

        for page_name, icon in self.NAV_ITEMS:
            button = QPushButton(f"  {icon}  {page_name}")
            button.setProperty("class", "navButton")
            button.setProperty("active", page_name == self._active_page)
            button.setCursor(Qt.PointingHandCursor)
            button.clicked.connect(lambda checked, name=page_name: self.set_active_page(name))
            self._buttons[page_name] = button
            layout.addWidget(button)

        layout.addStretch()

        footer = QFrame()
        footer.setObjectName("sidebarFooter")
        footer_layout = QVBoxLayout(footer)
        footer_layout.setContentsMargins(10, 14, 10, 4)
        footer_layout.setSpacing(6)

        version_label = QLabel("Version 1.0")
        version_label.setObjectName("sidebarFooterVersion")

        badge_label = QLabel("●  Offline Mode")
        badge_label.setObjectName("sidebarFooterBadge")

        footer_layout.addWidget(version_label)
        footer_layout.addWidget(badge_label)
        layout.addWidget(footer)

    def set_active_page(self, page_name: str) -> None:
        """Highlight the active nav button and emit page change signal."""
        if page_name not in self._buttons:
            return

        self._active_page = page_name
        for name, button in self._buttons.items():
            button.setProperty("active", name == page_name)
            button.style().unpolish(button)
            button.style().polish(button)

        self.page_changed.emit(page_name)

"""Settings page for import/export and data management."""

from PyQt5.QtWidgets import (
    QFrame,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from services.expense_service import ExpenseService
from services.import_export_service import ImportExportService


class SettingsPage(QWidget):
    """Settings page with import/export and database utilities."""

    def __init__(
        self,
        expense_service: ExpenseService,
        import_export_service: ImportExportService,
        on_data_changed=None,
        parent=None,
    ):
        super().__init__(parent)
        self.expense_service = expense_service
        self.import_export_service = import_export_service
        self.on_data_changed = on_data_changed
        self._build_ui()

    def _build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        header = QVBoxLayout()
        title = QLabel("Settings")
        title.setProperty("class", "pageTitle")
        subtitle = QLabel("Import, export, and manage your expense data")
        subtitle.setProperty("class", "pageSubtitle")
        header.addWidget(title)
        header.addWidget(subtitle)
        layout.addLayout(header)

        export_panel = self._create_panel(
            "Export Data",
            "Save your expenses to CSV or Excel format using Pandas.",
        )
        export_layout = export_panel.layout()

        export_buttons = QHBoxLayout()
        csv_button = QPushButton("Export to CSV")
        csv_button.setProperty("class", "primaryButton")
        csv_button.clicked.connect(self._export_csv)

        excel_button = QPushButton("Export to Excel")
        excel_button.setProperty("class", "secondaryButton")
        excel_button.clicked.connect(self._export_excel)

        export_buttons.addWidget(csv_button)
        export_buttons.addWidget(excel_button)
        export_buttons.addStretch()
        export_layout.addLayout(export_buttons)
        layout.addWidget(export_panel)

        import_panel = self._create_panel(
            "Import Data",
            "Import expenses from a CSV file. Required columns: date, amount, category, description, payment_method.",
        )
        import_layout = import_panel.layout()

        import_buttons = QHBoxLayout()
        import_button = QPushButton("Import from CSV")
        import_button.setProperty("class", "primaryButton")
        import_button.clicked.connect(self._import_csv)

        sample_button = QPushButton("Download Sample CSV")
        sample_button.setProperty("class", "secondaryButton")
        sample_button.clicked.connect(self._download_sample)

        import_buttons.addWidget(import_button)
        import_buttons.addWidget(sample_button)
        import_buttons.addStretch()
        import_layout.addLayout(import_buttons)
        layout.addWidget(import_panel)

        danger_panel = self._create_panel(
            "Data Management",
            "Clear all expense records from the local SQLite database. This action cannot be undone.",
        )
        danger_layout = danger_panel.layout()

        clear_button = QPushButton("Clear All Expenses")
        clear_button.setProperty("class", "dangerButton")
        clear_button.clicked.connect(self._clear_all_data)
        danger_layout.addWidget(clear_button)
        layout.addWidget(danger_panel)

        info_panel = self._create_panel(
            "About",
            "Expense Tracker v1.0 — A desktop personal finance manager built with Python, PyQt5, "
            "SQLite, Pandas, NumPy, and Matplotlib. Works completely offline.",
        )
        layout.addWidget(info_panel)
        layout.addStretch()

    def _create_panel(self, title: str, description: str) -> QFrame:
        """Create a styled settings panel."""
        panel = QFrame()
        panel.setProperty("class", "contentPanel")
        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(20, 20, 20, 20)
        panel_layout.setSpacing(10)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #1E293B;")
        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setProperty("class", "pageSubtitle")

        panel_layout.addWidget(title_label)
        panel_layout.addWidget(desc_label)
        return panel

    def _notify_data_changed(self) -> None:
        """Notify the main window to refresh all pages."""
        if self.on_data_changed:
            self.on_data_changed()

    def _export_csv(self) -> None:
        """Export expenses to CSV."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export to CSV", "expenses.csv", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        success, message = self.import_export_service.export_to_csv(file_path)
        if success:
            QMessageBox.information(self, "Export Successful", message)
        else:
            QMessageBox.warning(self, "Export Failed", message)

    def _export_excel(self) -> None:
        """Export expenses to Excel."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Export to Excel", "expenses.xlsx", "Excel Files (*.xlsx)"
        )
        if not file_path:
            return

        success, message = self.import_export_service.export_to_excel(file_path)
        if success:
            QMessageBox.information(self, "Export Successful", message)
        else:
            QMessageBox.warning(self, "Export Failed", message)

    def _import_csv(self) -> None:
        """Import expenses from CSV with validation."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Import from CSV", "", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        success, message, _ = self.import_export_service.import_from_csv(file_path)
        if success:
            QMessageBox.information(self, "Import Successful", message)
            self._notify_data_changed()
        else:
            QMessageBox.warning(self, "Import Failed", message)

    def _download_sample(self) -> None:
        """Save a sample CSV template."""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Sample CSV", "sample_expenses.csv", "CSV Files (*.csv)"
        )
        if not file_path:
            return

        success, message = ImportExportService.generate_sample_csv(file_path)
        if success:
            QMessageBox.information(self, "Sample Created", message)
        else:
            QMessageBox.warning(self, "Error", message)

    def _clear_all_data(self) -> None:
        """Clear all expenses after confirmation."""
        reply = QMessageBox.warning(
            self,
            "Confirm Clear All",
            "This will permanently delete ALL expense records.\n\nAre you sure?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                self.expense_service.db.clear_all_expenses()
                QMessageBox.information(self, "Done", "All expenses have been cleared.")
                self._notify_data_changed()
            except Exception as exc:
                QMessageBox.critical(self, "Error", f"Failed to clear data: {exc}")

    def refresh(self) -> None:
        """Settings page has no dynamic data to refresh."""
        pass

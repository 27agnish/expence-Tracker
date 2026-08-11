"""Application-wide Qt stylesheet."""

APP_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #F1F5F9;
    color: #1E293B;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}

/* Sidebar */
#sidebar {
    background-color: #1E293B;
    border-right: 1px solid #334155;
}

#sidebar QWidget {
    background-color: transparent;
}

#sidebarHeader {
    background-color: transparent;
    border: none;
}

#sidebarTitle {
    color: #F8FAFC;
    font-size: 19px;
    font-weight: 700;
    padding: 0;
    background-color: transparent;
}

#sidebarTagline {
    color: #64748B;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.8px;
    padding: 0;
    background-color: transparent;
}

#sidebarFooter {
    background-color: transparent;
    border: none;
    border-top: 1px solid #334155;
}

#sidebarFooterVersion {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 500;
    padding: 0;
    background-color: transparent;
}

#sidebarFooterBadge {
    color: #6EE7B7;
    font-size: 10px;
    font-weight: 600;
    padding: 5px 10px;
    background-color: #1F3A32;
    border: 1px solid #065F46;
    border-radius: 12px;
    max-width: 120px;
}

QPushButton.navButton {
    background-color: transparent;
    color: #CBD5E1;
    border: none;
    border-radius: 8px;
    padding: 12px 16px;
    text-align: left;
    font-size: 13px;
}

QPushButton.navButton:hover {
    background-color: #334155;
    color: #F8FAFC;
}

QPushButton.navButton[active="true"] {
    background-color: #4F46E5;
    color: #FFFFFF;
    font-weight: bold;
}

/* Cards */
QFrame.summaryCard {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

QLabel.cardTitle {
    color: #64748B;
    font-size: 12px;
}

QLabel.cardValue {
    color: #1E293B;
    font-size: 22px;
    font-weight: bold;
}

QLabel.cardIcon {
    font-size: 24px;
}

/* Content area */
QFrame.contentPanel {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

QLabel.pageTitle {
    font-size: 22px;
    font-weight: bold;
    color: #1E293B;
}

QLabel.pageSubtitle {
    color: #64748B;
    font-size: 12px;
}

/* Tables */
QTableWidget {
    background-color: #FFFFFF;
    alternate-background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    gridline-color: #E2E8F0;
    selection-background-color: #EEF2FF;
    selection-color: #1E293B;
}

QHeaderView::section {
    background-color: #F8FAFC;
    color: #475569;
    padding: 8px;
    border: none;
    border-bottom: 2px solid #E2E8F0;
    font-weight: bold;
}

/* Inputs */
QLineEdit, QComboBox, QDateEdit, QDoubleSpinBox, QTextEdit, QSpinBox {
    background-color: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 8px 10px;
    color: #1E293B;
}

QLineEdit:focus, QComboBox:focus, QDateEdit:focus,
QDoubleSpinBox:focus, QTextEdit:focus {
    border: 1px solid #4F46E5;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

/* Buttons */
QPushButton.primaryButton {
    background-color: #4F46E5;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: bold;
}

QPushButton.primaryButton:hover {
    background-color: #4338CA;
}

QPushButton.secondaryButton {
    background-color: #FFFFFF;
    color: #475569;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 10px 18px;
}

QPushButton.secondaryButton:hover {
    background-color: #F8FAFC;
}

QPushButton.dangerButton {
    background-color: #FEE2E2;
    color: #DC2626;
    border: 1px solid #FECACA;
    border-radius: 8px;
    padding: 10px 18px;
}

QPushButton.dangerButton:hover {
    background-color: #FECACA;
}

QPushButton.iconButton {
    background-color: transparent;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 6px 10px;
    color: #475569;
}

QPushButton.iconButton:hover {
    background-color: #F1F5F9;
}

/* Scroll areas */
QScrollArea {
    border: none;
    background-color: transparent;
}

QScrollBar:vertical {
    background: #F1F5F9;
    width: 8px;
    border-radius: 4px;
}

QScrollBar::handle:vertical {
    background: #CBD5E1;
    border-radius: 4px;
    min-height: 30px;
}

/* Stats labels on analytics page */
QLabel.statLabel {
    color: #64748B;
    font-size: 11px;
}

QLabel.statValue {
    color: #1E293B;
    font-size: 18px;
    font-weight: bold;
}

QFrame.statBox {
    background-color: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}
"""

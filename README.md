# Expense Tracker

A professional desktop **Expense Tracker** application built with **Python** and **PyQt5**. Designed as a portfolio project for 2nd-year CSE students, it demonstrates object-oriented programming, GUI development, SQLite database management, and data analytics with Pandas, NumPy, and Matplotlib.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-5.15+-green.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

## Features

### Dashboard
- Summary cards: Total Spending, This Month, Today, Average Daily
- 5–10 most recent transactions in a clean table view

### Expense Management
- **Add**, **Edit**, **Delete**, **Search**, and **Filter** expenses
- Fields: ID, Date, Amount, Category, Description, Payment Method
- Input validation with friendly error messages

### Categories
Food, Travel, Shopping, Education, Entertainment, Bills, Healthcare, Subscriptions, Other

### Payment Methods
Cash, UPI, Debit Card, Credit Card, Net Banking, Other

### Analytics
- Summary statistics: total, average, highest expense, transaction count
- **Donut chart** — category-wise spending
- **Bar chart** — monthly spending trends
- **Line chart** — daily spending patterns
- **Horizontal bar chart** — payment method breakdown
- Month selector for filtered analytics

### Import / Export
- Export expenses to **CSV** and **Excel** (via Pandas)
- Import expenses from **CSV** with row-level validation
- Download a sample CSV template

### Database
- **SQLite** for permanent offline storage
- Auto-creates database and table on first launch
- Clean separation: no SQL in UI code

## Tech Stack

| Layer        | Technology                          |
|-------------|--------------------------------------|
| GUI         | PyQt5                               |
| Database    | SQLite3                             |
| Data        | Pandas, NumPy                       |
| Charts      | Matplotlib                          |
| Export      | openpyxl (Excel)                    |
| Language    | Python 3.9+                         |

## Project Structure

```
expense-tracker/
├── main.py                      # Application entry point
├── requirements.txt
├── README.md
├── models/
│   ├── expense.py               # Expense dataclass
│   └── constants.py             # Categories & payment methods
├── database/
│   └── db_manager.py            # SQLite operations
├── services/
│   ├── expense_service.py       # Business logic & validation
│   └── import_export_service.py # CSV/Excel import & export
├── analytics/
│   └── analytics_engine.py      # Pandas/NumPy statistics
├── charts/
│   └── chart_generator.py       # Matplotlib chart widgets
└── ui/
    ├── main_window.py           # Main window & navigation
    ├── sidebar.py               # Sidebar navigation
    ├── dashboard.py             # Dashboard page
    ├── expenses_page.py         # Expense CRUD page
    ├── analytics_page.py        # Analytics & charts page
    ├── settings_page.py         # Import/export settings
    ├── styles.py                # Application stylesheet
    └── widgets/
        ├── summary_card.py      # Dashboard summary cards
        └── expense_dialog.py    # Add/Edit expense dialog
```

## Installation

### 1. Clone or download the project

```bash
cd expense-tracker
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

## Usage

1. **Dashboard** — View spending summaries and recent transactions at a glance.
2. **Expenses** — Add new expenses, edit or delete existing ones, and use search/filters.
3. **Analytics** — Explore charts and statistics; select a month from the dropdown.
4. **Settings** — Export data to CSV/Excel, import from CSV, or clear all records.

## CSV Import Format

| Column          | Required | Example        |
|----------------|----------|----------------|
| date           | Yes      | 2026-08-01     |
| amount         | Yes      | 250.50         |
| category       | Yes      | Food           |
| description    | No       | Lunch          |
| payment_method | Yes      | UPI            |

Download a sample template from **Settings → Download Sample CSV**.

## Database Location

The SQLite database is stored at:

```
~/.expense_tracker/expenses.db
```

## Architecture Highlights

- **Modular OOP design** — each layer has a single responsibility
- **Model** (`Expense`) — data representation using Python dataclasses
- **Database** (`DatabaseManager`) — all SQL queries in one place
- **Service** (`ExpenseService`) — validation and business rules
- **Analytics** (`AnalyticsEngine`) — Pandas/NumPy computations
- **Charts** (`ChartGenerator`) — Matplotlib figures for PyQt
- **UI** — PyQt5 pages with no direct database access

## Screenshots

> Run the app and explore Dashboard, Expenses, Analytics, and Settings pages.

## Future Enhancements (Optional)

- Budget limits and alerts
- Multi-currency support
- Dark mode theme
- Expense receipt attachments

## Author

Built as a 2nd-year CSE portfolio project demonstrating Python desktop application development.

## License

MIT License — free to use, modify, and distribute.

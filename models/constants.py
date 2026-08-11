"""Application-wide constants for categories and payment methods."""

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Bills",
    "Healthcare",
    "Subscriptions",
    "Other",
]

PAYMENT_METHODS = [
    "Cash",
    "UPI",
    "Debit Card",
    "Credit Card",
    "Net Banking",
    "Other",
]

REQUIRED_CSV_COLUMNS = [
    "date",
    "amount",
    "category",
    "description",
    "payment_method",
]

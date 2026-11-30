
import math
import pandas as pd

CATEGORIES = [
    "Other",
    "Food",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Bills"
]

KEYWORDS = {
    "Food": [
        "starbucks", "chipotle", "mcdonald",
        "restaurant", "pizza", "doordash"
    ],
    "Transportation": [
        "uber", "lyft", "shell", "chevron", "parking"
    ],
    "Shopping": [
        "walmart", "target", "amazon", "costco"
    ],
    "Entertainment": [
        "netflix", "spotify", "cinema", "steam"
    ],
    "Bills": [
        "electric", "internet", "water bill", "insurance"
    ]
}


def load_transactions(file):
    df = pd.read_csv(file)

    required = ["date", "description", "amount"]

    if not all(col in df.columns for col in required):
        raise ValueError(
            "CSV must contain date, description, and amount."
        )

    df = df[required].copy()

    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["amount"] = pd.to_numeric(df["amount"], errors="raise")

    if df.isnull().any().any():
        raise ValueError("Transactions cannot contain missing values.")

    if not df["amount"].apply(math.isfinite).all():
        raise ValueError("Expense amounts must be finite numbers.")

    if (df["amount"] < 0).any():
        raise ValueError("Expense amounts cannot be negative.")

    return df


def suggest_category(description):
    description = description.lower()

    # Use simple keyword matching instead of an external API.
    for category, words in KEYWORDS.items():
        for word in words:
            if word in description:
                return category

    return "Other"


def add_categories(df):
    df = df.copy()

    df["category"] = df["description"].astype(str).apply(
        suggest_category
    )

    return df

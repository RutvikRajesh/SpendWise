
import pandas as pd

CATEGORIES = [
    "Other",
    "Food",
    "Transportation",
    "Shopping",
    "Entertainment",
    "Bills"
]


def load_transactions(file):
    # Require a consistent format for later spending calculations.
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

    if (df["amount"] < 0).any():
        raise ValueError("Expense amounts cannot be negative.")

    return df


def add_categories(df):
    # Unassigned expenses start as Other until the user changes them.
    df = df.copy()
    df["category"] = "Other"

    return df

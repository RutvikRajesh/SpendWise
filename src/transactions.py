
import pandas as pd


def load_transactions(file):
    # Check the required columns before processing the file.
    df = pd.read_csv(file)

    required = ["date", "description", "amount"]

    if not all(col in df.columns for col in required):
        raise ValueError("CSV must contain date, description, and amount.")

    df = df[required].copy()

    # Convert dates and amounts so they can be analyzed later.
    df["date"] = pd.to_datetime(df["date"], errors="raise")
    df["amount"] = pd.to_numeric(df["amount"], errors="raise")

    if df.isnull().any().any():
        raise ValueError("Transactions cannot contain missing values.")

    if (df["amount"] < 0).any():
        raise ValueError("Expense amounts cannot be negative.")

    return df

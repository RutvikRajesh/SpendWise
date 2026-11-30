
from pathlib import Path
import json
import pandas as pd

DATA_FILE = Path("data/transactions.csv")
BUDGET_FILE = Path("data/budget.json")

COLUMNS = ["date", "description", "amount", "category"]


def load_saved_transactions():
    if not DATA_FILE.exists():
        return pd.DataFrame(columns=COLUMNS)

    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"])
    return df


def save_transactions(df):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_FILE, index=False)


def add_new_transactions(existing, new):
    if existing.empty:
        combined = new.copy()
    else:
        combined = pd.concat([existing, new], ignore_index=True)

    combined["date"] = pd.to_datetime(combined["date"])

    # Keep existing categories when importing duplicate expenses.
    combined = combined.drop_duplicates(
        subset=["date", "description", "amount"],
        keep="first"
    )

    return combined.reset_index(drop=True)


def load_budgets():
    if not BUDGET_FILE.exists():
        return {}

    with open(BUDGET_FILE, "r") as file:
        return json.load(file)


def save_budgets(budgets):
    BUDGET_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Store budgets by month so previous limits are not overwritten.
    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)

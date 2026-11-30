
from pathlib import Path
import pandas as pd

DATA_FILE = Path("data/transactions.csv")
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

    # Keep dates consistent after combining transactions.
    combined["date"] = pd.to_datetime(combined["date"])

    # Keep existing categories when importing duplicate expenses.
    combined = combined.drop_duplicates(
        subset=["date", "description", "amount"],
        keep="first"
    )

    return combined.reset_index(drop=True)

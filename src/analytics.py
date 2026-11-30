
import pandas as pd


def get_months(transactions):
    dates = pd.to_datetime(transactions["date"])
    months = dates.dt.strftime("%Y-%m")

    return sorted(months.unique(), reverse=True)


def filter_by_month(transactions, month):
    dates = pd.to_datetime(transactions["date"])

    return transactions[dates.dt.strftime("%Y-%m") == month]


def total_spending(transactions):
    return round(transactions["amount"].sum(), 2)


def spending_by_category(transactions):
    # Group expenses by category for the spending charts.
    totals = transactions.groupby("category")["amount"].sum()
    return totals.reset_index()

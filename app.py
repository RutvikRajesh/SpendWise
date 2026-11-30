
import pandas as pd
import streamlit as st
import plotly.express as px
from datetime import date

from src.transactions import load_transactions, add_categories, CATEGORIES
from src.storage import (
    load_saved_transactions,
    save_transactions,
    add_new_transactions,
    load_budgets,
    save_budgets
)
from src.analytics import (
    get_months,
    filter_by_month,
    total_spending,
    spending_by_category
)

st.set_page_config(page_title="SpendWise")

st.title("SpendWise")
st.write("Keep track of your expenses and monthly budget.")

try:
    transactions = load_saved_transactions()
except (OSError, ValueError) as error:
    st.error(f"Could not load saved transactions: {error}")
    st.stop()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Transactions", "Budget"]
)

if page == "Dashboard":
    st.header("Dashboard")

    if transactions.empty:
        st.info("Import transactions to view your spending summary.")

    else:
        months = get_months(transactions)
        month = st.selectbox("Select a month", months)

        monthly = filter_by_month(transactions, month)
        total = total_spending(monthly)
        categories = spending_by_category(monthly)

        st.metric("Total spending", f"${total:.2f}")
        st.metric("Number of transactions", len(monthly))

        st.subheader("Spending by category")

        st.dataframe(
            categories,
            hide_index=True,
            column_config={
                "amount": st.column_config.NumberColumn(
                    "Amount", format="$%.2f"
                )
            }
        )

        if total > 0:
            pie = px.pie(
                categories,
                names="category",
                values="amount",
                title="Spending breakdown"
            )
            st.plotly_chart(pie)

            bar = px.bar(
                categories,
                x="category",
                y="amount",
                title="Expenses by category"
            )
            st.plotly_chart(bar)

elif page == "Transactions":
    st.header("Transactions")

    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

    if uploaded_file is not None:
        if st.button("Import Transactions"):
            try:
                new = load_transactions(uploaded_file)
                new = add_categories(new)

                old_count = len(transactions)

                combined = add_new_transactions(transactions, new)
                save_transactions(combined)
                transactions = combined

                added = len(transactions) - old_count
                st.success(f"Imported {added} new transactions.")

            except (ValueError, OSError, pd.errors.ParserError) as error:
                st.error(f"Could not import CSV: {error}")

    if transactions.empty:
        st.info("No transactions saved yet.")

    else:
        st.subheader("Categorize a transaction")

        selected = st.selectbox(
            "Select a transaction",
            transactions.index,
            format_func=lambda i: (
                f"{transactions.loc[i, 'description']} - "
                f"${transactions.loc[i, 'amount']:.2f}"
            )
        )

        category = st.selectbox("Select a category", CATEGORIES)

        if st.button("Apply Category"):
            transactions.loc[selected, "category"] = category

            try:
                save_transactions(transactions)
                st.success("Category saved.")
            except OSError as error:
                st.error(f"Could not save category: {error}")

        st.subheader("Your transactions")

        display = transactions.copy()
        display["date"] = pd.to_datetime(display["date"])
        display["date"] = display["date"].dt.strftime("%Y-%m-%d")

        st.dataframe(
            display,
            hide_index=True,
            column_config={
                "amount": st.column_config.NumberColumn(
                    "Amount", format="$%.2f"
                )
            }
        )

        st.write(f"Total transactions: {len(transactions)}")

elif page == "Budget":
    st.header("Monthly Budget")

    try:
        budgets = load_budgets()
    except (OSError, ValueError) as error:
        st.error(f"Could not load budgets: {error}")
        st.stop()

    current_month = date.today().strftime("%Y-%m")

    # Allow budgets even for months without any transactions.
    months = set(get_months(transactions))
    months.update(budgets.keys())
    months.add(current_month)

    month = st.selectbox(
        "Select a month",
        sorted(months, reverse=True)
    )

    budget = st.number_input(
        "Monthly budget ($)",
        min_value=0.0,
        value=float(budgets.get(month, 0)),
        step=10.0,
        key=f"budget_{month}"
    )

    if st.button("Save Budget"):
        if budget <= 0:
            st.error("Please enter a budget greater than zero.")
        else:
            budgets[month] = budget

            try:
                save_budgets(budgets)
                st.success("Budget saved.")
            except OSError as error:
                st.error(f"Could not save budget: {error}")
                st.stop()

    monthly = filter_by_month(transactions, month)
    spent = total_spending(monthly)

    st.subheader("Budget Summary")
    st.metric("Amount spent", f"${spent:.2f}")

    if month in budgets:
        saved_budget = budgets[month]
        remaining = round(saved_budget - spent, 2)

        st.metric("Monthly budget", f"${saved_budget:.2f}")
        st.metric("Remaining budget", f"${remaining:.2f}")

        # Limit the progress bar to 100% even when over budget.
        st.progress(min(spent / saved_budget, 1.0))

        st.write(f"{spent / saved_budget * 100:.1f}% of budget used")

        if remaining < 0:
            st.warning(f"You are ${abs(remaining):.2f} over budget.")
        elif remaining == 0:
            st.warning("You have reached your budget limit.")
        else:
            st.success("You are within your budget.")

    else:
        st.info("Set a monthly budget to track your spending.")

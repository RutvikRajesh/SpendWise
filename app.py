
import pandas as pd
import streamlit as st
import plotly.express as px

from src.transactions import load_transactions, add_categories, CATEGORIES
from src.storage import load_saved_transactions, save_transactions, add_new_transactions
from src.analytics import get_months, filter_by_month, total_spending, spending_by_category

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
    st.header("Budget")
    st.write("Your monthly budget will appear here.")

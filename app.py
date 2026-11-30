
import pandas as pd
import streamlit as st

from src.transactions import (
    load_transactions,
    add_categories,
    CATEGORIES
)

st.set_page_config(page_title="SpendWise")

st.title("SpendWise")
st.write("Track your expenses and monthly budget.")

page = st.sidebar.radio(
    "Pages",
    ["Dashboard", "Transactions", "Budget"]
)

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Your monthly spending summary will appear here.")

elif page == "Transactions":
    st.header("Transactions")

    uploaded_file = st.file_uploader(
        "Upload a CSV file",
        type="csv"
    )

    if uploaded_file is not None:
        try:
            transactions = load_transactions(uploaded_file)
            transactions = add_categories(transactions)

            st.success("File uploaded successfully.")
            st.write(f"Total transactions: {len(transactions)}")

            st.dataframe(
                transactions[["date", "description", "amount"]],
                hide_index=True
            )

            st.subheader("Categorize expenses")
            st.write("Select a category for each transaction.")

            # Separate dropdowns make categorization easier to understand.
            for index, row in transactions.iterrows():
                category = st.selectbox(
                    f"{row['description']} - ${row['amount']:.2f}",
                    CATEGORIES,
                    key=f"category_{index}"
                )

                transactions.loc[index, "category"] = category

            st.subheader("Categorized transactions")
            st.dataframe(transactions, hide_index=True)

        except (ValueError, pd.errors.ParserError) as error:
            st.error(f"Invalid CSV: {error}")

elif page == "Budget":
    st.header("Monthly Budget")
    st.write("Budget tracking will appear here.")

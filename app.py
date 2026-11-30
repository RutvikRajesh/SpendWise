
import pandas as pd
import streamlit as st
from src.transactions import load_transactions

st.set_page_config(page_title="SpendWise", page_icon="💰")

st.title("SpendWise")
st.write("A simple personal expense tracker.")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Transactions", "Budget"]
)

if page == "Dashboard":
    st.header("Spending Dashboard")
    st.info("Monthly spending summaries will appear here.")

elif page == "Transactions":
    st.header("Transactions")

    uploaded_file = st.file_uploader(
        "Upload your transactions CSV",
        type="csv"
    )

    if uploaded_file is not None:
        try:
            transactions = load_transactions(uploaded_file)

            st.success("CSV uploaded successfully!")
            st.dataframe(transactions, hide_index=True)
            st.write(f"Total transactions: {len(transactions)}")

        except (ValueError, pd.errors.ParserError) as error:
            st.error(f"Invalid CSV: {error}")

elif page == "Budget":
    st.header("Monthly Budget")
    st.info("Budget tracking will appear here.")

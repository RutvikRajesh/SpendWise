
import pandas as pd
import streamlit as st

from src.transactions import load_transactions, add_categories, CATEGORIES

st.set_page_config(page_title="SpendWise")

st.title("SpendWise")
st.write("Keep track of your expenses and monthly budget.")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Transactions", "Budget"]
)

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Your spending summary will appear here.")

elif page == "Transactions":
    st.header("Transactions")

    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")

    if uploaded_file is not None:
        try:
            # Keep transactions in memory when the page reruns.
            file_data = uploaded_file.getvalue()

            if st.session_state.get("file_data") != file_data:
                transactions = load_transactions(uploaded_file)
                st.session_state.transactions = add_categories(transactions)
                st.session_state.file_data = file_data

            transactions = st.session_state.transactions

            st.success("File uploaded successfully.")
            st.write(f"Total transactions: {len(transactions)}")

            if not transactions.empty:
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
                    st.success("Category updated.")

            st.subheader("Your transactions")
            st.dataframe(transactions, hide_index=True)

        except (ValueError, pd.errors.ParserError) as error:
            st.error(f"Invalid CSV: {error}")

elif page == "Budget":
    st.header("Budget")
    st.write("Your monthly budget will appear here.")

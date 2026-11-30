
import streamlit as st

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
    st.info("You will be able to upload and categorize expenses here.")

elif page == "Budget":
    st.header("Monthly Budget")
    st.info("Budget tracking will appear here.")

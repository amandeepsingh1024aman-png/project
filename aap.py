import streamlit as lackst
from finance_analyzer import analyze_finances
from gemini_advisor import get_financial_advice

st.title("AI Financial Advisor")

st.write("Get personalized financial planning using AI")

income = st.number_input("Monthly Income (₹)")
expenses = st.number_input("Monthly Expenses (₹)")
savings = st.number_input("Current Savings (₹)")
debt = st.number_input("Total Debt (₹)")
goal = st.text_input("Financial Goal (Example: Save ₹500000 in 3 years)")

if st.button("Analyze Finances"):

    analysis = analyze_finances(income, expenses, savings, debt)

    st.subheader("Financial Health")

    st.write("Savings Rate:", analysis["savings_rate"], "%")
    st.write("Debt Ratio:", analysis["debt_ratio"], "%")

    advice = get_financial_advice(income, expenses, savings, debt, goal)

    st.subheader("AI Financial Advice")

    st.write(advice)
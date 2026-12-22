import streamlit as st

st.set_page_config(page_title="SIP Calculator", page_icon="📈")
st.title("📈 SIP Calculator")

# 1. Inputs using st.number_input and st.slider
monthly_investment = st.number_input(
    "Monthly SIP Amount (₹)",
    min_value=500,
    max_value=1000000,
    value=10000,
    step=500,
)

years = st.slider(
    "Investment Duration (Years)",
    min_value=1,
    max_value=40,
    value=10,
)

annual_return = st.slider(
    "Expected Annual Return (%)",
    min_value=1.0,
    max_value=30.0,
    value=12.0,
    step=0.5,
)

# 2. SIP Calculation Formula: M = P × ({[1 + i]^n – 1} / i) × (1 + i)
months = years * 12
monthly_rate = (annual_return / 100) / 12

total_invested = monthly_investment * months
future_value = (
    monthly_investment
    * (((1 + monthly_rate) ** months - 1) / monthly_rate)
    * (1 + monthly_rate)
)
estimated_returns = future_value - total_invested

st.divider()

# 3. Output using st.metric
col1, col2, col3 = st.columns(3)

col1.metric("Invested Amount", f"₹{total_invested:,.0f}")
col2.metric("Estimated Returns", f"₹{estimated_returns:,.0f}")
col3.metric("Total Value", f"₹{future_value:,.0f}")

import streamlit as st

st.set_page_config(page_title="FD / Compound Interest Calculator", page_icon="🏦")
st.title("🏦 FD / Compound Interest Calculator")

# 1. Inputs
principal = st.number_input(
    "Deposit / Principal Amount (₹)",
    min_value=1000,
    max_value=100000000,
    value=100000,
    step=5000,
)

# Tenure unit choice using st.radio
tenure_unit = st.radio(
    "Tenure Unit",
    options=["Years", "Months"],
    horizontal=True,
)

if tenure_unit == "Years":
    tenure_value = st.slider("Duration (Years)", min_value=1, max_value=30, value=5)
    time_in_years = tenure_value
else:
    tenure_value = st.slider("Duration (Months)", min_value=1, max_value=120, value=18)
    time_in_years = tenure_value / 12

interest_rate = st.slider(
    "Annual Interest Rate (%)",
    min_value=1.0,
    max_value=15.0,
    value=7.0,
    step=0.1,
)

# Compounding frequency choice using st.selectbox
frequency_map = {
    "Quarterly (Standard Indian FD)": 4,
    "Monthly": 12,
    "Half-Yearly": 2,
    "Yearly": 1,
}

compounding_choice = st.selectbox(
    "Compounding Frequency",
    options=list(frequency_map.keys()),
    index=0,
)
n = frequency_map[compounding_choice]

# 2. Compound Interest Formula: A = P * (1 + r/n)^(n*t)
rate_decimal = interest_rate / 100
maturity_amount = principal * ((1 + (rate_decimal / n)) ** (n * time_in_years))
total_interest = maturity_amount - principal

st.divider()

# 3. Output Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Principal Amount", f"₹{principal:,.0f}")
col2.metric("Total Interest Earned", f"₹{total_interest:,.0f}")
col3.metric("Maturity Value", f"₹{maturity_amount:,.0f}")

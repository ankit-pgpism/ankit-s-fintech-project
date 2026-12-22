import streamlit as st

st.set_page_config(page_title="Stock P&L Calculator", page_icon="📊")
st.title("📊 Stock P&L Calculator")

# 1. Side-by-side inputs using st.columns
col_in1, col_in2, col_in3 = st.columns(3)

with col_in1:
    buy_price = st.number_input(
        "Buy Price (₹)",
        min_value=0.05,
        value=150.00,
        step=1.00,
        format="%.2f",
    )

with col_in2:
    sell_price = st.number_input(
        "Sell Price (₹)",
        min_value=0.05,
        value=180.00,
        step=1.00,
        format="%.2f",
    )

with col_in3:
    quantity = st.number_input(
        "Quantity (Shares)",
        min_value=1,
        value=50,
        step=1,
    )

# 2. P&L Calculations
invested_value = buy_price * quantity
current_value = sell_price * quantity
pnl = current_value - invested_value
pnl_percent = (pnl / invested_value) * 100

st.divider()

# 3. Side-by-side outputs with automatic green/red delta
col_out1, col_out2, col_out3 = st.columns(3)

col_out1.metric("Total Buy Value", f"₹{invested_value:,.2f}")
col_out2.metric("Total Sell Value", f"₹{current_value:,.2f}")
col_out3.metric(
    label="Net Profit / Loss",
    value=f"₹{pnl:,.2f}",
    delta=f"{pnl_percent:+.2f}%",
)

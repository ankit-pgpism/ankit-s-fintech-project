import streamlit as st

st.set_page_config(page_title="Brokerage & Tax Calculator", page_icon="🧾")
st.title("🧾 Brokerage & Tax Calculator")

# 1. Trade Type Toggle (Intraday vs Delivery)
is_intraday = st.toggle("Intraday Trade (Turn OFF for Equity Delivery)", value=True)
trade_mode = "Equity Intraday" if is_intraday else "Equity Delivery"
st.caption(f"Selected Segment: **{trade_mode}**")

# 2. Side-by-side Inputs
col1, col2, col3 = st.columns(3)

with col1:
    buy_price = st.number_input(
        "Buy Price (₹)", min_value=0.05, value=500.00, step=1.00, format="%.2f"
    )
with col2:
    sell_price = st.number_input(
        "Sell Price (₹)", min_value=0.05, value=520.00, step=1.00, format="%.2f"
    )
with col3:
    qty = st.number_input("Quantity", min_value=1, value=100, step=1)

# 3. Core Turnover & Gross P&L
buy_value = buy_price * qty
sell_value = sell_price * qty
total_turnover = buy_value + sell_value
gross_pnl = sell_value - buy_value

# 4. Indian Equity Charges & Tax Calculations (Standard Discount Broker + NSE Rates)
if is_intraday:
    # Intraday: ₹20 or 0.03% per executed order (whichever is lower)
    buy_brokerage = min(20.0, buy_value * 0.0003)
    sell_brokerage = min(20.0, sell_value * 0.0003)
    brokerage = buy_brokerage + sell_brokerage

    # STT: 0.025% on sell side only
    stt = round(sell_value * 0.00025)

    # Stamp Duty: 0.003% on buy side only
    stamp_duty = round(buy_value * 0.00003)
else:
    # Delivery: Zero brokerage (standard discount broker model)
    brokerage = 0.0

    # STT: 0.1% on both buy and sell sides
    stt = round(total_turnover * 0.001)

    # Stamp Duty: 0.015% on buy side only
    stamp_duty = round(buy_value * 0.00015)

# NSE Transaction Charges (0.00307% on total turnover) & SEBI Charges (₹10/crore = 0.0001%)
exchange_txn = total_turnover * 0.0000307
sebi_charges = total_turnover * 0.000001

# GST: 18% on (Brokerage + Exchange Transaction Charges + SEBI Charges)
gst = 0.18 * (brokerage + exchange_txn + sebi_charges)

# Total Charges & Net P&L
total_charges = brokerage + stt + exchange_txn + sebi_charges + stamp_duty + gst
net_pnl = gross_pnl - total_charges
breakeven_points = total_charges / qty

st.divider()

# 5. Summary Metrics
m1, m2, m3, m4 = st.columns(4)
m1.metric("Gross P&L", f"₹{gross_pnl:,.2f}")
m2.metric("Total Tax & Charges", f"₹{total_charges:,.2f}")
m3.metric(
    "Net Profit / Loss",
    f"₹{net_pnl:,.2f}",
    delta=f"{net_pnl - gross_pnl:,.2f} charges",
    delta_color="inverse" if total_charges > 0 else "off",
)
m4.metric("Breakeven", f"+₹{breakeven_points:.2f}/sh")

# 6. Expandable Detailed Breakdown
with st.expander("🔍 View Detailed Tax & Charges Breakdown", expanded=True):
    b_col1, b_col2 = st.columns(2)

    with b_col1:
        st.write(f"**Brokerage:** ₹{brokerage:,.2f}")
        st.write(f"**STT (Securities Transaction Tax):** ₹{stt:,.2f}")
        st.write(f"**GST (18%):** ₹{gst:,.2f}")

    with b_col2:
        st.write(f"**Exchange Txn Charges (NSE):** ₹{exchange_txn:,.2f}")
        st.write(f"**SEBI Turnover Fees:** ₹{sebi_charges:,.2f}")
        st.write(f"**Stamp Duty:** ₹{stamp_duty:,.2f}")

    st.caption(
        f"Total Turnover: ₹{total_turnover:,.2f} | "
        f"Note: Delivery sales may also incur ~₹15.93 DP charges per scrip/day."
    )

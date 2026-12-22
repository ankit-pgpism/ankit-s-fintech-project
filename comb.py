import streamlit as st

st.set_page_config(page_title="Financial Calculators", page_icon="💰")
st.title("💰 Financial Calculators")

# Create two tabs
tab_sip, tab_fd = st.tabs(["📈 SIP Calculator", "🏦 FD / Compound Interest"])

# ==========================================
# TAB 1: SIP CALCULATOR
# ==========================================
with tab_sip:
    st.subheader("Systematic Investment Plan (SIP)")

    monthly_investment = st.number_input(
        "Monthly SIP Amount (₹)",
        min_value=500,
        max_value=1000000,
        value=10000,
        step=500,
        key="sip_amount",
    )

    sip_years = st.slider(
        "Investment Duration (Years)",
        min_value=1,
        max_value=40,
        value=10,
        key="sip_years",
    )

    sip_return = st.slider(
        "Expected Annual Return (%)",
        min_value=1.0,
        max_value=30.0,
        value=12.0,
        step=0.5,
        key="sip_return",
    )

    # SIP Formula
    months = sip_years * 12
    monthly_rate = (sip_return / 100) / 12

    total_invested = monthly_investment * months
    future_value = (
        monthly_investment
        * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        * (1 + monthly_rate)
    )
    estimated_returns = future_value - total_invested

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Invested Amount", f"₹{total_invested:,.0f}")
    col2.metric("Estimated Returns", f"₹{estimated_returns:,.0f}")
    col3.metric("Total Value", f"₹{future_value:,.0f}")


# ==========================================
# TAB 2: FD / COMPOUND INTEREST CALCULATOR
# ==========================================
with tab_fd:
    st.subheader("Fixed Deposit (FD) / Compound Interest")

    principal = st.number_input(
        "Deposit / Principal Amount (₹)",
        min_value=1000,
        max_value=100000000,
        value=100000,
        step=5000,
        key="fd_principal",
    )

    tenure_unit = st.radio(
        "Tenure Unit",
        options=["Years", "Months"],
        horizontal=True,
        key="fd_unit",
    )

    if tenure_unit == "Years":
        tenure_value = st.slider(
            "Duration (Years)", min_value=1, max_value=30, value=5, key="fd_years"
        )
        time_in_years = tenure_value
    else:
        tenure_value = st.slider(
            "Duration (Months)", min_value=1, max_value=120, value=18, key="fd_months"
        )
        time_in_years = tenure_value / 12

    interest_rate = st.slider(
        "Annual Interest Rate (%)",
        min_value=1.0,
        max_value=15.0,
        value=7.0,
        step=0.1,
        key="fd_rate",
    )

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
        key="fd_freq",
    )
    n = frequency_map[compounding_choice]

    # Compound Interest Formula
    rate_decimal = interest_rate / 100
    maturity_amount = principal * ((1 + (rate_decimal / n)) ** (n * time_in_years))
    total_interest = maturity_amount - principal

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Principal Amount", f"₹{principal:,.0f}")
    col2.metric("Total Interest Earned", f"₹{total_interest:,.0f}")
    col3.metric("Maturity Value", f"₹{maturity_amount:,.0f}")
import streamlit as st

st.set_page_config(page_title="Financial & Trading Calculators", page_icon="💰", layout="wide")
st.title("💰 Financial & Trading Calculators")

# Create all four tabs
tab_sip, tab_fd, tab_pnl, tab_brokerage = st.tabs(
    [
        "📈 SIP Calculator",
        "🏦 FD / Compound Interest",
        "📊 Stock P&L",
        "🧾 Brokerage & Tax",
    ]
)

# ==========================================
# TAB 1: SIP CALCULATOR
# ==========================================
with tab_sip:
    st.subheader("Systematic Investment Plan (SIP)")

    monthly_investment = st.number_input(
        "Monthly SIP Amount (₹)",
        min_value=500,
        max_value=1000000,
        value=10000,
        step=500,
        key="sip_amount",
    )

    sip_years = st.slider(
        "Investment Duration (Years)",
        min_value=1,
        max_value=40,
        value=10,
        key="sip_years",
    )

    sip_return = st.slider(
        "Expected Annual Return (%)",
        min_value=1.0,
        max_value=30.0,
        value=12.0,
        step=0.5,
        key="sip_return",
    )

    months = sip_years * 12
    monthly_rate = (sip_return / 100) / 12

    total_invested = monthly_investment * months
    future_value = (
        monthly_investment
        * (((1 + monthly_rate) ** months - 1) / monthly_rate)
        * (1 + monthly_rate)
    )
    estimated_returns = future_value - total_invested

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Invested Amount", f"₹{total_invested:,.0f}")
    col2.metric("Estimated Returns", f"₹{estimated_returns:,.0f}")
    col3.metric("Total Value", f"₹{future_value:,.0f}")

# ==========================================
# TAB 2: FD / COMPOUND INTEREST CALCULATOR
# ==========================================
with tab_fd:
    st.subheader("Fixed Deposit (FD) / Compound Interest")

    principal = st.number_input(
        "Deposit / Principal Amount (₹)",
        min_value=1000,
        max_value=100000000,
        value=100000,
        step=5000,
        key="fd_principal",
    )

    tenure_unit = st.radio(
        "Tenure Unit",
        options=["Years", "Months"],
        horizontal=True,
        key="fd_unit",
    )

    if tenure_unit == "Years":
        tenure_value = st.slider(
            "Duration (Years)", min_value=1, max_value=30, value=5, key="fd_years"
        )
        time_in_years = tenure_value
    else:
        tenure_value = st.slider(
            "Duration (Months)", min_value=1, max_value=120, value=18, key="fd_months"
        )
        time_in_years = tenure_value / 12

    interest_rate = st.slider(
        "Annual Interest Rate (%)",
        min_value=1.0,
        max_value=15.0,
        value=7.0,
        step=0.1,
        key="fd_rate",
    )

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
        key="fd_freq",
    )
    n = frequency_map[compounding_choice]

    rate_decimal = interest_rate / 100
    maturity_amount = principal * ((1 + (rate_decimal / n)) ** (n * time_in_years))
    total_interest = maturity_amount - principal

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Principal Amount", f"₹{principal:,.0f}")
    col2.metric("Total Interest Earned", f"₹{total_interest:,.0f}")
    col3.metric("Maturity Value", f"₹{maturity_amount:,.0f}")

# ==========================================
# TAB 3: STOCK P&L CALCULATOR
# ==========================================
with tab_pnl:
    st.subheader("Stock Profit & Loss (P&L) Calculator")

    col_in1, col_in2, col_in3 = st.columns(3)

    with col_in1:
        pnl_buy = st.number_input(
            "Buy Price (₹)",
            min_value=0.05,
            value=150.00,
            step=1.00,
            format="%.2f",
            key="pnl_buy",
        )

    with col_in2:
        pnl_sell = st.number_input(
            "Sell Price (₹)",
            min_value=0.05,
            value=180.00,
            step=1.00,
            format="%.2f",
            key="pnl_sell",
        )

    with col_in3:
        pnl_qty = st.number_input(
            "Quantity (Shares)",
            min_value=1,
            value=50,
            step=1,
            key="pnl_qty",
        )

    invested_value = pnl_buy * pnl_qty
    current_value = pnl_sell * pnl_qty
    pnl = current_value - invested_value
    pnl_percent = (pnl / invested_value) * 100

    st.divider()

    col_out1, col_out2, col_out3 = st.columns(3)
    col_out1.metric("Total Buy Value", f"₹{invested_value:,.2f}")
    col_out2.metric("Total Sell Value", f"₹{current_value:,.2f}")
    col_out3.metric(
        label="Net Profit / Loss",
        value=f"₹{pnl:,.2f}",
        delta=f"{pnl_percent:+.2f}%",
    )

# ==========================================
# TAB 4: BROKERAGE & TAX CALCULATOR
# ==========================================
with tab_brokerage:
    st.subheader("Equity Brokerage & Tax Calculator")

    is_intraday = st.toggle(
        "Intraday Trade (Turn OFF for Equity Delivery)",
        value=True,
        key="brok_toggle",
    )
    trade_mode = "Equity Intraday" if is_intraday else "Equity Delivery"
    st.caption(f"Selected Segment: **{trade_mode}**")

    b_in1, b_in2, b_in3 = st.columns(3)

    with b_in1:
        brok_buy = st.number_input(
            "Buy Price (₹)",
            min_value=0.05,
            value=500.00,
            step=1.00,
            format="%.2f",
            key="brok_buy",
        )

    with b_in2:
        brok_sell = st.number_input(
            "Sell Price (₹)",
            min_value=0.05,
            value=520.00,
            step=1.00,
            format="%.2f",
            key="brok_sell",
        )

    with b_in3:
        brok_qty = st.number_input(
            "Quantity",
            min_value=1,
            value=100,
            step=1,
            key="brok_qty",
        )

    buy_value = brok_buy * brok_qty
    sell_value = brok_sell * brok_qty
    total_turnover = buy_value + sell_value
    gross_pnl = sell_value - buy_value

    if is_intraday:
        buy_brokerage = min(20.0, buy_value * 0.0003)
        sell_brokerage = min(20.0, sell_value * 0.0003)
        brokerage = buy_brokerage + sell_brokerage
        stt = round(sell_value * 0.00025)
        stamp_duty = round(buy_value * 0.00003)
    else:
        brokerage = 0.0
        stt = round(total_turnover * 0.001)
        stamp_duty = round(buy_value * 0.00015)

    exchange_txn = total_turnover * 0.0000307
    sebi_charges = total_turnover * 0.000001
    gst = 0.18 * (brokerage + exchange_txn + sebi_charges)

    total_charges = brokerage + stt + exchange_txn + sebi_charges + stamp_duty + gst
    net_pnl = gross_pnl - total_charges
    breakeven_points = total_charges / brok_qty

    st.divider()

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

    with st.expander("🔍 View Detailed Tax & Charges Breakdown", expanded=True):
        det1, det2 = st.columns(2)

        with det1:
            st.write(f"**Brokerage:** ₹{brokerage:,.2f}")
            st.write(f"**STT (Securities Transaction Tax):** ₹{stt:,.2f}")
            st.write(f"**GST (18%):** ₹{gst:,.2f}")

        with det2:
            st.write(f"**Exchange Txn Charges (NSE):** ₹{exchange_txn:,.2f}")
            st.write(f"**SEBI Turnover Fees:** ₹{sebi_charges:,.2f}")
            st.write(f"**Stamp Duty:** ₹{stamp_duty:,.2f}")

        st.caption(
            f"Total Turnover: ₹{total_turnover:,.2f} | "
            f"Note: Delivery sales may also incur ~₹15.93 DP charges per scrip/day."
        )

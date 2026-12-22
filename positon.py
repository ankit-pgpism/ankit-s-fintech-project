import math
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Position Size Calculator", page_icon="🎯", layout="wide")
st.title("🎯 Position Size & Risk Management Calculator")

# 1. Inputs in a clean 4-column layout
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_capital = st.number_input(
        "Total Trading Capital (₹)",
        min_value=1000,
        max_value=100000000,
        value=100000,
        step=5000,
    )

with col2:
    risk_percent = st.slider(
        "Risk per Trade (%)",
        min_value=0.25,
        max_value=10.0,
        value=1.0,
        step=0.25,
    )

with col3:
    entry_price = st.number_input(
        "Entry Price (₹)",
        min_value=1.0,
        value=500.0,
        step=1.0,
        format="%.2f",
    )

with col4:
    stop_loss = st.number_input(
        "Stop-Loss Price (₹)",
        min_value=0.5,
        value=475.0,
        step=1.0,
        format="%.2f",
    )

# 2. Validation & Core Position Sizing Math
risk_per_share = abs(entry_price - stop_loss)

if risk_per_share == 0:
    st.error("Entry Price and Stop-Loss Price cannot be the same.")
    st.stop()

trade_direction = "Long (Buy)" if entry_price > stop_loss else "Short (Sell)"
st.caption(f"Detected Trade Direction: **{trade_direction}** | Risk per Share: **₹{risk_per_share:,.2f}**")

# Risk amount in ₹
max_risk_amount = total_capital * (risk_percent / 100)

# Shares based purely on risk tolerance (rounded down to whole shares)
risk_based_shares = math.floor(max_risk_amount / risk_per_share)

# Cap shares at what total capital can actually afford (1x cash without leverage)
max_affordable_shares = math.floor(total_capital / entry_price)
recommended_shares = min(risk_based_shares, max_affordable_shares)

capital_required = recommended_shares * entry_price
capital_deployed_pct = (capital_required / total_capital) * 100
actual_risk_amount = recommended_shares * risk_per_share

st.divider()

# 3. Key Output Metrics
m1, m2, m3, m4 = st.columns(4)

m1.metric("Shares to Buy", f"{recommended_shares:,}")
m2.metric("Max Risk Amount", f"₹{actual_risk_amount:,.2f}", delta=f"{risk_percent:.2f}% of capital", delta_color="off")
m3.metric("Capital Required", f"₹{capital_required:,.2f}", delta=f"{capital_deployed_pct:.1f}% deployed", delta_color="off")
m4.metric("Risk per Share", f"₹{risk_per_share:,.2f}")

if risk_based_shares > max_affordable_shares:
    st.warning(
        f"⚠️ Your stop-loss is very tight! Based on risk alone you could buy **{risk_based_shares:,} shares**, "
        f"but your ₹{total_capital:,.0f} capital caps you at **{max_affordable_shares:,} shares** (without margin)."
    )

st.divider()

# 4. Data Table & Chart Across Risk Tiers (0.5% to 5.0%)
st.subheader("📊 Position Sizing Across Different Risk Levels")

risk_tiers = [0.5, 1.0, 1.5, 2.0, 3.0, 5.0]
rows = []

for r in risk_tiers:
    r_amount = total_capital * (r / 100)
    r_shares = min(math.floor(r_amount / risk_per_share), max_affordable_shares)
    cap_used = r_shares * entry_price
    rows.append(
        {
            "Risk %": f"{r:.1f}%",
            "Max Loss (₹)": round(r_shares * risk_per_share, 2),
            "Shares to Buy": r_shares,
            "Capital Required (₹)": round(cap_used, 2),
            "Capital Deployed (%)": round((cap_used / total_capital) * 100, 1),
        }
    )

df_tiers = pd.DataFrame(rows)

chart_col, table_col = st.columns([1.2, 1])

with chart_col:
    st.markdown("**Shares to Buy vs. Risk %**")
    st.bar_chart(df_tiers.set_index("Risk %")["Shares to Buy"])

with table_col:
    st.markdown("**Risk Tier Breakdown**")
    st.dataframe(df_tiers, use_container_width=True, hide_index=True)

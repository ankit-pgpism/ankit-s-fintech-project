import math
from datetime import date, timedelta
import pandas as pd
import streamlit as st
import yfinance as yf

st.set_page_config(
    page_title="All-in-One Finance & Trading Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 All-in-One Finance & Trading Dashboard")
st.write("10 interactive calculators, live market charts, and stateful portfolio tools in a single dashboard.")


# ==========================================
# CACHED YFINANCE HELPERS
# ==========================================
@st.cache_data(ttl=300)
def get_history(ticker: str, start: date, end: date) -> pd.DataFrame:
    df = yf.download(ticker, start=start, end=end, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df


@st.cache_data(ttl=60)
def get_latest_price(ticker: str) -> float | None:
    try:
        df = yf.download(ticker, period="5d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        if not df.empty:
            return float(df["Close"].dropna().iloc[-1])
    except Exception:
        return None
    return None


# ==========================================
# 10 MODULAR DASHBOARD WIDGET FUNCTIONS
# ==========================================
def render_sip_calculator():
    with st.container(border=True):
        st.subheader("1. 📈 SIP Calculator")
        monthly = st.number_input("Monthly SIP (₹)", 500, 1000000, 10000, step=500, key="d_sip_amt")
        years = st.slider("Duration (Years)", 1, 40, 10, key="d_sip_yrs")
        ret = st.slider("Expected Return (%)", 1.0, 30.0, 12.0, step=0.5, key="d_sip_ret")

        months = years * 12
        r = (ret / 100) / 12
        invested = monthly * months
        final_val = monthly * (((1 + r) ** months - 1) / r) * (1 + r)

        c1, c2, c3 = st.columns(3)
        c1.metric("Invested", f"₹{invested:,.0f}")
        c2.metric("Returns", f"₹{final_val - invested:,.0f}")
        c3.metric("Final Value", f"₹{final_val:,.0f}")


def render_fd_calculator():
    with st.container(border=True):
        st.subheader("2. 🏦 Compound Interest / FD")
        principal = st.number_input("Principal (₹)", 1000, 100000000, 100000, step=5000, key="d_fd_p")
        unit = st.radio("Tenure Unit", ["Years", "Months"], horizontal=True, key="d_fd_unit")
        if unit == "Years":
            t = st.slider("Years", 1, 30, 5, key="d_fd_y")
        else:
            t = st.slider("Months", 1, 120, 18, key="d_fd_m") / 12

        rate = st.slider("Interest Rate (%)", 1.0, 15.0, 7.0, step=0.1, key="d_fd_r")
        freq_map = {"Quarterly": 4, "Monthly": 12, "Half-Yearly": 2, "Yearly": 1}
        freq = st.selectbox("Compounding Frequency", list(freq_map.keys()), key="d_fd_freq")
        n = freq_map[freq]

        maturity = principal * ((1 + (rate / 100) / n) ** (n * t))
        c1, c2, c3 = st.columns(3)
        c1.metric("Principal", f"₹{principal:,.0f}")
        c2.metric("Interest", f"₹{maturity - principal:,.0f}")
        c3.metric("Maturity", f"₹{maturity:,.0f}")


def render_stock_pnl():
    with st.container(border=True):
        st.subheader("3. 📊 Stock P&L Calculator")
        c1, c2, c3 = st.columns(3)
        buy = c1.number_input("Buy Price (₹)", 0.05, value=150.0, step=1.0, key="d_pnl_b")
        sell = c2.number_input("Sell Price (₹)", 0.05, value=180.0, step=1.0, key="d_pnl_s")
        qty = c3.number_input("Quantity", 1, value=50, step=1, key="d_pnl_q")

        buy_val = buy * qty
        sell_val = sell * qty
        pnl = sell_val - buy_val
        pct = (pnl / buy_val) * 100

        m1, m2, m3 = st.columns(3)
        m1.metric("Buy Value", f"₹{buy_val:,.2f}")
        m2.metric("Sell Value", f"₹{sell_val:,.2f}")
        m3.metric("Profit / Loss", f"₹{pnl:,.2f}", delta=f"{pct:+.2f}%")


def render_brokerage_tax():
    with st.container(border=True):
        st.subheader("4. 🧾 Brokerage & Tax Calculator")
        is_intraday = st.toggle("Intraday Trade (OFF = Delivery)", value=True, key="d_brok_tog")

        c1, c2, c3 = st.columns(3)
        buy = c1.number_input("Buy (₹)", 0.05, value=500.0, step=1.0, key="d_brok_b")
        sell = c2.number_input("Sell (₹)", 0.05, value=520.0, step=1.0, key="d_brok_s")
        qty = c3.number_input("Qty", 1, value=100, step=1, key="d_brok_q")

        buy_val, sell_val = buy * qty, sell * qty
        turnover = buy_val + sell_val
        gross = sell_val - buy_val

        if is_intraday:
            brok = min(20.0, buy_val * 0.0003) + min(20.0, sell_val * 0.0003)
            stt = round(sell_val * 0.00025)
            stamp = round(buy_val * 0.00003)
        else:
            brok = 0.0
            stt = round(turnover * 0.001)
            stamp = round(buy_val * 0.00015)

        exch = turnover * 0.0000307
        sebi = turnover * 0.000001
        gst = 0.18 * (brok + exch + sebi)
        charges = brok + stt + exch + sebi + stamp + gst
        net = gross - charges

        m1, m2, m3 = st.columns(3)
        m1.metric("Gross P&L", f"₹{gross:,.2f}")
        m2.metric("Tax & Charges", f"₹{charges:,.2f}")
        m3.metric("Net Profit", f"₹{net:,.2f}", delta=f"-₹{charges:,.2f}", delta_color="inverse")

        with st.expander("View Tax & Fee Breakdown"):
            st.write(
                f"**Brokerage:** ₹{brok:,.2f} | **STT:** ₹{stt:,.2f} | **GST (18%):** ₹{gst:,.2f}  \n"
                f"**NSE Txn:** ₹{exch:,.2f} | **SEBI:** ₹{sebi:,.2f} | **Stamp Duty:** ₹{stamp:,.2f}"
            )


def render_position_size():
    with st.container(border=True):
        st.subheader("5. 🎯 Position Size Calculator")
        c1, c2, c3, c4 = st.columns(4)
        cap = c1.number_input("Capital (₹)", 1000, value=100000, step=5000, key="d_pos_cap")
        risk = c2.slider("Risk (%)", 0.25, 10.0, 1.0, step=0.25, key="d_pos_r")
        entry = c3.number_input("Entry (₹)", 1.0, value=500.0, step=1.0, key="d_pos_e")
        sl = c4.number_input("Stop-Loss (₹)", 0.5, value=475.0, step=1.0, key="d_pos_sl")

        diff = abs(entry - sl)
        if diff == 0:
            st.error("Entry and Stop-Loss cannot be equal.")
            return

        shares = min(math.floor((cap * (risk / 100)) / diff), math.floor(cap / entry))
        m1, m2, m3 = st.columns(3)
        m1.metric("Shares to Buy", f"{shares:,}")
        m2.metric("Max Risk", f"₹{shares * diff:,.2f}")
        m3.metric("Capital Used", f"₹{shares * entry:,.2f}")


def render_price_viewer():
    with st.container(border=True):
        st.subheader("6. 📉 Stock Price Viewer")

        nifty_top_10 = {
            "Reliance Industries (RELIANCE.NS)": "RELIANCE.NS",
            "HDFC Bank (HDFCBANK.NS)": "HDFCBANK.NS",
            "TCS (TCS.NS)": "TCS.NS",
            "Bharti Airtel (BHARTIARTL.NS)": "BHARTIARTL.NS",
            "ICICI Bank (ICICIBANK.NS)": "ICICIBANK.NS",
            "Infosys (INFY.NS)": "INFY.NS",
            "State Bank of India (SBIN.NS)": "SBIN.NS",
            "Larsen & Toubro (LT.NS)": "LT.NS",
            "ITC (ITC.NS)": "ITC.NS",
            "Hindustan Unilever (HINDUNILVR.NS)": "HINDUNILVR.NS",
            "Custom Ticker...": "CUSTOM",
        }

        c1, c2, c3 = st.columns([2, 1, 1])
        selected_label = c1.selectbox(
            "Select Stock (Top 10 Nifty)",
            options=list(nifty_top_10.keys()),
            index=0,
            key="d_pv_select",
        )
        start = c2.date_input("Start", value=date.today() - timedelta(days=365), key="d_pv_s")
        end = c3.date_input("End", value=date.today(), key="d_pv_e")

        if nifty_top_10[selected_label] == "CUSTOM":
            ticker = st.text_input("Enter Custom Ticker", value="TATAMOTORS.NS", key="d_pv_custom").upper().strip()
        else:
            ticker = nifty_top_10[selected_label]

        if ticker:
            df = get_history(ticker, start, end)
            if df.empty:
                st.warning("No data found. Check the ticker symbol or date range.")
            else:
                latest = float(df["Close"].iloc[-1])
                first = float(df["Close"].iloc[0])
                change_pct = ((latest - first) / first) * 100
                st.metric(f"{ticker} Close", f"₹{latest:,.2f}", delta=f"{change_pct:+.2f}%")
                st.line_chart(df["Close"], height=260)


def render_compare_stocks():
    with st.container(border=True):
        st.subheader("7. ⚖️ Compare Stocks (Normalized Returns %)")
        tickers = st.multiselect(
            "Select Tickers",
            ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS", "ITC.NS"],
            default=["RELIANCE.NS", "TCS.NS", "INFY.NS"],
            key="d_cmp_t",
        )
        if len(tickers) < 2:
            st.info("Pick at least 2 tickers.")
            return

        prices = pd.DataFrame()
        start, end = date.today() - timedelta(days=365), date.today()
        for t in tickers:
            df = get_history(t, start, end)
            if not df.empty:
                prices[t] = df["Close"]

        if not prices.empty:
            prices = prices.dropna()
            norm = ((prices / prices.iloc[0]) - 1) * 100
            st.line_chart(norm, height=260)


def render_moving_averages():
    with st.container(border=True):
        st.subheader("8. 〰️ Moving Average Crossover Explorer")
        c1, c2, c3 = st.columns([2, 1, 1])
        ticker = c1.text_input("Ticker", value="INFY.NS", key="d_ma_t").upper().strip()
        short_w = c2.slider("Short MA", 5, 50, 20, key="d_ma_s")
        long_w = c3.slider("Long MA", 20, 200, 50, key="d_ma_l")

        df = get_history(ticker, date.today() - timedelta(days=730), date.today())
        if df.empty:
            st.warning("No data found.")
            return

        data = df[["Close"]].copy()
        data[f"MA_{short_w}"] = data["Close"].rolling(short_w).mean()
        data[f"MA_{long_w}"] = data["Close"].rolling(long_w).mean()
        data = data.dropna()

        sig = (data[f"MA_{short_w}"] > data[f"MA_{long_w}"]).astype(int)
        cross = sig.diff()

        m1, m2, m3 = st.columns(3)
        m1.metric("Trend", "Bullish 🟢" if sig.iloc[-1] == 1 else "Bearish 🔴")
        m2.metric("Golden Crosses", int((cross == 1).sum()))
        m3.metric("Death Crosses", int((cross == -1).sum()))

        st.line_chart(data[["Close", f"MA_{short_w}", f"MA_{long_w}"]], height=260)


def render_watchlist():
    with st.container(border=True):
        st.subheader("9. 👀 Watchlist")
        if "watchlist" not in st.session_state:
            st.session_state.watchlist = ["RELIANCE.NS", "TCS.NS", "INFY.NS"]

        c1, c2 = st.columns([3, 1])
        new_t = c1.text_input("Add Ticker", placeholder="e.g. SBIN.NS", key="d_wl_in").upper().strip()
        c2.write("")
        c2.write("")
        if c2.button("Add", key="d_wl_add", use_container_width=True):
            if new_t and new_t not in st.session_state.watchlist:
                st.session_state.watchlist.append(new_t)
                st.rerun()

        for t in st.session_state.watchlist:
            col_a, col_b, col_c = st.columns([2, 2, 1])
            price = get_latest_price(t)
            col_a.write(f"**{t}**")
            col_b.write(f"₹{price:,.2f}" if price else "N/A")
            if col_c.button("✕", key=f"d_wl_del_{t}"):
                st.session_state.watchlist.remove(t)
                st.rerun()


def render_paper_trading():
    with st.container(border=True):
        st.subheader("10. 💼 Paper-Trading Portfolio")
        if "cash" not in st.session_state:
            st.session_state.cash = 1000000.0
        if "holdings" not in st.session_state:
            st.session_state.holdings = {}

        with st.form("d_pt_form", clear_on_submit=True):
            f1, f2, f3, f4 = st.columns([2, 1, 1, 1])
            ticker = f1.text_input("Ticker", value="RELIANCE.NS").upper().strip()
            side = f2.selectbox("Action", ["BUY", "SELL"])
            qty = f3.number_input("Qty", 1, value=10, step=1)
            f4.write("")
            f4.write("")
            submit = f4.form_submit_button("Trade", use_container_width=True)

            if submit and ticker:
                price = get_latest_price(ticker)
                if not price:
                    st.error("Invalid ticker.")
                else:
                    val = price * qty
                    if side == "BUY":
                        if val > st.session_state.cash:
                            st.error("Not enough virtual cash.")
                        else:
                            st.session_state.cash -= val
                            h = st.session_state.holdings.get(ticker, {"qty": 0, "avg": 0.0})
                            new_q = h["qty"] + qty
                            st.session_state.holdings[ticker] = {
                                "qty": new_q,
                                "avg": ((h["qty"] * h["avg"]) + val) / new_q,
                            }
                            st.success(f"Bought {qty} {ticker} @ ₹{price:,.2f}")
                    else:
                        h = st.session_state.holdings.get(ticker)
                        if not h or h["qty"] < qty:
                            st.error("Not enough shares to sell.")
                        else:
                            st.session_state.cash += val
                            if h["qty"] == qty:
                                del st.session_state.holdings[ticker]
                            else:
                                st.session_state.holdings[ticker]["qty"] -= qty
                            st.success(f"Sold {qty} {ticker} @ ₹{price:,.2f}")

        rows, holdings_val, invested_val = [], 0.0, 0.0
        for t, h in st.session_state.holdings.items():
            cmp = get_latest_price(t) or h["avg"]
            inv, cur = h["qty"] * h["avg"], h["qty"] * cmp
            invested_val += inv
            holdings_val += cur
            rows.append(
                {
                    "Ticker": t,
                    "Qty": h["qty"],
                    "Avg (₹)": round(h["avg"], 2),
                    "CMP (₹)": round(cmp, 2),
                    "Value (₹)": round(cur, 2),
                    "P&L (₹)": round(cur - inv, 2),
                }
            )

        m1, m2, m3 = st.columns(3)
        m1.metric("Cash", f"₹{st.session_state.cash:,.0f}")
        m2.metric("Holdings", f"₹{holdings_val:,.0f}")
        m3.metric(
            "Total P&L",
            f"₹{holdings_val - invested_val:,.0f}",
            delta=f"{holdings_val - invested_val:+,.0f}",
        )

        if rows:
            df_h = pd.DataFrame(rows)
            t_col, c_col = st.columns([1.3, 1])
            t_col.dataframe(df_h, use_container_width=True, hide_index=True)
            alloc = pd.DataFrame(
                {
                    "Asset": ["Cash"] + df_h["Ticker"].tolist(),
                    "Value": [st.session_state.cash] + df_h["Value (₹)"].tolist(),
                }
            ).set_index("Asset")
            c_col.bar_chart(alloc, height=200)


# ==========================================
# SINGLE DASHBOARD GRID LAYOUT
# ==========================================
tab_calc, tab_charts, tab_state = st.tabs(
    [
        "🧮 1–5: Investment & Trading Calculators",
        "📈 6–8: Market Data & Charts",
        "💼 9–10: Watchlist & Paper Trading",
    ]
)

with tab_calc:
    row1_left, row1_right = st.columns(2)
    with row1_left:
        render_sip_calculator()
    with row1_right:
        render_fd_calculator()

    row2_left, row2_right = st.columns(2)
    with row2_left:
        render_stock_pnl()
    with row2_right:
        render_brokerage_tax()

    render_position_size()

with tab_charts:
    c_left, c_right = st.columns(2)
    with c_left:
        render_price_viewer()
    with c_right:
        render_compare_stocks()

    render_moving_averages()

with tab_state:
    s_left, s_right = st.columns([1, 1.6])
    with s_left:
        render_watchlist()
    with s_right:
        render_paper_trading()

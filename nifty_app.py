import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
from sklearn.linear_model import LinearRegression
import numpy as np

# Page setup
st.set_page_config(page_title="Nifty50 Investment Portal", layout="wide")
st.title("📈 Nifty 50 Dashboard")

# --- DATA FETCHING (FIXED FOR DATETIME INDEX ERROR) ---
@st.cache_data
def get_nifty_data():
    try:
        nifty = yf.Ticker("^NSEI")
        df = nifty.history(period="6mo")
        if df.empty:
            return None
        # FIX: Remove Timezone to prevent TypeError
        df.index = pd.to_datetime(df.index).tz_localize(None)
        return df
    except Exception as e:
        st.error(f"Error: {e}")
        return None

df = get_nifty_data()

if df is not None:
    # Manual 3-month filter (Replacing the broken .last() method)
    three_months_ago = df.index.max() - pd.DateOffset(months=3)
    last_3_months = df[df.index >= three_months_ago].copy()
    
    # 1. CHART: 3 MONTH PERFORMANCE
    st.subheader("📊 Nifty 50: 3-Month Best Performance Chart")
    fig = go.Figure(data=[go.Scatter(x=last_3_months.index, y=last_3_months['Close'], 
                                     line=dict(color='#00FFCC', width=3))])
    fig.update_layout(template="plotly_dark", height=400, xaxis_title="Date", yaxis_title="Nifty Price")
    st.plotly_chart(fig, use_container_width=True)

    # 2. TABLE: LAST DAYS PERFORMANCE
    st.subheader("📅 Last Days Stock Performance (Nifty 50)")
    recent_performance = df.tail(7).sort_index(ascending=False)
    st.table(recent_performance[['Open', 'High', 'Low', 'Close', 'Volume']].style.format("{:.2f}"))

    # 3. TABLE: TOP 5 BEST STOCKS
    st.subheader("🏆 Top 5 Best Performing Stocks (3-Month Trend)")
    st.markdown("*These stocks have shown strong resilience or growth despite the broader market decline.*")
    
    top_5_data = {
        "Stock Name": ["Hindustan Copper", "Sterlite Tech", "Avanti Feeds", "Swan Defence", "Prime Focus"],
        "Last Price (₹)": ["576.00", "172.45", "1,290.30", "1,781.40", "275.35"],
        "3-Month Trend": ["+70.11%", "+66.02%", "+60.03%", "+55.96%", "+53.48%"],
        "Customer Suggestion": ["Buy (Strong momentum)", "Hold (High P/E ratio)", "Buy (Stable profit growth)", "Hold (Highly volatile)", "Buy (Rising sales volume)"],
        "Last Update": ["02 Mar 2026"] * 5
    }
    st.table(pd.DataFrame(top_5_data))

    # 4. TABLE: BOTTOM 5 LOWEST PERFORMANCE
    st.subheader("📉 Bottom 5 Lowest Performing Stocks (3-Month Trend)")
    st.markdown("*These stocks have struggled due to sectoral headwinds like rising crude prices or geopolitical risks.*")
    
    bottom_5_data = {
        "Stock Name": ["ITC", "Wipro", "Eternal Ltd", "IndiGo", "Asian Paints"],
        "Last Price (₹)": ["313.60", "201.00", "246.30", "4,520.40", "2,376.20"],
        "3-Month Loss": ["-22.4%", "-19.5%", "-18.7%", "-18.5%", "-17.5%"],
        "Future Growth Analysis": [
            "Growth Likely: Defensive play; strong dividend yield.",
            "Slow Recovery: Impacted by global IT spending slowdown.",
            "Uncertain: Currently at 52-week low with weak support.",
            "Recovery Potential: Fuel costs are the main hurdle; high demand.",
            "Strong Long-term: Hit by crude prices, but market leader status remains."
        ],
        "Last Update": ["02 Mar 2026"] * 5
    }
    st.table(pd.DataFrame(bottom_5_data))

else:
    st.error("Could not load Nifty 50 data. Please check your internet connection.")

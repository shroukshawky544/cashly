app.py
%writefile app.py
import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Cashly - Smart Cash Intelligence", page_icon="💸", layout="wide")
st.title("💸 Cashly")
st.caption("Smart Cash Intelligence | Global Company Cash Budget Generator")
st.markdown("---")
company = st.text_input("🔍 اكتبي اسم أي شركة مقيدة في البورصة", "Apple")
if st.button("✨ Generate Cashly Report"):
    with st.spinner(f"Cashly بتحلل {company}..."):
        try:
            search = yf.Search(company, max_results=1)
            if not search.quotes:
                st.error("مش لاقي الشركة، جربي بالانجليزي")
                st.stop()
            ticker_symbol = search.quotes[0]['symbol']
            ticker = yf.Ticker(ticker_symbol)
            info = ticker.info
            st.success(f"✅ Found: {info.get('longName', company)} ({ticker_symbol})")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Stock Price", f"${info.get('currentPrice', 0)}")
            col2.metric("Annual Revenue", f"${info.get('totalRevenue', 0):,}")
            col3.metric("Net Income", f"${info.get('netIncomeToCommon', 0):,}")
            col4.metric("Total Cash", f"${info.get('totalCash', 0):,}")
            st.header("📊 Cashly - 12 Month Forecast")
            revenue = info.get('totalRevenue', 1000000) / 12
            cash = info.get('totalCash', 200000)
            months = pd.date_range(start=pd.Timestamp.now(), periods=12, freq='ME')
            budget = pd.DataFrame({
                "Month": months.strftime("%b %Y"),
                "Expected Inflow": [revenue * 1.1]*12,
                "Expected Outflow": [revenue * 0.7]*12,
                "Cash Balance": [cash + (revenue*0.3)*i for i in range(1,13)]
            })
            st.dataframe(budget, use_container_width=True)
            fig = px.area(budget, x="Month", y="Cash Balance", title="Cashly Cash Trend")
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"Error: {e}")
st.markdown("---")
st.caption("Built with ❤️ by Cashly Team | 2026")

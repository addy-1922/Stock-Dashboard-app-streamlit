import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Stock Dashboard", layout="wide")

st.title("Stock Market Dashboard")


stock = st.sidebar.text_input("Enter Stock Symbol", "AAPL")
start = st.sidebar.date_input("Start Date", pd.to_datetime("2020-01-01"))
end = st.sidebar.date_input("End Date", pd.to_datetime("today"))


df = yf.download(stock, start=start, end=end)

if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

st.subheader(" Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Current Price", round(df['Close'].iloc[-1], 2))
col2.metric("High", round(df['High'].max(), 2))
col3.metric("Low", round(df['Low'].min(), 2))
col4.metric("Volume", int(df['Volume'].iloc[-1]))


st.subheader("Price Chart")
st.line_chart(df['Close'])


st.subheader("Volume")
st.bar_chart(df['Volume'])




st.subheader("Moving Averages")

if len(df) >= 200:

    df['MA50'] = df['Close'].rolling(50).mean()
    df['MA200'] = df['Close'].rolling(200).mean()

    df_ma = df[['Close', 'MA50', 'MA200']].dropna()

    if not df_ma.empty:
        st.line_chart(df_ma)
    else:
        st.warning("Not enough data after cleaning")

else:
    st.warning("Increase date range (need 200+ rows)")

st.subheader("Raw Data")
st.dataframe(df)
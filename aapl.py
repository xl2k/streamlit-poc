import streamlit as st
import yfinance as yf
import time

st.title("Real-Time Stock Tracker")

# Set refresh interval in seconds
refresh_interval = 10

ticker = st.text_input("Enter stock ticker:", value="AAPL")
if ticker:
    pass
    stock = yf.Ticker(ticker)
    data = stock.history(period="1d", interval="1m")
    st.line_chart(data['Close'])

    st.write(f"Auto-refreshing every {refresh_interval} seconds...")
    time.sleep(refresh_interval)
    #st.experimental_rerun()


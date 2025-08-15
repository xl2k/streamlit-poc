
import streamlit as st
import pandas as pd
from alpha_vantage.timeseries import TimeSeries
import io

st.set_page_config(layout="wide")

st.title("Stock Price Query App")

st.write("Get a free API key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key)")
api_key = st.text_input("Enter your Alpha Vantage API Key:", type="password")

tickers_input = st.text_input("Enter stock tickers (comma-separated)", "AAPL,MSFT,GOOG")

if 'stock_data' not in st.session_state:
    st.session_state.stock_data = None

if st.button("Get Stock Prices"):
    if not api_key:
        st.warning("Please enter your Alpha Vantage API key.")
    elif not tickers_input:
        st.warning("Please enter at least one stock ticker.")
    else:
        tickers = [ticker.strip().upper() for ticker in tickers_input.split(',')]
        data = []
        ts = TimeSeries(key=api_key, output_format='pandas')
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, ticker in enumerate(tickers):
            status_text.text(f"Fetching quote for {ticker}...")
            try:
                quote_data, meta_data = ts.get_quote_endpoint(symbol=ticker)
                if not quote_data.empty:
                    price = quote_data['05. price'][0]
                    open_price = quote_data['02. open'][0]
                    high = quote_data['03. high'][0]
                    low = quote_data['04. low'][0]
                    volume = quote_data['06. volume'][0]
                    data.append({"Ticker": ticker, "Price": price, "Open": open_price, "High": high, "Low": low, "Volume": volume})
                else:
                    st.error(f"Could not retrieve data for ticker: {ticker}. Please check the ticker symbol.")
            except Exception as e:
                st.error(f"An error occurred for ticker {ticker}: {e}")
            progress_bar.progress((i + 1) / len(tickers))
        
        status_text.text("All quotes fetched!")
        
        if data:
            st.session_state.stock_data = pd.DataFrame(data)
        else:
            st.session_state.stock_data = None

if st.session_state.stock_data is not None:
    st.dataframe(st.session_state.stock_data)
    
    st.subheader("Intraday Price Chart")
    
    df = st.session_state.stock_data
    chart_ticker = st.selectbox("Select a ticker to chart:", options=df['Ticker'])
    interval = st.selectbox("Select interval:", options=['1min', '5min', '15min', '30min', '60min'], index=1)

    if chart_ticker and api_key:
        try:
            status_text = st.empty()
            status_text.text(f"Fetching intraday data for {chart_ticker}...")
            
            ts = TimeSeries(key=api_key, output_format='pandas')
            intraday_data, meta_data = ts.get_intraday(symbol=chart_ticker, interval=interval, outputsize='compact')
            
            intraday_data.rename(columns={'4. close': 'Price'}, inplace=True)
            
            st.line_chart(intraday_data['Price'])
            status_text.text(f"Displaying chart for {chart_ticker}")

        except Exception as e:
            st.error(f"Could not retrieve intraday data for {chart_ticker}. The free API has limitations on call frequency. Please wait a moment and try again. Error: {e}")


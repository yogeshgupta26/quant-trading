import os
import sys

# Ensure the project root is on sys.path so top-level imports like data.market_data work
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from data.market_data import get_data

# from strategies.ema_strategy import (
#     generate_signals
# )
from strategies.scalping_strategy import (
    generate_signals
)

from core.backtest_engine import (
    run_backtest
)

st.title(
    "Quant Trading Dashboard"
)

symbol = st.text_input(
    "Symbol",
    "RELIANCE.NS"
)

timeframe = st.selectbox(
    "Timeframe",
    [
        "1m",
        "5m",
        "15m",
        "30m",
        "1h",
        "1d"
    ]
)

period = st.selectbox(
    "Period",
    [
        "1d",
        "5d",
        "1mo",
        "3mo",
        "1y"
    ]
)
strategy = st.selectbox(
    "Strategy",
    [
        "EMA",
        "ORB",
        "30m",
        "1h",
        "1d"
    ]
)
strategy = st.selectbox(
    "Strategy",
    [
        "EMA",
        "ORB",
        "VWAP",
        "SCALPING",
        "SUPERTREND"
    ]
)

if st.button("Run"):

    df = get_data(symbol, period=period, interval=timeframe)
    entries, exits = generate_signals(df)

    pf = run_backtest(
        df["Close"],
        entries,
        exits
    )

    st.write(
        pf.stats()
    )

    st.plotly_chart(
        pf.plot(),
        use_container_width=True
    )
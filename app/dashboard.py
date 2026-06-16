import os
import sys

# Ensure the project root is on sys.path so top-level imports like data.market_data work
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from data.market_data import get_data

from strategies.ema_strategy import (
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

if st.button("Run"):

    df = get_data(symbol)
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
import pandas as pd
import yfinance as yf


def get_data(symbol,   period="30d",   interval="5m"):

    df = yf.download(
        symbol,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False
    )

    # Flatten single-symbol MultiIndex columns returned by yfinance.
    if isinstance(df.columns, pd.MultiIndex):
        if df.columns.nlevels == 2 and df.columns.get_level_values(1).nunique() == 1:
            df.columns = df.columns.get_level_values(0)

    return df
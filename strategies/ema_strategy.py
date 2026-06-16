import pandas as pd
import vectorbt as vbt


def generate_signals(df):

    close = df["Close"]
    if isinstance(close, pd.DataFrame):
        if close.shape[1] == 1:
            close = close.iloc[:, 0]
        else:
            raise ValueError(
                "EMA strategy expects single-symbol close data, got multiple columns."
            )

    close = close.dropna()
    if close.empty:
        raise ValueError("Close price series is empty after dropping NaN values.")

    ema20 = vbt.MA.run(close, 20).ma
    ema50 = vbt.MA.run(close, 50).ma

    # If vectorbt returns single-column DataFrames, squeeze them into Series first.
    ema20 = ema20.squeeze()
    ema50 = ema50.squeeze()

    # Align EMA outputs so labels match before comparison.
    ema20, ema50 = ema20.align(ema50, join="inner")

    entries = (ema20 > ema50).fillna(False).astype(bool)
    exits = (ema20 < ema50).fillna(False).astype(bool)

    entries = entries.reindex(close.index, fill_value=False)
    exits = exits.reindex(close.index, fill_value=False)

    return entries, exits
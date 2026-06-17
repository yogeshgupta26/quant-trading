import pandas as pd
import vectorbt as vbt


def generate_signals(df, fast=9, slow=21):
    if fast >= slow:
        raise ValueError("fast must be less than slow for EMA crossover strategy")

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

    ema_fast = vbt.MA.run(close, fast).ma
    ema_slow = vbt.MA.run(close, slow).ma

    # If vectorbt returns single-column DataFrames, squeeze them into Series first.
    ema_fast = ema_fast.squeeze()
    ema_slow = ema_slow.squeeze()

    # Align EMA outputs so labels match before comparison.
    ema_fast, ema_slow = ema_fast.align(ema_slow, join="inner")

    entries = (ema_fast > ema_slow).fillna(False).astype(bool)
    exits = (ema_fast < ema_slow).fillna(False).astype(bool)

    entries = entries.reindex(close.index, fill_value=False)
    exits = exits.reindex(close.index, fill_value=False)

    return entries, exits
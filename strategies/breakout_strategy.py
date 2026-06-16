def generate_signals(df, lookback=20):

    close = df["Close"]

    high = close.rolling(lookback).max()
    low = close.rolling(lookback).min()

    entries = close > high.shift(1)
    exits = close < low.shift(1)

    return entries, exits
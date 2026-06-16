import vectorbt as vbt


def run_backtest(
        close,
        entries,
        exits,
        capital=100000):

    close = close.dropna()
    entries = entries.reindex(close.index, fill_value=False).fillna(False).astype(bool)
    exits = exits.reindex(close.index, fill_value=False).fillna(False).astype(bool)

    portfolio = vbt.Portfolio.from_signals(
        close,
        entries,
        exits,
        init_cash=capital,
        fees=0.001,
        slippage=0.001
    )

    return portfolio
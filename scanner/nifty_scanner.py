from config.symbols import NIFTY50
from data.market_data import get_data
from strategies.ema_strategy import generate_signals


def scan():

    results = []

    for symbol in NIFTY50:

        try:

            df = get_data(symbol)

            entries, exits = generate_signals(df)

            signal = "HOLD"

            if entries.iloc[-1]:
                signal = "BUY"

            elif exits.iloc[-1]:
                signal = "SELL"

            results.append({
                "symbol": symbol,
                "signal": signal
            })

        except Exception:
            pass

    return results
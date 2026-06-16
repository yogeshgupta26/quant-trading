from pathlib import Path

text = '''import unittest

from config.symbols import NIFTY50
from data.market_data import get_data


class TestMarketData(unittest.TestCase):

    def test_get_data_live_nifty50(self):
        """Live integration test using Yahoo Finance data for NIFTY symbols."""
        for symbol in NIFTY50:
            df = get_data(symbol, period="1mo")

            self.assertGreater(
                len(df),
                0,
                f"{symbol} returned no data from Yahoo Finance"
            )
            self.assertIn("Close", df.columns)
            self.assertIn("Open", df.columns)
            self.assertIn("High", df.columns)
            self.assertIn("Low", df.columns)
            self.assertIn("Volume", df.columns)


if __name__ == "__main__":
    unittest.main()
'''

Path('tests/test_market_data.py').write_text(text, encoding='utf-8')

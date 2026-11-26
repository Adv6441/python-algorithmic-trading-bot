import unittest
import pandas as pd
from bot import backtest, load_prices

class BacktestTests(unittest.TestCase):

    def test_no_lookahead(self):
        d = backtest(pd.DataFrame({'close': range(1, 31)}), 2, 4)
        self.assertEqual(d.position.iloc[3], 0)
        self.assertEqual(d.position.iloc[4], 1)

    def test_flat_prices(self):
        d = backtest(pd.DataFrame({'close': [100] * 30}), 2, 4)
        self.assertEqual(d.equity.iloc[-1], 10000)

    def test_invalid_window(self):
        with self.assertRaises(ValueError):
            backtest(pd.DataFrame({'close': [1, 2, 3]}), 3, 2)

    def test_sample(self):
        self.assertEqual(len(load_prices('sample_prices.csv')), 120)
if __name__ == '__main__':
    unittest.main()

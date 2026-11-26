"""Educational long-only moving average backtest; no live orders."""
import argparse
import logging
import pandas as pd
import matplotlib.pyplot as plt
import urllib.request
import json

def load_prices(path=None, symbol='BTC-USD'):
    if path:
        data = pd.read_csv(path)
    else:
        url = f'https://api.exchange.coinbase.com/products/{symbol}/candles?granularity=86400'
        req = urllib.request.Request(url, headers={'User-Agent': 'EducationalBacktest/1.0'})
        with urllib.request.urlopen(req, timeout=20) as response:
            rows = json.load(response)
        data = pd.DataFrame(rows, columns=['date', 'low', 'high', 'open', 'close', 'volume'])
        data['date'] = pd.to_datetime(data['date'], unit='s', utc=True)
    data['date'] = pd.to_datetime(data['date'], utc=True)
    data['close'] = pd.to_numeric(data['close'])
    if data['close'].isna().any() or (data['close'] <= 0).any() or data['date'].isna().any() or data['date'].duplicated().any():
        raise ValueError('Invalid or duplicate price records')
    return data.sort_values('date').reset_index(drop=True)

def backtest(data, short=5, long=20, capital=10000, fee=0.001):
    if not 0 < short < long <= len(data) or capital <= 0 or (not 0 <= fee < 1):
        raise ValueError('Invalid parameters')
    d = data.copy()
    # Compare the short and long moving averages.
    d['short_ma'] = d.close.rolling(short).mean()
    d['long_ma'] = d.close.rolling(long).mean()
    d['signal'] = (d.short_ma > d.long_ma).astype(int)
    # Use yesterday's signal for today's return.
    d['position'] = d.signal.shift(1, fill_value=0)
    d['trade'] = d.position.diff().fillna(d.position)
    d['return'] = d.close.pct_change().fillna(0)
    d['strategy_return'] = d.position * d['return'] - fee * d.trade.abs()
    d['equity'] = capital * (1 + d.strategy_return).cumprod()
    d['benchmark'] = capital * d.close / d.close.iloc[0]
    return d

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--csv', default='sample_prices.csv')
    p.add_argument('--live-data', action='store_true')
    p.add_argument('--symbol', default='BTC-USD')
    p.add_argument('--short', type=int, default=5)
    p.add_argument('--long', type=int, default=20)
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO)
    try:
        d = backtest(load_prices(None if a.live_data else a.csv, a.symbol), a.short, a.long)
        d.to_csv('results.csv', index=False)
        d.plot(x='date', y=['equity', 'benchmark'], title='Simulated portfolio vs buy and hold')
        plt.ylabel('USD')
        plt.tight_layout()
        plt.savefig('performance.png')
        plt.close()
        logging.info('Final simulated equity: %.2f; position changes: %d', d.equity.iloc[-1], int(d.trade.abs().sum()))
    except Exception as e:
        logging.error('%s', e)
        raise SystemExit(1)
if __name__ == '__main__':
    main()

# Python algorithmic trading backtest
Educational simulation of a moving-average crossover strategy. No brokerage integration or real orders.

## Run
Install Python 3.10+. From this folder run `python -m pip install -r requirements.txt`, then `python bot.py`. Run `python -m unittest -v` for tests. The default CSV contains synthetic sample prices, not actual market history. Optional `python bot.py --live-data` retrieves historical daily candles from Coinbase's public REST API (network availability may vary).

## How it works
A short moving average above a long moving average produces a long signal; otherwise the strategy holds cash. Signals are shifted one row to avoid using the current closing price to decide the same period's return. Position changes incur a simplified fee. Outputs are `results.csv` and `performance.png`, comparing simulated equity with buy-and-hold.

## Limitations
Simplified close-to-close model, no slippage, liquidity constraints, taxes, or live execution. Results are not evidence of future profitability. This is a learning project, not investment advice.

## Development note
This starter project was created with AI assistance. Review and test the code before extending it.

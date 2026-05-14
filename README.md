# python-quant-tools

Simple Python tools for working with market data and trade history analysis.

## Files

- `loader.py` — loads OHLCV data from a CSV file and resamples it to another interval.
- `trades_analyzer.py` — analyzes a list of trades and prints a report (P&L, win rate, drawdown, etc.).

## Requirements

- Python 3.10+
- pandas >= 2.0.0

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python loader.py            # CSV must have: timestamp, open, high, low, close, volume
python trades_analyzer.py   # prints a trading history report
```

Note: data file paths are hardcoded — adjust the `path` variable in `loader.py` for your setup.

## Roadmap

- [ ] SMA signal generation
- [ ] Entry/exit logic
- [ ] Full backtesting engine
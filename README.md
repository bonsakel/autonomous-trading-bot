# Autonomous Trading Bot (Python)

This repository contains a minimal, fully-contained Python project scaffold for an autonomous trading bot. It includes modules for data ingestion (Alpha Vantage), two Backtrader strategies (mean-reversion and momentum), a backtesting harness, risk management, and a paper-trading execution manager.

Setup
1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Set your Alpha Vantage API key in environment or create a `.env` with:

```
ALPHAVANTAGE_API_KEY=your_api_key_here
```

Running backtests

```bash
python main.py --backtest --strategy mean_reversion --symbol SPY
python main.py --backtest --strategy momentum --symbol SPY
```

Paper trading (fetch latest quote):

```bash
python main.py --paper --strategy momentum --symbol SPY
```

Project layout

- `config.py`: global settings
- `main.py`: CLI entrypoint
- `src/`
  - `data/`: Alpha Vantage client and helpers
  - `strategies/`: Backtrader strategy implementations
  - `backtesting/`: Backtester harness and analyzers
  - `risk/`: risk management module (stop-loss, position sizing)
  - `execution/`: paper execution + trade manager
  - `utils/`: helper functions



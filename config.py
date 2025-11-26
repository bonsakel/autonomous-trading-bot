"""Project configuration.

Place your Alpha Vantage API key in a `.env` file as ALPHAVANTAGE_API_KEY
or set the environment variable `ALPHAVANTAGE_API_KEY`.
"""
from pathlib import Path
import os

# Base project dir
BASE_DIR = Path(__file__).resolve().parent

# Alpha Vantage config
ALPHAVANTAGE_API_KEY = os.environ.get("ALPHAVANTAGE_API_KEY")
# Example symbol used for default backtests
DEFAULT_SYMBOL = "SPY"

# Backtest settings
BACKTEST_START = "2013-01-01"
BACKTEST_END = "2025-01-01"

# Execution / paper trading settings
PAPER_ACCOUNT_STARTING_CAPITAL = 100000

# Performance goals (informational)
TARGET_SHARPE = 1.8
TARGET_ANNUAL_RETURN = 0.20

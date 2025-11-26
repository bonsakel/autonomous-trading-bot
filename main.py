"""Entry point for running backtests or paper trading.

Usage examples:
  python main.py --backtest --strategy mean_reversion
  python main.py --paper --strategy momentum

The Alpha Vantage API key is required for live data ingestion. Put it
in a `.env` file or export `ALPHAVANTAGE_API_KEY`.
"""
import argparse
import os
from dotenv import load_dotenv

load_dotenv()

from src.backtesting.backtester import Backtester
from src.strategies.mean_reversion import MeanReversionStrategy
from src.strategies.momentum import MomentumStrategy
from src.data.alpha_vantage import AlphaVantageClient
from config import DEFAULT_SYMBOL


def main():
    parser = argparse.ArgumentParser(description="Autonomous Trading Bot runner")
    parser.add_argument("--backtest", action="store_true", help="Run backtests")
    parser.add_argument("--paper", action="store_true", help="Run paper trading simulation")
    parser.add_argument("--strategy", choices=["mean_reversion", "momentum"], default="mean_reversion")
    parser.add_argument("--symbol", default=DEFAULT_SYMBOL)
    args = parser.parse_args()

    # select strategy
    if args.strategy == "mean_reversion":
        Strategy = MeanReversionStrategy
    else:
        Strategy = MomentumStrategy

    if args.backtest:
        bt = Backtester()
        bt.run(args.symbol, Strategy)

    if args.paper:
        # for paper mode we use live feed + paper execution (not a full loop here)
        av = AlphaVantageClient()
        print("Fetching latest quote for:", args.symbol)
        quote = av.get_latest_quote(args.symbol)
        print("Latest quote:", quote)


if __name__ == "__main__":
    main()

"""Backtesting harness using Backtrader.

Runs historical tests and computes performance metrics.
"""
from __future__ import annotations
import backtrader as bt
import pandas as pd
from typing import Type
from config import BACKTEST_START, BACKTEST_END, PAPER_ACCOUNT_STARTING_CAPITAL
from src.data.alpha_vantage import AlphaVantageClient
import datetime


class PandasData(bt.feeds.PandasData):
    params = (('datetime', None), ('open', 'Open'), ('high', 'High'), ('low', 'Low'), ('close', 'Close'), ('volume', 'Volume'), ('openinterest', None))


class Backtester:
    def __init__(self, starting_cash: float = PAPER_ACCOUNT_STARTING_CAPITAL):
        self.starting_cash = starting_cash
        self.av = AlphaVantageClient()

    def _prepare_data(self, symbol: str) -> pd.DataFrame:
        df = self.av.get_daily_adjusted(symbol)
        df = df[[c for c in ['Open', 'High', 'Low', 'Close', 'Volume'] if c in df.columns]]
        df = df.loc[BACKTEST_START:BACKTEST_END]
        return df

    def _add_analyzers(self, cerebro: bt.Cerebro):
        cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
        cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
        cerebro.addanalyzer(bt.analyzers.AnnualReturn, _name='annreturn')

    def run(self, symbol: str, Strategy: Type[bt.Strategy]):
        print(f"Running backtest for {symbol} with strategy {Strategy.__name__}")
        df = self._prepare_data(symbol)
        cerebro = bt.Cerebro()
        cerebro.broker.setcash(self.starting_cash)
        datafeed = PandasData(dataname=df)
        cerebro.adddata(datafeed)
        cerebro.addstrategy(Strategy)
        self._add_analyzers(cerebro)
        start_val = cerebro.broker.getvalue()
        results = cerebro.run()
        strat = results[0]
        end_val = cerebro.broker.getvalue()
        pnl = end_val - start_val
        print(f"Start value: {start_val:.2f}")
        print(f"End value: {end_val:.2f}")
        print(f"P&L: {pnl:.2f}")
        # analyzers
        sharpe = strat.analyzers.sharpe.get_analysis() if hasattr(strat, 'analyzers') else {}
        dd = strat.analyzers.drawdown.get_analysis() if hasattr(strat, 'analyzers') else {}
        ann = strat.analyzers.annreturn.get_analysis() if hasattr(strat, 'analyzers') else {}
        print("Analyzers:")
        print("Sharpe:", sharpe)
        print("Drawdown:", dd)
        print("Annual Returns:", ann)

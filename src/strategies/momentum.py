"""Momentum Backtrader strategy.

Simple momentum using RSI and EMA cross confirmation.
"""
from __future__ import annotations
import backtrader as bt


class MomentumStrategy(bt.Strategy):
    params = dict(
        ema_short=12,
        ema_long=26,
        rsi_period=14,
        rsi_buy=50,
        stake=100,
        stop_loss_pct=0.03,
    )

    def __init__(self):
        self.dataclose = self.datas[0].close
        self.ema_short = bt.indicators.ExponentialMovingAverage(self.datas[0], period=self.p.ema_short)
        self.ema_long = bt.indicators.ExponentialMovingAverage(self.datas[0], period=self.p.ema_long)
        self.rsi = bt.indicators.RSI(self.datas[0], period=self.p.rsi_period)
        self.cross = bt.indicators.CrossOver(self.ema_short, self.ema_long)
        self.order = None

    def notify_order(self, order):
        if order.status in [order.Submitted, order.Accepted]:
            return
        self.order = None

    def next(self):
        if self.order:
            return

        if not self.position:
            if self.cross[0] > 0 and self.rsi[0] > self.p.rsi_buy:
                self.order = self.buy(size=self.p.stake)
        else:
            if self.cross[0] < 0 or self.rsi[0] < 40:
                self.order = self.close()

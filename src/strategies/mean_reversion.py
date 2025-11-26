"""Mean-Reversion Backtrader strategy.

Uses a moving average envelope: buy when price under lower band, sell when above upper band.
"""
from __future__ import annotations
import backtrader as bt


class MeanReversionStrategy(bt.Strategy):
    params = dict(
        period=20,
        devfactor=1.5,
        stake=100,
        stop_loss_pct=0.02,
    )

    def __init__(self):
        self.dataclose = self.datas[0].close
        self.sma = bt.indicators.SimpleMovingAverage(self.datas[0], period=self.p.period)
        self.std = bt.indicators.StandardDeviation(self.datas[0], period=self.p.period)
        self.upper = self.sma + (self.std * self.p.devfactor)
        self.lower = self.sma - (self.std * self.p.devfactor)
        self.order = None

    def notify_order(self, order):
        if order.status in [order.Accepted, order.Submitted]:
            return
        self.order = None

    def next(self):
        if self.order:
            return

        if not self.position:
            # buy signal
            if self.dataclose[0] < self.lower[0]:
                size = self.p.stake
                self.order = self.buy(size=size)
                # attach stop-loss via bracket not directly supported here; handled by risk manager in paper execution
        else:
            # sell signal
            if self.dataclose[0] > self.upper[0]:
                self.order = self.close()

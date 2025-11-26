"""Paper execution simulator.

Provides a minimal order execution class that simulates fills and maintains cash/positions.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict
import datetime


@dataclass
class Order:
    symbol: str
    size: int
    price: float
    timestamp: datetime.datetime = field(default_factory=datetime.datetime.utcnow)


class PaperExecution:
    def __init__(self, starting_capital: float = 100000.0):
        self.cash = starting_capital
        self.positions: Dict[str, int] = {}
        self.fill_log = []

    def submit_market_order(self, symbol: str, size: int, price: float) -> Order:
        cost = size * price
        if cost > self.cash and size > 0:
            # reduce size to maximum affordable
            size = int(self.cash // price)
            cost = size * price
        self.cash -= cost
        self.positions[symbol] = self.positions.get(symbol, 0) + size
        order = Order(symbol=symbol, size=size, price=price)
        self.fill_log.append(order)
        return order

    def submit_close(self, symbol: str, price: float) -> Order:
        size = self.positions.get(symbol, 0)
        if size <= 0:
            return None
        proceeds = size * price
        self.cash += proceeds
        self.positions[symbol] = 0
        order = Order(symbol=symbol, size=-size, price=price)
        self.fill_log.append(order)
        return order

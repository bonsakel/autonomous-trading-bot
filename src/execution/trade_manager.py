"""TradeManager connects strategy signals to the execution engine.

In this simplified project, it receives signals (symbol, side, price, size)
and routes them to `PaperExecution`.
"""
from __future__ import annotations
from typing import Optional
from .execution import PaperExecution


class TradeManager:
    def __init__(self, execution: Optional[PaperExecution] = None):
        self.exec = execution or PaperExecution()

    def handle_signal(self, symbol: str, side: str, price: float, size: int):
        """Process a signal: 'buy' or 'sell'.

        Returns the executed Order object.
        """
        side = side.lower()
        if side == 'buy':
            return self.exec.submit_market_order(symbol, size, price)
        elif side == 'sell':
            # in paper engine, sell closes position
            return self.exec.submit_close(symbol, price)
        else:
            raise ValueError("Unknown side: must be 'buy' or 'sell'")

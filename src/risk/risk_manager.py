"""Risk manager: stop-loss and dynamic position sizing.

Provides simple helpers used by the execution engine or strategies.
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class RiskConfig:
    max_risk_per_trade: float = 0.01  # fraction of capital
    max_drawdown: float = 0.05  # target maximum drawdown for paper trading


class RiskManager:
    """Simple risk manager.

    - `position_size` computes shares to buy based on stop loss distance and capital.
    """

    def __init__(self, capital: float, config: RiskConfig = RiskConfig()):
        self.capital = capital
        self.config = config

    def position_size(self, price: float, stop_loss_price: float) -> int:
        """Compute position size (integer shares) given a stop-loss price.

        size = (capital * max_risk_per_trade) / (price - stop_loss_price)
        """
        risk_amount = self.capital * self.config.max_risk_per_trade
        per_share_risk = max(1e-8, abs(price - stop_loss_price))
        raw = int(risk_amount / per_share_risk)
        return max(1, raw)

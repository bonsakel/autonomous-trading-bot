"""Helper utilities: metrics, data transforms."""
from __future__ import annotations
import numpy as np
import pandas as pd


def compute_annualized_return(returns: pd.Series) -> float:
    """Compute annualized return from daily returns."""
    avg_daily = returns.mean()
    return (1 + avg_daily) ** 252 - 1


def compute_sharpe(returns: pd.Series, risk_free: float = 0.0) -> float:
    excess = returns - (risk_free / 252)
    if returns.std() == 0:
        return np.nan
    return np.sqrt(252) * excess.mean() / returns.std()

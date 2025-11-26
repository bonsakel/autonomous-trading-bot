"""Alpha Vantage client for fetching live and historical data.

This module wraps the `alpha_vantage` package and provides a small caching
layer to reduce latency for repeated calls when possible.
"""
from __future__ import annotations
import time
import requests
from functools import lru_cache
from typing import Dict, Any
import pandas as pd
from alpha_vantage.timeseries import TimeSeries
from config import ALPHAVANTAGE_API_KEY


class AlphaVantageClient:
    """Simple Alpha Vantage client.

    Notes:
    - Put `ALPHAVANTAGE_API_KEY` in your environment.
    - The free tier has strict rate limits — avoid tight loops.
    """

    def __init__(self, api_key: str = None, output_format: str = "pandas"):
        self.api_key = api_key or ALPHAVANTAGE_API_KEY
        if not self.api_key:
            raise RuntimeError("Alpha Vantage API key not set. Set ALPHAVANTAGE_API_KEY")
        self.ts = TimeSeries(key=self.api_key, output_format=output_format)

    @lru_cache(maxsize=128)
    def get_daily_adjusted(self, symbol: str, outputsize: str = "full") -> pd.DataFrame:
        """Fetch daily adjusted historical prices as a DataFrame.

        Caching reduces repeated latency for the same symbol.
        """
        data, meta = self.ts.get_daily_adjusted(symbol=symbol, outputsize=outputsize)
        # alpha_vantage returns DataFrame with columns like '1. open'
        data.columns = [c.split('. ', 1)[1] if '. ' in c else c for c in data.columns]
        data.index = pd.to_datetime(data.index)
        # keep commonly used columns
        data = data.rename(columns={
            'open': 'Open', 'high': 'High', 'low': 'Low', 'close': 'Close', 'adjusted close': 'Adj Close',
            'volume': 'Volume'
        })
        return data.sort_index()

    def get_latest_quote(self, symbol: str) -> Dict[str, Any]:
        """Get the latest quote using global quote endpoint.

        Falls back to a requests call if the wrapper doesn't support endpoint.
        """
        # use requests to be explicit and minimal
        url = "https://www.alphavantage.co/query"
        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol,
            "apikey": self.api_key,
        }
        start = time.time()
        r = requests.get(url, params=params, timeout=10)
        latency = (time.time() - start) * 1000
        r.raise_for_status()
        payload = r.json()
        quote = payload.get("Global Quote", {})
        # minimal reshaping
        if quote:
            return {k.split('. ', 1)[1] if '. ' in k else k: v for k, v in quote.items()}
        return payload

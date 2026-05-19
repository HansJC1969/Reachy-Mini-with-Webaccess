"""
Financial services tool for reachy_mini_conversation_app.

Provides real-time stock quotes, cryptocurrency prices, forex exchange rates,
and market indices using Yahoo Finance (yfinance). No API key required.

Set REACHY_MINI_EXTERNAL_TOOLS_DIRECTORY to point at this file's parent
directory and AUTOLOAD_EXTERNAL_TOOLS=true so the app picks it up automatically.

Symbol examples:
  Stocks:   AAPL, TSLA, MSFT, SAP.DE
  Crypto:   BTC-USD, ETH-USD, SOL-USD
  Forex:    EURUSD=X, GBPUSD=X, USDJPY=X
  Indices:  ^GSPC (S&P 500), ^GDAXI (DAX), ^DJI (Dow Jones)
"""
import logging
from typing import Any, Dict

from reachy_mini_conversation_app.tools.core_tools import Tool, ToolDependencies

logger = logging.getLogger(__name__)

try:
    import yfinance as yf

    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    logger.warning("yfinance is not installed — FinancialData tool disabled")


class FinancialData(Tool):
    """Retrieve real-time stock, crypto, forex, and index prices."""

    name = "get_financial_data"
    description = (
        "Retrieve real-time financial market data: stock prices, cryptocurrency "
        "prices, forex exchange rates, and market indices. "
        "Use this whenever the user asks about current financial prices or rates — "
        "for example: Apple or Tesla stock, Bitcoin or Ethereum price, "
        "EUR/USD exchange rate, or how the S&P 500 or DAX is doing. "
        "Accepts standard ticker symbols: AAPL (Apple), TSLA (Tesla), "
        "BTC-USD (Bitcoin in USD), EURUSD=X (Euro/Dollar rate), "
        "^GSPC (S&P 500 index), ^GDAXI (DAX)."
    )
    parameters_schema = {
        "type": "object",
        "properties": {
            "symbol": {
                "type": "string",
                "description": (
                    "The ticker symbol for the financial instrument. "
                    "Examples: AAPL, TSLA, BTC-USD, ETH-USD, EURUSD=X, ^GSPC, ^GDAXI."
                ),
            }
        },
        "required": ["symbol"],
    }

    async def __call__(self, deps: ToolDependencies, **kwargs: Any) -> Dict[str, Any]:
        symbol: str = kwargs.get("symbol", "").strip().upper()

        if not symbol:
            return {"status": "error", "message": "No symbol provided."}

        if not YFINANCE_AVAILABLE:
            return {
                "status": "error",
                "message": (
                    "Financial data unavailable. "
                    "Install yfinance on the robot: pip install yfinance"
                ),
            }

        logger.info("FinancialData: fetching %r", symbol)
        try:
            ticker = yf.Ticker(symbol)

            # fast_info is a lightweight call; fall back to full info if needed
            fast = ticker.fast_info
            current_price: float | None = getattr(fast, "last_price", None)

            if current_price is None:
                info = ticker.info
                current_price = (
                    info.get("currentPrice")
                    or info.get("regularMarketPrice")
                    or info.get("price")
                )
            else:
                info = ticker.info  # still fetch for metadata

            if current_price is None:
                return {
                    "status": "error",
                    "message": (
                        f"No price data found for '{symbol}'. "
                        "Check the symbol and try again."
                    ),
                }

            currency: str = info.get("currency") or getattr(fast, "currency", "USD") or "USD"
            name: str = info.get("shortName") or info.get("longName") or symbol
            change: float | None = info.get("regularMarketChange")
            change_pct: float | None = info.get("regularMarketChangePercent")
            prev_close: float | None = info.get("regularMarketPreviousClose") or getattr(
                fast, "previous_close", None
            )

            result: Dict[str, Any] = {
                "status": "success",
                "symbol": symbol,
                "name": name,
                "price": current_price,
                "currency": currency,
            }

            if prev_close is not None:
                result["previous_close"] = prev_close
            if change is not None:
                result["change"] = round(change, 6)
            if change_pct is not None:
                result["change_percent"] = round(change_pct, 4)

            # Human-readable one-liner the LLM can quote directly
            price_str = f"{current_price:,.4f}".rstrip("0").rstrip(".")
            summary = f"{name} ({symbol}): {price_str} {currency}"
            if change is not None and change_pct is not None:
                direction = "▲" if change >= 0 else "▼"
                abs_change = f"{abs(change):,.4f}".rstrip("0").rstrip(".")
                summary += f"  {direction} {abs_change} ({change_pct:+.2f}%)"
            result["summary"] = summary

            return result

        except Exception as exc:
            logger.error("FinancialData failed for %r: %s", symbol, exc)
            return {
                "status": "error",
                "message": f"Failed to fetch data for '{symbol}': {exc}",
            }

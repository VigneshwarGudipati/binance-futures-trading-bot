"""
Order management for Binance Futures.
"""

from __future__ import annotations

import logging

from bot.client import BinanceFuturesClient
from bot.validators import validate_order

logger = logging.getLogger("trading_bot")


class OrderManager:
    """Handles order validation and submission."""

    def __init__(self) -> None:
        self.client = BinanceFuturesClient()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ) -> dict:
        """
        Validate inputs and submit an order.
        """

        symbol, side, order_type, quantity, price = validate_order(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info("Submitting %s order", order_type)

        return self.client.signed_request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params,
        )
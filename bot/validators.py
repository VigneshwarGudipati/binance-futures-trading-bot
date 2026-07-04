"""
Input validation for the Binance Futures Trading Bot.
"""

import logging

logger = logging.getLogger("trading_bot")

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Validate and normalize the trading symbol.
    """
    if not symbol or not symbol.strip():
        raise ValueError("Trading symbol cannot be empty.")

    symbol = symbol.strip().upper()

    if len(symbol) < 6:
        raise ValueError("Invalid trading symbol. Example: BTCUSDT")

    logger.info("Validated symbol: %s", symbol)
    return symbol


def validate_side(side: str) -> str:
    """
    Validate BUY / SELL.
    """
    side = side.strip().upper()

    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    logger.info("Validated side: %s", side)
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate MARKET / LIMIT.
    """
    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    logger.info("Validated order type: %s", order_type)
    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate order quantity.
    """
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    logger.info("Validated quantity: %s", quantity)
    return quantity


def validate_price(price: float | None, order_type: str) -> float | None:
    """
    Validate price for LIMIT orders.
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        if price <= 0:
            raise ValueError("Price must be greater than 0.")

    logger.info("Validated price: %s", price)
    return price


def validate_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
) -> tuple[str, str, str, float, float | None]:
    """
    Validate all order parameters.
    """
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    price = validate_price(price, order_type)

    return symbol, side, order_type, quantity, price
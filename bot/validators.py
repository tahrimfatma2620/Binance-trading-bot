from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
):
    if not symbol or not symbol.isalpha():
        raise ValueError(f"Invalid symbol '{symbol}'. Example: BTCUSDT")

    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")

    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET, LIMIT, or STOP.")

    if quantity <= 0:
        raise ValueError("Quantity must be a positive number.")

    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid --price is required for LIMIT orders.")

from typing import Optional
from bot.client import post_order, post_algo_order
from bot.logging_config import setup_logger

logger = setup_logger(__name__)


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> dict:

    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"
        logger.info(f"Placing LIMIT order | {params}")
        return post_order(params)

    logger.info(f"Placing MARKET order | {params}")
    response = post_order(params)
    logger.info(f"Order placed successfully | orderId={response.get('orderId')}")
    return response
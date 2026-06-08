import logging

from bot.client import BinanceClient

logger = logging.getLogger("trading_bot.orders")


def build_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
    stop_price: float = None,
) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("--price is required for LIMIT orders")
        params["price"] = price
        params["timeInForce"] = "GTC"

    elif order_type == "STOP":
        if price is None or stop_price is None:
            raise ValueError("--price and --stop-price are both required for STOP orders")
        params["price"] = price
        params["stopPrice"] = stop_price
        params["timeInForce"] = "GTC"

    return params


def place_order(client: BinanceClient, params: dict) -> dict:
    logger.info("Placing order: %s", params)
    return client.place_order(params)


def print_summary(params: dict):
    print("\n┌─ Order Summary ───────────────────────┐")
    for k, v in params.items():
        print(f"│  {k:<20} {v}")
    print("└───────────────────────────────────────┘")


def print_response(resp: dict):
    print("\n┌─ Order Response ──────────────────────┐")
    keys = ["orderId", "symbol", "side", "type", "status", "origQty", "executedQty", "avgPrice"]
    for k in keys:
        if k in resp:
            print(f"│  {k:<20} {resp[k]}")
    print("└───────────────────────────────────────┘")

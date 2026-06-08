import os
import sys

import click
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.logging_config import setup_logging
from bot.orders import build_order_params, place_order, print_response, print_summary
from bot.validators import (
    validate_order_type,
    validate_positive_float,
    validate_side,
    validate_symbol,
)

load_dotenv()


@click.command(context_settings={"help_option_names": ["-h", "--help"]})
@click.option("--symbol",     required=True, help="Trading pair e.g. BTCUSDT")
@click.option("--side",       required=True, type=click.Choice(["BUY", "SELL"], case_sensitive=False))
@click.option("--order-type", required=True, type=click.Choice(["MARKET", "LIMIT", "STOP"], case_sensitive=False), help="MARKET | LIMIT | STOP")
@click.option("--quantity",   required=True, type=float, help="Contract quantity")
@click.option("--price",      default=None,  type=float, help="Limit price (LIMIT / STOP required)")
@click.option("--stop-price", default=None,  type=float, help="Trigger price (STOP required)")
def main(symbol, side, order_type, quantity, price, stop_price):
    """Binance Futures Testnet trading bot."""
    logger = setup_logging()

    try:
        symbol     = validate_symbol(symbol)
        side       = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity   = validate_positive_float(quantity, "quantity")
        if price is not None:
            price = validate_positive_float(price, "price")
        if stop_price is not None:
            stop_price = validate_positive_float(stop_price, "stop_price")

        params = build_order_params(symbol, side, order_type, quantity, price, stop_price)
        print_summary(params)

        api_key    = os.getenv("BINANCE_API_KEY", "").strip()
        api_secret = os.getenv("BINANCE_SECRET_KEY", "").strip()
        if not api_key or not api_secret:
            raise ValueError("Set BINANCE_API_KEY and BINANCE_SECRET_KEY in .env")

        client   = BinanceClient(api_key, api_secret)
        response = place_order(client, params)
        print_response(response)
        click.secho("\n✅  Order placed successfully.", fg="green")
        logger.info("Order SUCCESS orderId=%s status=%s", response.get("orderId"), response.get("status"))

    except ValueError as exc:
        click.secho(f"\n❌  Validation error: {exc}", fg="red", err=True)
        logger.error("Validation error: %s", exc)
        sys.exit(1)
    except RuntimeError as exc:
        click.secho(f"\n❌  API error: {exc}", fg="red", err=True)
        logger.error("API error: %s", exc)
        sys.exit(1)
    except Exception as exc:
        click.secho(f"\n❌  Unexpected error: {exc}", fg="red", err=True)
        logger.exception("Unexpected error")
        sys.exit(1)


if __name__ == "__main__":
    main()

from binance.exceptions import BinanceAPIException

from client import client, logger


def place_market_order(symbol: str, side: str, quantity: str):
    """
    Places a market order and logs the result.
    """
    try:
        # 1. Validation
        side = side.upper()
        if side not in ["BUY", "SELL"]:
            logger.error(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
            return

        qty_float = float(quantity)
        if qty_float <= 0:
            logger.error(f"Invalid quantity: {quantity}. Must be positive.")
            return

        logger.info(f"Attempting MARKET {side} order for {quantity} {symbol}...")

        # 2. API Call
        order = client.futures_create_order(
            symbol=symbol, side=side, type="MARKET", quantity=quantity
        )

        logger.info(f"SUCCESS: Market order placed. OrderID: {order.get('orderId')}")
        logger.debug(f"Full order response: {order}")

    except BinanceAPIException as e:
        logger.error(f"API Error placing MARKET order: {e}")

    except ValueError:
        logger.error(f"Invalid quantity: {quantity}. Must be a number.")

    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

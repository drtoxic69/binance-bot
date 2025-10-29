from binance.exceptions import BinanceAPIException

from client import client, logger


def place_stop_limit_order(
    symbol: str, side: str, quantity: str, stop_price: str, price: str
):
    """
    Places a stop-limit order and logs the result.
    """
    try:
        # 1. Validation
        side = side.upper()
        if side not in ["BUY", "SELL"]:
            logger.error(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
            return

        qty_float = float(quantity)
        price_float = float(price)
        stop_price_float = float(stop_price)

        if qty_float <= 0 or price_float <= 0 or stop_price_float <= 0:
            logger.error(
                f"Invalid quantity/price: {quantity}/{price}/{stop_price}. Must be positive."
            )
            return

        logger.info(
            f"Attempting STOP-LIMIT {side} order: {quantity} {symbol}. Stop: {stop_price}, Limit: {price}..."
        )

        # 2. API Call
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC",
        )

        logger.info(
            f"SUCCESS: Stop-Limit order placed. OrderID: {order.get('orderId')}"
        )
        logger.debug(f"Full order response: {order}")

    except BinanceAPIException as e:
        logger.error(f"API Error placing STOP-LIMIT order: {e}")

    except ValueError:
        logger.error("Invalid quantity/price. Must be numbers.")

    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

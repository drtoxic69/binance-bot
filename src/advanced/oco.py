from binance.exceptions import BinanceAPIException

from client import client, logger


def place_oco_order(symbol: str, side: str, quantity: str, price: str, stop_price: str):
    """
    Places an OCO (One-Cancels-the-Other) order.
    This places a Limit order (Take Profit) and a Stop order simultaneously.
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
            f"Attempting OCO {side} order: {quantity} {symbol}. TP: {price}, SL: {stop_price}..."
        )

        # 2. API Call
        order_list = client.futures_create_order_oco(  # pyright: ignore
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            stopLimitPrice=stop_price,
            stopLimitTimeInForce="GTC",
        )

        logger.info("SUCCESS: OCO order placed.")
        logger.debug(f"Full order response: {order_list}")

    except BinanceAPIException as e:
        logger.error(f"API Error placing OCO order: {e}")

    except ValueError:
        logger.error("Invalid quantity/price. Must be numbers.")

    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

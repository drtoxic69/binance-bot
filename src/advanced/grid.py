import numpy as np
from binance.exceptions import BinanceAPIException

from client import client, logger


def place_buy_grid(
    symbol: str,
    lower_bound: str,
    upper_bound: str,
    num_grids: str,
    quantity_per_grid: str,
):
    """
    Places a simple 'buy' grid by setting multiple LIMIT BUY orders
    within the specified price range.
    """
    try:
        # 1. Validation
        lower = float(lower_bound)
        upper = float(upper_bound)
        grids = int(num_grids)
        quantity = float(quantity_per_grid)

        if not (upper > lower > 0 and grids > 1 and quantity > 0):
            logger.error("Invalid grid parameters. Check values.")
            return

        # 2. Create price levels
        price_levels = np.linspace(lower, upper, grids)

        logger.info(f"Attempting to place {grids} BUY-LIMIT orders for {symbol}...")
        logger.info(f"Range: {lower} to {upper}. Qty per order: {quantity}")

        placed_orders = 0
        for price in price_levels:
            price_str = f"{price:.8f}"

            try:
                order = client.futures_create_order(
                    symbol=symbol,
                    side="BUY",
                    type="LIMIT",
                    quantity=f"{quantity:.8f}",
                    price=price_str,
                    timeInForce="GTC",
                )
                logger.info(
                    f"  > Grid order {placed_orders + 1}/{grids} placed at {price_str}. OrderID: {order.get('orderId')}"
                )
                placed_orders += 1

            except BinanceAPIException as e:
                logger.error(f"  > Failed to place grid order at {price_str}: {e}")

        logger.info(
            f"SUCCESS: Grid placement complete. {placed_orders}/{grids} orders placed."
        )

    except ValueError:
        logger.error("Invalid grid parameters. Must be numbers.")

    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

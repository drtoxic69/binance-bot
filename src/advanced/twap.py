import threading
import time

from client import logger
from market_orders import place_market_order


def _twap_executor(
    symbol: str,
    side: str,
    total_quantity: float,
    duration_minutes: int,
    num_chunks: int = 10,
):
    """
    The background worker function that executes the TWAP strategy.
    This should not be called directly.
    """
    try:
        if duration_minutes <= 0 or total_quantity <= 0 or num_chunks <= 0:
            logger.error("TWAP parameters must be positive.")
            return

        chunk_quantity = total_quantity / num_chunks
        interval_seconds = (duration_minutes * 60) / num_chunks

        logger.info(
            f"[TWAP] START: Executing {side} {total_quantity} {symbol} over {duration_minutes} mins."
        )
        logger.info(
            f"[TWAP] Strategy: {num_chunks} market orders of {chunk_quantity} every {interval_seconds:.2f}s."
        )

        for i in range(num_chunks):
            logger.info(f"[TWAP] Placing chunk {i + 1}/{num_chunks}...")
            place_market_order(symbol, side, str(chunk_quantity))

            if i < num_chunks - 1:
                time.sleep(interval_seconds)

        logger.info("[TWAP] COMPLETE: Finished executing TWAP order.")

    except Exception as e:
        logger.error(f"[TWAP] Error during execution: {e}")


def start_twap_order(
    symbol: str, side: str, total_quantity: str, duration_minutes: str
):
    """
    Starts a TWAP order in a separate background thread.
    """
    try:
        # 1. Validation
        total_qty_float = float(total_quantity)
        duration_int = int(duration_minutes)

        if total_qty_float <= 0 or duration_int <= 0:
            logger.error("TWAP quantity and duration must be positive.")
            return

        # 2. Start Thread
        twap_thread = threading.Thread(
            target=_twap_executor,
            args=(symbol, side, total_qty_float, duration_int),
            daemon=True,
        )

        twap_thread.start()
        logger.info(
            f"TWAP order process started in background (Thread: {twap_thread.name})."
        )

    except ValueError:
        logger.error("Invalid TWAP quantity/duration. Must be numbers.")

    except Exception as e:
        logger.error(f"Failed to start TWAP thread: {e}")

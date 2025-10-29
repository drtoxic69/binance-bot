import logging
import random
import time

logger = logging.getLogger(__name__)


class DummyClient:
    """
    A fake client that mimics the python-binance client.
    It logs all actions and returns realistic-looking mock data.
    """

    def __init__(self):
        logger.info("--- DUMMY CLIENT INITIALIZED (NO API KEYS) ---")
        logger.info("--- All commands will be logged but not executed. ---")

    def _generate_order_id(self):
        """Generates a random, realistic-looking order ID."""
        return int(time.time() * 1000) + random.randint(1000, 9999)

    def get_account(self, **kwargs):
        """Mock function for testing connection."""
        logger.info("[MOCK] get_account() called. Connection 'successful'.")
        return {
            "accountType": "DUMMY_FUTURES",
            "balances": [{"asset": "USDT", "balance": "10000.00"}],
        }

    def futures_create_order(self, **kwargs):
        """Mock function for placing any standard order."""
        order_id = self._generate_order_id()
        logger.info(f"[MOCK] futures_create_order() called with params: {kwargs}")

        fake_order = {
            "orderId": order_id,
            "symbol": kwargs.get("symbol"),
            "status": "NEW",
            "clientOrderId": f"dummy-order-{order_id}",
            "price": kwargs.get("price", "0"),
            "avgPrice": "0.00000",
            "origQty": kwargs.get("quantity"),
            "executedQty": "0",
            "cumQuote": "0",
            "timeInForce": kwargs.get("timeInForce", "GTC"),
            "type": kwargs.get("type"),
            "side": kwargs.get("side"),
            "stopPrice": kwargs.get("stopPrice", "0"),
            "workingType": "CONTRACT_PRICE",
            "priceProtect": False,
            "origType": kwargs.get("type"),
            "updateTime": int(time.time() * 1000),
        }

        logger.info(f"[MOCK] Successfully 'placed' order {order_id}.")
        return fake_order

    def futures_create_order_oco(self, **kwargs):
        """Mock function for placing OCO orders."""
        logger.info(f"[MOCK] futures_create_order_oco() called with params: {kwargs}")

        fake_order_list = [
            self.futures_create_order(
                symbol=kwargs.get("symbol"),
                side=kwargs.get("side"),
                quantity=kwargs.get("quantity"),
                price=kwargs.get("price"),
                type="LIMIT_MAKER",
            ),
            self.futures_create_order(
                symbol=kwargs.get("symbol"),
                side=kwargs.get("side"),
                quantity=kwargs.get("quantity"),
                stopPrice=kwargs.get("stopPrice"),
                type="STOP_MARKET",
            ),
        ]

        logger.info("[MOCK] Successfully 'placed' OCO order.")
        return fake_order_list

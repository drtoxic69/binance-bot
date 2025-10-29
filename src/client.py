import logging
import os
import sys

from binance.client import Client
from dotenv import load_dotenv

from dummy_client import DummyClient


def setup_logging():
    """
    Configures the root logger for structured logging
    to both console and the 'bot.log' file.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)-12s - %(levelname)-8s - %(message)s",
        handlers=[
            logging.FileHandler("bot.log"),
            logging.StreamHandler(sys.stdout),
        ],
    )

    logging.getLogger("binance").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)
    logger.info("Logging system initialized.")
    return logger


def get_client():
    """
    Initializes and returns a Binance client.
    - Tries to load API keys from .env.
    - If successful, returns a real Testnet client.
    - If unsuccessful, returns a DummyClient.
    """
    logger = logging.getLogger(__name__)
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.warning("API_KEY or API_SECRET not found. Using DUMMY client.")
        return DummyClient()

    try:
        client = Client(api_key, api_secret, testnet=True)
        client.get_account()
        logger.info("Real Binance Testnet Client initialized successfully.")
        return client

    except Exception as e:
        logger.error(f"Failed to initialize real client: {e}")
        logger.warning("Falling back to DUMMY client.")
        return DummyClient()


logger = setup_logging()
client = get_client()

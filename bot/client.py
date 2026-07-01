import os

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()


class BinanceClient:
    """
    Wrapper class for creating a Binance Futures Testnet client.
    """

    def __init__(self):

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_SECRET_KEY")

        if not api_key or not api_secret:
            raise ValueError(
                "API credentials not found. Please configure the .env file."
            )

        self._client = Client(api_key, api_secret)
        self._client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    @property
    def connection(self):
        return self._client
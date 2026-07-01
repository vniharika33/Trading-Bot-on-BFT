from binance.enums import (
    FUTURE_ORDER_TYPE_MARKET,
    FUTURE_ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC,
)
from binance.exceptions import BinanceAPIException

from bot.client import BinanceClient
from bot.logging_config import logger


class OrderManager:
    """
    Handles Binance Futures Testnet order placement.
    """

    def __init__(self):
        self.client = BinanceClient().connection

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float = None,
    ):
        """
        Places a MARKET or LIMIT order.
        """

        try:
            logger.info("=" * 60)
            logger.info("ORDER REQUEST")
            logger.info("=" * 60)
            logger.info(f"Symbol      : {symbol}")
            logger.info(f"Side        : {side}")
            logger.info(f"Order Type  : {order_type}")
            logger.info(f"Quantity    : {quantity}")

            params = {
                "symbol": symbol,
                "side": side,
                "quantity": quantity,
            }

            if order_type == "MARKET":

                params["type"] = FUTURE_ORDER_TYPE_MARKET

            elif order_type == "LIMIT":

                params["type"] = FUTURE_ORDER_TYPE_LIMIT
                params["price"] = price
                params["timeInForce"] = TIME_IN_FORCE_GTC

                logger.info(f"Limit Price : {price}")

            order = self.client.futures_create_order(**params)

            logger.info("-" * 60)
            logger.info("ORDER RESPONSE")
            logger.info("-" * 60)
            logger.info(f"Order ID      : {order['orderId']}")
            logger.info(f"Status        : {order['status']}")
            logger.info(f"Executed Qty  : {order['executedQty']}")
            logger.info(f"Price         : {order['price']}")
            logger.info("=" * 60)

            return order

        except BinanceAPIException as e:

            logger.error("=" * 60)
            logger.error("BINANCE API ERROR")
            logger.error("=" * 60)
            logger.error(f"Code    : {e.code}")
            logger.error(f"Message : {e.message}")
            logger.error("=" * 60)
            raise

        except Exception:

            logger.exception("Unexpected Error")
            raise
import typer
from typing import Optional
from binance.exceptions import BinanceAPIException

from bot.orders import OrderManager
from bot.validators import validate_order

app = typer.Typer(
    help="Binance Futures Testnet Trading Bot"
)

manager = OrderManager()


@app.callback(invoke_without_command=True)
def trade(
    symbol: str = typer.Option(..., "--symbol", help="Trading symbol (e.g. BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="BUY or SELL"),
    order_type: str = typer.Option(..., "--type", help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., "--quantity", help="Order quantity"),
    price: Optional[float] = typer.Option(
        None,
        "--price",
        help="Limit price (Required for LIMIT orders)"
    ),
):
    """
    Place MARKET or LIMIT orders on Binance Futures Testnet.
    """

    try:

        # Validate user input
        validate_order(symbol, side, order_type, quantity, price)

        # Display order summary
        print("\n===========================================")
        print("   Binance Futures Testnet Trading Bot")
        print("===========================================")
        print(f"Symbol        : {symbol.upper()}")
        print(f"Side          : {side.upper()}")
        print(f"Order Type    : {order_type.upper()}")
        print(f"Quantity      : {quantity} BTC")

        if order_type.upper() == "LIMIT":
            print(f"Limit Price   : {price} USDT")

        print("===========================================")

        # Confirmation
        if not typer.confirm("\nDo you want to place this order?"):
            print("\nOrder Cancelled.")
            raise typer.Exit()

        print("\nSubmitting order...\n")

        # Place Order
        response = manager.place_order(
            symbol.upper(),
            side.upper(),
            order_type.upper(),
            quantity,
            price,
        )

        # Response
        print("===========================================")
        print("             ORDER RESPONSE")
        print("===========================================")
        print(f"Order ID      : {response['orderId']}")
        status = response["status"]

        print(f"Status        : {status}")

        if status == "NEW":
            print("Note          : Order accepted by Binance and awaiting execution.")
        print(f"Symbol        : {response['symbol']}")
        print(f"Side          : {response['side']}")
        print(f"Order Type    : {response['type']}")
        print(f"Quantity      : {response['origQty']}")
        print(f"Executed Qty  : {response['executedQty']}")
        print(f"Price         : {response['price']}")
        print("===========================================")

        print("\n✅ Order placed successfully!")

    except ValueError as e:
        print("\n❌ Validation Error")
        print(e)

    except BinanceAPIException as e:
        print("\n❌ Binance API Error")
        print(f"Error Code : {e.code}")
        print(f"Message    : {e.message}")

    except Exception as e:
        print("\n❌ Unexpected Error")
        print(e)


if __name__ == "__main__":
    app()
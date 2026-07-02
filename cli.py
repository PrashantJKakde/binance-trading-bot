import argparse
from binance.exceptions import BinanceAPIException

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


parser = argparse.ArgumentParser(
    description="Binance Futures Testnet Trading Bot"
)

parser.add_argument(
    "--symbol",
    required=True,
    help="Trading symbol (e.g. BTCUSDT)"
)

parser.add_argument(
    "--side",
    required=True,
    help="BUY or SELL"
)

parser.add_argument(
    "--type",
    required=True,
    help="MARKET or LIMIT"
)

parser.add_argument(
    "--quantity",
    type=float,
    required=True,
    help="Order quantity"
)

parser.add_argument(
    "--price",
    type=float,
    help="Price for LIMIT orders"
)

args = parser.parse_args()

try:
    # Validation
    validate_symbol(args.symbol)
    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)

    if args.type.upper() == "LIMIT":
        if args.price is None:
            raise ValueError(
                "Price is required for LIMIT orders."
            )

        validate_price(args.price)

    # Request Summary
    print("\nORDER REQUEST")
    print("----------------------------")
    print(f"Symbol      : {args.symbol}")
    print(f"Side        : {args.side}")
    print(f"Order Type  : {args.type}")
    print(f"Quantity    : {args.quantity}")

    if args.price:
        print(f"Price       : {args.price}")

    # Place Order
    if args.type.upper() == "MARKET":
        response = place_market_order(
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity
        )

    else:
        response = place_limit_order(
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity,
            price=args.price
        )

    # Response Summary
    print("\nORDER RESPONSE")
    print("----------------------------")
    print(f"Order ID     : {response.get('orderId')}")
    print(f"Status       : {response.get('status')}")
    print(f"Executed Qty : {response.get('executedQty')}")

    avg_price = response.get("avgPrice")

    if avg_price:
        print(f"Average Price: {avg_price}")

    print("\nSUCCESS: Order placed successfully.")

except ValueError as e:
    print(f"\nValidation Error: {e}")

except BinanceAPIException as e:
    print(f"\nBinance API Error: {e.message}")

except ConnectionError:
    print("\nNetwork Error: Unable to connect to Binance.")

except Exception as e:
    print(f"\nUnexpected Error: {e}")
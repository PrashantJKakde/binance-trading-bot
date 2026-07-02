import argparse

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

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_symbol(args.symbol)
    validate_side(args.side)
    validate_order_type(args.type)
    validate_quantity(args.quantity)

    if args.type.upper() == "LIMIT":
        if args.price is None:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        validate_price(args.price)

    print("\nORDER REQUEST")
    print("--------------------")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")

    if args.price:
        print(f"Price    : {args.price}")

    if args.type.upper() == "MARKET":
        response = place_market_order(
            args.symbol,
            args.side,
            args.quantity
        )

    else:
        response = place_limit_order(
            args.symbol,
            args.side,
            args.quantity,
            args.price
        )

    print("\nORDER RESPONSE")
    print("--------------------")
    print(f"Order ID      : {response['orderId']}")
print(f"Status        : {response['status']}")
print(f"Executed Qty  : {response['executedQty']}")

avg_price = response.get("avgPrice")

if avg_price:
    print(f"Average Price : {avg_price}")
from binance.exceptions import BinanceAPIException

try:
    ...
except ValueError as e:
    print(f"\nValidation Error: {e}")

except BinanceAPIException as e:
    print(f"\nBinance API Error: {e.message}")

except ConnectionError:
    print("\nNetwork Error: Unable to connect to Binance")

except Exception as e:
    print(f"\nUnexpected Error: {e}")
import argparse
import logging
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logging

setup_logging()

logging.info("Program started")
parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:

    validate_input(args.side, args.type, args.quantity, args.price)

    print("Order Request Summary")
    print(vars(args))

    result = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("Order Response")
    print(result)

    print("Order placed successfully")

except Exception as e:
    print("Order failed:", str(e))
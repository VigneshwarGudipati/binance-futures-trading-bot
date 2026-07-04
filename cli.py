import argparse
import logging

from bot.logging_config import setup_logger
from bot.orders import OrderManager
from bot.client import BinanceAPIError


def main():
    logger = setup_logger()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order Side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order Type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order Quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Limit Price (Required for LIMIT)"
    )

    args = parser.parse_args()

    print("=" * 55)
    print(" BINANCE FUTURES TESTNET TRADING BOT ")
    print("=" * 55)

    print("\nOrder Request")
    print("----------------------------")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")

    if args.type == "LIMIT":
        print(f"Price    : {args.price}")

    logger.info("Order Request: %s", vars(args))

    manager = OrderManager()

    try:

        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\nOrder Response")
        print("----------------------------")
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Average Price : {response.get('avgPrice')}")

        logger.info("Order Response: %s", response)

        print("\n✅ Order Placed Successfully")

    except BinanceAPIError as e:

        logger.error("Binance API Error: %s", e)

        print("\n❌ Binance API Error")
        print(e)

    except Exception as e:

        logger.exception("Unexpected Error")

        print("\n❌ Unexpected Error")
        print(e)


if __name__ == "__main__":
    main()
    
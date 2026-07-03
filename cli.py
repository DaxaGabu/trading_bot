import argparse
from bot.validators import validate_order
from bot.orders import place_market_order, place_limit_order


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading Symbol (Example: BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.type == "LIMIT":
            print(f"Price    : {args.price}")

        print("===================================")

        if args.type == "MARKET":
            order = place_market_order(
                args.symbol,
                args.side,
                args.quantity
            )
        else:
            order = place_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print("\n✅ Order Placed Successfully")
        print(f"Order ID      : {order.get('orderId')}")
        print(f"Status        : {order.get('status')}")
        print(f"Executed Qty  : {order.get('executedQty')}")
        print(f"Average Price : {order.get('avgPrice', 'N/A')}")

    except Exception as e:
        print(f"\n❌ Error : {e}")


if __name__ == "__main__":
    main()
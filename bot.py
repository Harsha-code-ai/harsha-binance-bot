from binance import Client
import logging
import sys
import os


class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)

        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        logging.basicConfig(
            filename="bot.log",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        logging.info("Connected to Binance Futures Testnet")

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logging.info(f"Market order response: {order}")

            print("\nOrder Summary")
            print("-------------")
            print("Symbol:", symbol)
            print("Side:", side)
            print("Type: MARKET")
            print("Quantity:", quantity)

            print("\nOrder Result")
            print("------------")
            print("Order ID:", order.get("orderId"))
            print("Status:", order.get("status"))
            print("Executed Qty:", order.get("executedQty"))
            print("Average Price:", order.get("avgPrice", "N/A"))
            print("\nMarket order placed successfully")

        except Exception as e:
            logging.error(f"Market order error: {e}")
            print("Failed to place market order:", e)

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logging.info(f"Limit order response: {order}")

            print("\nOrder Summary")
            print("-------------")
            print("Symbol:", symbol)
            print("Side:", side)
            print("Type: LIMIT")
            print("Quantity:", quantity)
            print("Price:", price)

            print("\nOrder Result")
            print("------------")
            print("Order ID:", order.get("orderId"))
            print("Status:", order.get("status"))
            print("Executed Qty:", order.get("executedQty"))
            print("Average Price:", order.get("avgPrice", "N/A"))
            print("\nLimit order placed successfully")

        except Exception as e:
            logging.error(f"Limit order error: {e}")
            print("Failed to place limit order:", e)


if __name__ == "__main__":

    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")

    if not API_KEY or not API_SECRET:
        print("Error: API keys not set in environment variables")
        sys.exit(1)

    if len(sys.argv) < 5:
        print("\nUsage:")
        print("Market : python bot.py BTCUSDT BUY MARKET 0.001")
        print("Limit  : python bot.py BTCUSDT SELL LIMIT 0.001 45000")
        sys.exit(1)

    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    order_type = sys.argv[3].upper()

    try:
        quantity = float(sys.argv[4])
        if quantity <= 0:
            raise ValueError
    except:
        print("Quantity must be a positive number")
        sys.exit(1)

    if side not in ["BUY", "SELL"]:
        print("Invalid side. Use BUY or SELL")
        sys.exit(1)

    if order_type not in ["MARKET", "LIMIT"]:
        print("Invalid order type. Use MARKET or LIMIT")
        sys.exit(1)

    bot = BasicBot(API_KEY, API_SECRET)

    if order_type == "MARKET":
        bot.place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        if len(sys.argv) < 6:
            print("Price is required for LIMIT orders")
            sys.exit(1)

        try:
            price = float(sys.argv[5])
            if price <= 0:
                raise ValueError
        except:
            print("Price must be a positive number")
            sys.exit(1)

        bot.place_limit_order(symbol, side, quantity, price)

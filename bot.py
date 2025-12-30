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

        logging.info("BasicBot initialized and connected to Binance Futures Testnet")

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logging.info(f"Market order placed: {order}")
            print("Market order placed successfully")
            print(order)
        except Exception as e:
            logging.error(f"Market order error: {e}")
            print("Error placing market order:", e)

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
            logging.info(f"Limit order placed: {order}")
            print("Limit order placed successfully")
            print(order)
        except Exception as e:
            logging.error(f"Limit order error: {e}")
            print("Error placing limit order:", e)


if __name__ == "__main__":
    
    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")

    if not API_KEY or not API_SECRET:
        print("Error: API keys not set in environment variables")
        sys.exit(1)

    bot = BasicBot(API_KEY, API_SECRET)

    if len(sys.argv) < 5:
        print("Usage:")
        print("Market : python bot.py BTCUSDT BUY MARKET 0.001")
        print("Limit  : python bot.py BTCUSDT SELL LIMIT 0.001 45000")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    order_type = sys.argv[3]
    quantity = float(sys.argv[4])

    if order_type == "MARKET":
        bot.place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        price = float(sys.argv[5])
        bot.place_limit_order(symbol, side, quantity, price)

    else:
        print("Unsupported order type")

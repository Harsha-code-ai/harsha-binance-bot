from binance import Client
import logging
import sys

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


if __name__ == "__main__":
    
    API_KEY = "PSbRTjg8RC9iIb1HzC6XLMwvUtWP8hRzjrZO5Z0fCwHnUZuqgW279A6rE22TykSP"
    API_SECRET = "c6IxAWOQ8X03BDH88OjRtB5OSGz4aX5nDsWCw7p1jppwBl60lCc1npEorCjpIr3Z"

    bot = BasicBot(API_KEY, API_SECRET)

    
    if len(sys.argv) != 5:
        print("Usage: python bot.py <SYMBOL> <BUY/SELL> MARKET <QUANTITY>")
        sys.exit(1)

    symbol = sys.argv[1]
    side = sys.argv[2]
    order_type = sys.argv[3]
    quantity = float(sys.argv[4])

    if order_type == "MARKET":
        bot.place_market_order(symbol, side, quantity)
    else:
        print("Only MARKET order is supported in this step")

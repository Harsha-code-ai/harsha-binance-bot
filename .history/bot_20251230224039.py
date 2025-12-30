from binance import Client
import logging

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


if __name__ == "__main__":
    API_KEY = "PSbRTjg8RC9iIb1HzC6XLMwvUtWP8hRzjrZO5Z0fCwHnUZuqgW279A6rE22TykSP"
    API_SECRET = "c6IxAWOQ8X03BDH88OjRtB5OSGz4aX5nDsWCw7p1jppwBl60lCc1npEorCjpIr3Z"

    bot = BasicBot(API_KEY, API_SECRET)
    print("Connected to Binance Futures Testnet successfully")

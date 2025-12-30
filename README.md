# Binance Futures Trading Bot (Testnet)

## Overview
This is a CLI-based trading bot built in Python for Binance USDT-M Futures Testnet.
It supports market and limit orders with buy and sell sides, logging, and error handling.

## Requirements
- Python 3.8+
- python-binance library
- Binance Futures Testnet API credentials

## Installation
```bash

pip install python-binance

MarketOrder:
python bot.py BTCUSDT BUY MARKET 0.001
python bot.py BTCUSDT SELL MARKET 0.001

LimitOrder:
python bot.py BTCUSDT BUY LIMIT 0.001 30000
python bot.py BTCUSDT SELL LIMIT 0.001 50000


Logging

All API requests, responses, and errors are logged in bot.log.


Note

This bot uses Binance Futures Testnet only. No real funds are used.







import argparse
import os
import logging
from dotenv import load_dotenv
from pathlib import Path

from bot import client
from bot.client import BinanceFuturesClient
from bot.orders import place_future_order
import bot.logging_config
from bot.validators import validate_order_type,validate_price,validate_quantity,validate_symbol,validate_side

logger = logging.getLogger(__name__)
load_dotenv(Path(__file__).parent / ".env")

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
parser.add_argument("--symbol",type=str,required=True,help="Symbol to trade")
parser.add_argument("--quantity",type=float,required=True,help="Quantity to trade")
parser.add_argument("--side",type=str,required=True,choices=["BUY","SELL"],help="Side to trade")
parser.add_argument("--order_type",type=str,required=True,choices=["LIMIT","MARKET"],help="Order type")
parser.add_argument("--price",type=float,required=False,help="Price to trade")

args = parser.parse_args()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("SECRET_KEY")

if not api_key or not api_secret:
    raise ValueError("API_KEY or SECRET_KEY not found in .env file")

try:
    side = validate_side(args.side)
    order_type = validate_order_type(args.order_type)
    symbol = validate_symbol(args.symbol)
    quantity = validate_quantity(args.quantity)
    price = validate_price(args.price,args.order_type)

    client = BinanceFuturesClient(api_key,api_secret)
        
    print("\n=== Order Requested ===")
    print(f"Symbol: {symbol}")
    print(f"Quantity: {quantity}")
    print(f"Side: {side}")
    print(f"Order Type: {order_type}")

    if order_type == "LIMIT":
        print(f"Price: {price}")
    
    result = place_future_order(client=client,
                                    symbol=symbol,
                                    quantity=quantity,
                                    side=side,
                                    order_type=order_type,
                                    price=price)
        
    print("\n=== Order Response ===")
    print(f"Order ID : {result['orderID']}") #type:ignore
    print(f"Status : {result['status']}") #type:ignore
    print(f"Executed Quantity : {result['executedQty']}") #type:ignore
    print(f"Average Price : {result['avgPrice']}") #type:ignore

    print("\n=== Order Placed ===")

except Exception as e:
    logger.error(f"Exception: {e}")
    print("\n=== Order Failed ===")


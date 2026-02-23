import logging
logger = logging.getLogger(__name__)

def place_future_order(client,symbol : str, quantity : float,side : str,order_type : str,price : float|None = None):
    try : 
        params = {
            "symbol" : symbol,
            "side" : side,
            "type" : order_type,
            "quantity" : quantity
        }
        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
        
        response = client.place_order(**params)
        result = {
            "orderID" : response.get("orderId"),
            "status" : response.get("status"),
            "symbol" : response.get("symbol"),
            "avgPrice" : response.get("avgPrice"),
            "executedQty" : response.get("executedQty"),
            "raw" : response
        }
        return result
    except Exception as e:
        logger.error(f"Error placing order : {e}")
        return None
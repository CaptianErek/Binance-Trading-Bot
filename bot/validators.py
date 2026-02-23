def validate_side(side : str):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side

def validate_symbol(symbol : str):
    symbol = symbol.upper()
    if len(symbol) < 6:
        raise ValueError("Symbol is invalid")
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")
    return symbol

def validate_order_type(order_type : str):
    order_type = order_type.upper()
    if order_type not in ["LIMIT", "MARKET"]:
        raise ValueError("Order type must be LIMIT or MARKET")
    return order_type

def validate_quantity(quantity : float):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    return quantity

def validate_price(price : float,order_type : str):
    order_type = order_type.upper()
    if order_type == "LIMIT":
        if price <= 0:
            raise ValueError("Price must be positive")
    return price


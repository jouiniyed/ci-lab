import calendar
from datetime import datetime

def receipt_header(cart):
    a = calendar.timegm(datetime.utcnow().utctimetuple())
    now = datetime.now(a).strftime("%Y-%m-%d %H:%M")
    return f"Receipt - {now} - total: {cart.total():.2f} EUR"
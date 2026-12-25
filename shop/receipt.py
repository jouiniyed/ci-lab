from datetime import datetime, timezone


def receipt_header(cart):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    return f"Receipt - {now} - total: {cart.total():.2f} EUR"

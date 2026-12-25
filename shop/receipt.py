from datetime import UTC, datetime


def receipt_header(cart):
    now = datetime.now(UTC).strftime("%Y-%m-%d %H:%M")
    return f"Receipt - {now} - total: {cart.total():.2f} EUR"

from shop.cart import Cart
from shop.receipt import receipt_header


def test_receipt_header_of_empty_cart():
    header = receipt_header(Cart())
    assert header.startswith("Receipt - ")
    assert header.endswith("total: 0.00 EUR")
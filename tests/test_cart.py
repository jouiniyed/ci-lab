import pytest

from shop.cart import Cart


def test_empty_cart_total_is_zero():
    assert Cart().total() == 0


def test_total_with_several_items():
    cart = Cart()
    cart.add("book", 12.50, 2)
    cart.add("pen", 1.20)
    assert cart.total() == 26.20


def test_adding_same_item_accumulates_quantity():
    cart = Cart()
    cart.add("pen", 1.20)
    cart.add("pen", 1.20, 3)
    assert cart.items["pen"] == (1.20, 4)


def test_negative_price_is_rejected():
    with pytest.raises(ValueError):
        Cart().add("book", -5)


def test_total_with_discount_applies_percentage():
    cart = Cart()
    cart.add("book", 12.50, 2)
    cart.add("pen", 1.20)
    assert cart.total_with_discount(10) == 23.58


def test_total_with_discount_bounds():
    cart = Cart()
    cart.add("book", 20)
    assert cart.total_with_discount(0) == 20
    assert cart.total_with_discount(100) == 0


@pytest.mark.parametrize("percent", [-1, 100.5, 150])
def test_total_with_discount_rejects_invalid_percent(percent):
    cart = Cart()
    cart.add("book", 20)
    with pytest.raises(ValueError):
        cart.total_with_discount(percent)


def test_remove_intentionally_fails():
    # Deliberately wrong expectation to check that a failing CI blocks the merge.
    cart = Cart()
    cart.add("book", 12.50)
    cart.add("pen", 1.20)
    cart.remove("pen")
    assert cart.total() == 13.70

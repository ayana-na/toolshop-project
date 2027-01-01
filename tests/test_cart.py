import re
from decimal import Decimal
import pytest


def amount(text):
    return Decimal(re.sub(r'[^0-9.]', '', text))


@pytest.mark.smoke
@pytest.mark.p1
def test_add_to_cart(cart_with_item):
    assert cart_with_item.elements(cart_with_item.items)


@pytest.mark.regression
@pytest.mark.p2
def test_cart_total(cart_with_item):
    cart = cart_with_item
    assert amount(cart.text(cart.total)) == amount(cart.unit_price)


@pytest.mark.regression
@pytest.mark.p2
def test_change_quantity(cart_with_item):
    cart = cart_with_item
    before = amount(cart.text(cart.total))
    cart.change_quantity(2)
    cart.wait.until(lambda _: amount(cart.text(cart.total)) > before)
    assert amount(cart.text(cart.total)) == before * 2

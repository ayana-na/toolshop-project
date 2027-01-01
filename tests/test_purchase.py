import pytest


@pytest.mark.regression
@pytest.mark.p1
def test_purchase(logged_in, cart_with_item, checkout, data):
    cart_with_item.next()
    checkout.fill_details(data['checkout'])
    checkout.pay()
    assert checkout.text(checkout.confirmation)

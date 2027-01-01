import os
import pytest
import requests


@pytest.fixture
def api():
    with requests.Session() as session:
        session.headers.update({"Accept": "application/json"})
        session.base_url = os.getenv("TOOLSHOP_API_URL", "https://api.practicesoftwaretesting.com").rstrip("/")
        yield session


def get(api, path, **params):
    return api.get(f"{api.base_url}{path}", params=params, timeout=20)


@pytest.mark.api
@pytest.mark.p1
def test_api_products(api):
    response = get(api, "/products")
    assert response.status_code == 200
    body = response.json()
    assert body["data"]
    assert body["total"] >= len(body["data"])
    assert all({"id", "name", "price"} <= item.keys() for item in body["data"])


@pytest.mark.api
@pytest.mark.p2
@pytest.mark.parametrize("direction", ["asc", "desc"])
def test_api_sort_prices(api, direction):
    response = get(api, "/products", sort=f"price,{direction}")
    assert response.status_code == 200
    prices = [float(item["price"]) for item in response.json()["data"]]
    assert prices
    assert prices == sorted(prices, reverse=direction == "desc")


@pytest.mark.api
@pytest.mark.p2
def test_api_brands(api):
    response = get(api, "/brands")
    assert response.status_code == 200
    brands = response.json()
    assert isinstance(brands, list) and brands
    assert all({"id", "name"} <= brand.keys() for brand in brands)


@pytest.mark.api
@pytest.mark.p2
def test_api_categories(api):
    response = get(api, "/categories")
    assert response.status_code == 200
    categories = response.json()
    assert isinstance(categories, list) and categories
    assert all({"id", "name"} <= category.keys() for category in categories)


@pytest.mark.api
@pytest.mark.p2
def test_api_cart_quantity_validation(api):
    response = api.post(f"{api.base_url}/carts", json={}, timeout=20)
    assert response.status_code == 201
    cart_id = response.json()["id"]
    try:
        response = api.post(f"{api.base_url}/carts/{cart_id}", json={"product_id": "missing", "quantity": 0}, timeout=20)
        assert response.status_code == 422
        assert "quantity" in response.json()["errors"]
    finally:
        api.delete(f"{api.base_url}/carts/{cart_id}", timeout=20)

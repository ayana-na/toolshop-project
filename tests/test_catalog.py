import json
from pathlib import Path
import pytest

CASES = json.loads((Path(__file__).resolve().parents[1] / 'data/cases.json').read_text())


@pytest.mark.smoke
@pytest.mark.p1
def test_product_list(catalog):
    catalog.visit()
    assert catalog.products()


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize('order', ['name,asc', 'name,desc', 'price,asc', 'price,desc'])
def test_sort_products(catalog, order):
    catalog.visit()
    catalog.sort_by(order)
    assert catalog.selected_sort() == order
    field, direction = order.split(',')
    rows = catalog.wait.until(lambda _: catalog.sorted_rows(field, direction))
    assert rows


@pytest.mark.smoke
@pytest.mark.p1
@pytest.mark.parametrize('term', CASES['search'])
def test_search(catalog, term):
    catalog.visit()
    catalog.search_for(term)
    names = catalog.products()
    assert names
    assert all(term.lower() in name.lower() for name in names)


@pytest.mark.smoke
@pytest.mark.p1
def test_product_details(catalog, product):
    catalog.visit()
    catalog.open_first()
    assert product.text(product.name)
    assert product.text(product.price)

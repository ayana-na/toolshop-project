import json
from pathlib import Path
import pytest
from config.settings import ROOT, EMAIL, PASSWORD
from core.driver import make_driver
from pages.shop import LoginPage, CatalogPage, ProductPage, CartPage, CheckoutPage


def pytest_addoption(parser):
    parser.addoption('--browser', choices=['chrome', 'firefox', 'edge'], default='chrome')
    parser.addoption('--headless', action='store_true')


@pytest.fixture(scope='session')
def data():
    return json.loads((ROOT / 'data/cases.json').read_text())


@pytest.fixture
def driver(request):
    browser = make_driver(request.config.getoption('--browser'), request.config.getoption('--headless'))
    yield browser
    browser.quit()


@pytest.fixture
def login(driver):
    return LoginPage(driver)


@pytest.fixture
def catalog(driver):
    return CatalogPage(driver)


@pytest.fixture
def product(driver):
    return ProductPage(driver)


@pytest.fixture
def cart(driver):
    return CartPage(driver)


@pytest.fixture
def checkout(driver):
    return CheckoutPage(driver)


@pytest.fixture
def logged_in(login):
    login.visit()
    login.login(EMAIL, PASSWORD)
    login.url_contains('/account')
    return login


@pytest.fixture
def cart_with_item(catalog, product, cart):
    catalog.visit()
    catalog.open_first()
    cart.unit_price = product.text(product.price)
    product.add_to_cart()
    cart.visit()
    return cart


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get('driver')
    if report.when in ('setup', 'call') and report.failed and browser:
        import base64
        folder = Path('reports/screenshots')
        folder.mkdir(parents=True, exist_ok=True)
        name = item.nodeid.replace('/', '_').replace('::', '_').replace('[', '_').replace(']', '')
        path = folder / f'{name}.png'
        try:
            path.with_suffix('.txt').write_text(f'URL: {browser.current_url}\nTitle: {browser.title}\n{browser.page_source[:12000]}', encoding='utf-8')
            browser.save_screenshot(str(path))
            from pytest_html import extras
            report.extras = getattr(report, 'extras', []) + [extras.image(base64.b64encode(path.read_bytes()).decode())]
        except Exception:
            pass

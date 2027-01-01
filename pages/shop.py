from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from pages.base import BasePage


def test_id(value):
    return (By.CSS_SELECTOR, f'[data-test="{value}"]')


class LoginPage(BasePage):
    email = test_id('email')
    password = test_id('password')
    submit = test_id('login-submit')
    error = test_id('login-error')

    def visit(self):
        self.open('/auth/login')

    def login(self, email, password):
        self.type(self.email, email)
        self.type(self.password, password)
        self.click(self.submit)


class CatalogPage(BasePage):
    cards = test_id('product-card')
    names = test_id('product-name')
    search = test_id('search-query')
    search_button = test_id('search-submit')
    sort = test_id('sort')
    first_link = (By.CSS_SELECTOR, '[data-test="product-name"]')

    def visit(self):
        self.open('/')

    def products(self):
        return self.retry(lambda: [e.text for e in self.elements(self.names)])

    def search_for(self, term):
        self.type(self.search, term)
        self.click(self.search_button)
        self.visible((By.CSS_SELECTOR, '[data-test="search_completed"]'))

    def sort_by(self, value):
        self.select(self.sort, value)

    def selected_sort(self):
        return self.retry(lambda: Select(self.visible(self.sort)).first_selected_option.get_attribute('value'))

    def sorted_rows(self, field, direction):
        from decimal import Decimal
        import re
        def read():
            if field == 'name':
                values = [name.casefold() for name in self.products()]
            else:
                prices = self.elements(test_id('product-price'))
                values = [Decimal(re.sub(r'[^0-9.]', '', e.text)) for e in prices]
            return values if values and values == sorted(values, reverse=direction == 'desc') else False
        return self.retry(read)

    def open_first(self):
        self.click(self.first_link)
        self.url_contains('/product/')


class ProductPage(BasePage):
    name = test_id('product-name')
    price = test_id('unit-price')
    add = test_id('add-to-cart')
    quantity = test_id('quantity')

    def add_to_cart(self):
        self.click(self.add)


class CartPage(BasePage):
    cart_link = test_id('nav-cart')
    items = test_id('product-title')
    total = test_id('cart-total')
    quantity = test_id('product-quantity')
    checkout = test_id('proceed-1')

    def visit(self):
        self.click(self.cart_link)
        self.url_contains('/checkout')

    def change_quantity(self, value):
        from selenium.webdriver.common.keys import Keys
        def update():
            element = self.visible(self.quantity)
            self.log.info('Update cart quantity to %s', value)
            current = int(element.get_attribute('value'))
            element.click()
            key = Keys.ARROW_UP if value > current else Keys.ARROW_DOWN
            for _ in range(abs(value - current)):
                element.send_keys(key)
            element.send_keys(Keys.TAB)
        self.retry(update)

    def next(self):
        self.click(self.checkout)


class CheckoutPage(BasePage):
    proceed_login = test_id('proceed-2')
    confirmation = (By.ID, 'order-confirmation')
    country = test_id('country')
    state = test_id('state')
    postal = test_id('postal_code')
    address = test_id('street')
    city = test_id('city')
    house = test_id('house_number')
    next_details = test_id('proceed-3')
    payment = test_id('payment-method')
    confirm = test_id('finish')
    success = test_id('payment-success-message')

    def fill_details(self, data):
        self.click(self.proceed_login)
        self.select(self.country, 'US')
        for locator, key in [ (self.state, 'state'),
                             (self.postal, 'postal'), (self.address, 'address'), (self.city, 'city')]:
            self.type(locator, data[key])
        self.type(self.house, '123')
        self.click(self.next_details)

    def pay(self):
        self.select(self.payment, 'cash-on-delivery')
        self.click(self.confirm)
        self.visible(self.success)
        self.wait.until(lambda _: self.visible(self.confirm).text.strip().lower() == 'confirm')
        self.click(self.confirm)

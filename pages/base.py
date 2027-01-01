from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from core.log import get_logger
from config.settings import BASE_URL


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.log = get_logger()

    def retry(self, action):
        for attempt in range(3):
            try:
                return action()
            except StaleElementReferenceException:
                if attempt == 2:
                    raise

    def open(self, path=''):
        self.driver.get(BASE_URL + path)
        if 'just a moment' in self.driver.title.lower():
            raise RuntimeError('Cloudflare verification blocked Toolshop. Use an authorized test instance via TOOLSHOP_BASE_URL.')

    def visible(self, locator):
        return self.retry(lambda: self.wait.until(EC.visibility_of_element_located(locator)))

    def elements(self, locator):
        return self.retry(lambda: self.wait.until(EC.presence_of_all_elements_located(locator)))

    def click(self, locator):
        def action():
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.log.info('Click %s', locator)
            element.click()
        self.retry(action)

    def type(self, locator, value):
        def action():
            element = self.visible(locator)
            self.log.info('Type into %s', locator)
            element.clear()
            element.send_keys(value)
        self.retry(action)

    def select(self, locator, value):
        from selenium.webdriver.support.ui import Select
        def action():
            self.log.info('Select %s in %s', value, locator)
            Select(self.visible(locator)).select_by_value(value)
        self.retry(action)

    def tab(self, locator):
        from selenium.webdriver.common.keys import Keys
        def action():
            self.log.info('Press Tab in %s', locator)
            self.visible(locator).send_keys(Keys.TAB)
        self.retry(action)

    def text(self, locator):
        return self.retry(lambda: self.visible(locator).text)

    def url_contains(self, part):
        return self.wait.until(EC.url_contains(part))

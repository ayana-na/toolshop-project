from selenium import webdriver


def make_driver(browser, headless):
    if browser == 'firefox':
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument('-headless')
        driver = webdriver.Firefox(options=options)
    else:
        options = webdriver.EdgeOptions() if browser == 'edge' else webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless=new')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1440,1000')
        driver = webdriver.Edge(options=options) if browser == 'edge' else webdriver.Chrome(options=options)
    driver.set_window_size(1440, 1000)
    return driver

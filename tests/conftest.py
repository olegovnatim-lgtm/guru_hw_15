import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager




@pytest.fixture()
def driver_standard_desktop(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )
    yield driver
    driver.quit()

@pytest.fixture()
def driver_full_desktop(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )
    yield driver
    driver.quit()


@pytest.fixture()
def driver_mobile(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=414,896")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )
    yield driver
    driver.quit()


import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.main_page import MainPage


"""
Переопределите параметр с помощью indirect параметризации на уровне теста
"""

@pytest.fixture()
def browser(request):
    options = webdriver.ChromeOptions()

    window_size = getattr(request, "param", "--window-size=1920,1080")
    options.add_argument(window_size)

    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )

    yield driver
    driver.quit()



@pytest.mark.parametrize("browser", ["--window-size=2560,1440"],
                         indirect=True)
def test_github_full_desktop(browser):
    page = MainPage(browser)
    page.open()
    page.sign_in_desktop()



@pytest.mark.parametrize("browser", ["--window-size=414,896"],
                         indirect=True)
def test_github_mobile(browser):
    page = MainPage(browser)
    page.open()
    page.sign_in_mobile()
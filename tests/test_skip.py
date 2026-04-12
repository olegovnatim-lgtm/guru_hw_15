import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.main_page import MainPage

"""
Параметризуйте фикстуру несколькими вариантами размеров окна
Пропустите мобильный тест, если соотношение сторон десктопное (и наоборот)
"""


@pytest.fixture(params=["desktop", "mobile"])
def browser(request):
    if request.param == "desktop":
        window_size = "--window-size=1920,1080"
    else:
        window_size = "--window-size=414,896"

    options = webdriver.ChromeOptions()
    options.add_argument(window_size)
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(
        options=options,
        service=ChromeService(ChromeDriverManager().install())
    )
    driver.param_type = request.param
    yield driver
    driver.quit()


def test_github_desktop(browser):
    if browser.param_type == "mobile":
        pytest.skip(reason="Пропуск: мобильное разрешение")
    page = MainPage(browser)
    page.open()
    page.sign_in_desktop()


def test_github_mobile(browser):
    if browser.param_type == "desktop":
        pytest.skip(reason="Пропуск: десктопное разрешение")
    page = MainPage(browser)
    page.open()
    page.sign_in_mobile()
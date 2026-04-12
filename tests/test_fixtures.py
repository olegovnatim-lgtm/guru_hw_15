from pages.main_page import MainPage


"""
Сделайте разные фикстуры для каждого теста, которые выставят размеры окна браузера
"""

def test_github_standard_desktop(driver_standard_desktop):
    page = MainPage(driver_standard_desktop)
    page.open()
    page.sign_in_desktop()

def test_github_full_desktop(driver_full_desktop):
    page = MainPage(driver_full_desktop)
    page.open()
    page.sign_in_desktop()

def test_github_mobile(driver_mobile):
    page = MainPage(driver_mobile)
    page.open()
    page.sign_in_mobile()


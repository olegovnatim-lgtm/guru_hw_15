from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class MainPage:

     BASE_URL = 'https://github.com/'
     BUTTON_DESKTOP = '(//a[normalize-space()="Sign in"])[2]'
     BUTTON_MOBILE = '(//a[@href="/login"])[1]'

     def __init__(self, driver):
         self.driver = driver

     def open(self):
         self.driver.get('https://github.com/')

     def sign_in_desktop(self):
         button = WebDriverWait(self.driver, 5).until(
             EC.element_to_be_clickable((By.XPATH, self.BUTTON_DESKTOP))
         )
         button.click()

     def sign_in_mobile(self):
         button = WebDriverWait(self.driver, 5).until(
             EC.element_to_be_clickable((By.XPATH, self.BUTTON_MOBILE))
         )
         button.click()


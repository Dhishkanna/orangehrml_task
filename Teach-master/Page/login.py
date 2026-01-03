from selenium import webdriver
from selenium.webdriver.common.by import By
import time


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        self.ADMIN_XPATH = "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[1]"

    def login(self, email, password):
        self.driver.get(self.URL)
        time.sleep(2)
        self.driver.find_element(By.NAME, "username").send_keys(email)
        time.sleep(1)
        self.driver.find_element(By.NAME, "password").send_keys(password)
        time.sleep(1)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        time.sleep(3)

        try:
            self.driver.find_element(By.XPATH, self.ADMIN_XPATH).click()
            print("ADMIN tab clicked")
        except Exception as e:
            print("Error clicking ADMIN:", e)





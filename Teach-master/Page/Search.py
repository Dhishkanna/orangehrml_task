from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class SearchPage:
    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.USERNAME_INPUT = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[1]/div/div[2]/input"
        self.SEARCH_BUTTON = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[2]/button[2]"
        self.DELETE_BUTTON = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[2]/div[3]/div/div[2]/div/div/div[6]/div/button[1]/i"

    def search_user(self, username):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, self.USERNAME_INPUT))
        ).send_keys(username)
        time.sleep(1)

        self.driver.find_element(By.XPATH, self.SEARCH_BUTTON).click()
        print(f"Searched for user: {username}")
        time.sleep(3)

    def delete_user(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, self.DELETE_BUTTON))
            ).click()
            print("Clicked delete icon")
            time.sleep(1)

            # Confirm Delete Popup
            confirm_xpath = "//button[normalize-space()='Yes, Delete']"
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, confirm_xpath))
            ).click()
            print("Confirmed delete")
            time.sleep(3)
        except Exception as e:
            print("Error during delete:", e)

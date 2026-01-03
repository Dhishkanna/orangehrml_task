from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time


class DashboardPage:
    def __init__(self, driver):
        self.driver = driver

        # Locators
        self.ADD_BTN = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[2]/div[1]/button"
        self.ROLE_DROPDOWN = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[1]/div/div[2]/div/div"
        self.STATUS_DROPDOWN = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[3]/div/div[2]/div/div"
        self.EMPLOYEE_NAME = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[2]/div/div[2]/div/div/input"
        self.USERNAME = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div[4]/div/div[2]/input"
        self.PASSWORD = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/input"
        self.CONFIRM_PASSWORD = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[2]/div/div[2]/input"
        self.SAVE_BUTTON = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[3]/button[2]"

    def click_add_button(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.ADD_BTN))).click()
        print("Clicked ADD button")
        time.sleep(1)

    def select_dropdown_option(self, xpath, option_index=1):
        dropdown = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath)))
        dropdown.click()
        time.sleep(1)
        options = self.driver.find_elements(By.XPATH, "//div[@role='listbox']//div[@role='option']")
        if len(options) >= option_index:
            options[option_index - 1].click()
        else:
            print(f"Dropdown option {option_index} not found.")
        time.sleep(1)

    def fill_user_details(self, emp_name, username, password):
        self.driver.find_element(By.XPATH, self.EMPLOYEE_NAME).send_keys(emp_name)
        time.sleep(1)
        self.driver.find_element(By.XPATH, self.USERNAME).send_keys(username)
        time.sleep(1)
        self.driver.find_element(By.XPATH, self.PASSWORD).send_keys(password)
        time.sleep(1)
        self.driver.find_element(By.XPATH, self.CONFIRM_PASSWORD).send_keys(password)
        time.sleep(1)

    def save_user(self):
        self.driver.find_element(By.XPATH, self.SAVE_BUTTON).click()
        print("Clicked SAVE button")
        time.sleep(3)

    def create_user(self, emp_name, username, password):
        self.click_add_button()
        self.select_dropdown_option(self.ROLE_DROPDOWN, option_index=2)    # Role dropdown: option 2
        self.select_dropdown_option(self.STATUS_DROPDOWN, option_index=1)  # Status dropdown: option 1
        self.fill_user_details(emp_name, username, password)
        self.save_user()

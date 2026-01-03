from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LeaveCancelPage:
    def __init__(self, driver):
        self.driver = driver

        # XPaths
        self.FROM_DATE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[1]/div/div[2]/div/div/input"
        self.TO_DATE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[2]/div/div[2]/div/div/input"
        self.LEAVE_STATUS = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[3]/div/div[2]/div/div[1]/div[1]"
        self.LEAVE_TYPE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[1]/div/div[4]/div/div[2]/div/div/div[1]"
        self.EMPLOYEE_NAME = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[2]/div/div[1]/div/div[2]/div/div/input"
        self.SUB_UNIT = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[2]/div/div[2]/div/div[2]/div/div/div[1]"
        self.SEARCH_BTN = "//*[@id='app']/div[1]/div[2]/div[2]/div/div[1]/div[2]/form/div[3]/button[2]"

    def set_date_range(self, from_date, to_date):
        self.driver.find_element(By.XPATH, self.FROM_DATE).clear()
        self.driver.find_element(By.XPATH, self.FROM_DATE).send_keys(from_date)
        time.sleep(1)

        self.driver.find_element(By.XPATH, self.TO_DATE).clear()
        self.driver.find_element(By.XPATH, self.TO_DATE).send_keys(to_date)
        time.sleep(1)

    def select_dropdown_option(self, xpath, visible_text):
        dropdown = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        )
        dropdown.click()
        time.sleep(1)

        option_xpath = f"//div[@role='listbox']//span[text()='{visible_text}']"
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, option_xpath))
        ).click()
        time.sleep(1)

    def enter_employee_name(self, name):
        self.driver.find_element(By.XPATH, self.EMPLOYEE_NAME).send_keys(name)
        time.sleep(1)

    def click_search(self):
        self.driver.find_element(By.XPATH, self.SEARCH_BTN).click()
        print("Clicked Search")
        time.sleep(3)

    def search_leave_cancel(self, from_date, to_date, leave_status, leave_type, emp_name, sub_unit):
        self.set_date_range(from_date, to_date)
        self.select_dropdown_option(self.LEAVE_STATUS, leave_status)
        self.select_dropdown_option(self.LEAVE_TYPE, leave_type)
        self.enter_employee_name(emp_name)
        self.select_dropdown_option(self.SUB_UNIT, sub_unit)
        self.click_search()

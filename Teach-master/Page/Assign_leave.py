from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class AssignLeavePage:
    def __init__(self, driver):
        self.driver = driver

        # XPaths
        self.EMPLOYEE_NAME = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[1]/div/div/div/div[2]/div/div/input"
        self.LEAVE_TYPE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[2]/div/div[1]/div/div[2]/div/div/div[1]"
        self.FROM_DATE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[3]/div/div[1]/div/div[2]/div/div/input"
        self.TO_DATE = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[3]/div/div[2]/div/div[2]/div/div/input"
        self.COMMENT_BOX = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[4]/div/div/div/div[2]/textarea"
        self.ASSIGN_BUTTON = "//*[@id='app']/div[1]/div[2]/div[2]/div/div/form/div[5]/button"

    def select_dropdown_option(self, xpath, visible_text):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, xpath))
        ).click()
        time.sleep(1)

        option_xpath = f"//div[@role='listbox']//span[text()='{visible_text}']"
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, option_xpath))
        ).click()
        time.sleep(1)

    def assign_leave(self, emp_name, leave_type, from_date, to_date, reason):
        # Enter employee name
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, self.EMPLOYEE_NAME))
        ).send_keys(emp_name)
        time.sleep(1)

        # Select leave type from dropdown
        self.select_dropdown_option(self.LEAVE_TYPE, leave_type)

        # Enter from and to date
        self.driver.find_element(By.XPATH, self.FROM_DATE).clear()
        self.driver.find_element(By.XPATH, self.FROM_DATE).send_keys(from_date)
        time.sleep(1)

        self.driver.find_element(By.XPATH, self.TO_DATE).clear()
        self.driver.find_element(By.XPATH, self.TO_DATE).send_keys(to_date)
        time.sleep(1)

        # Enter reason/comment
        self.driver.find_element(By.XPATH, self.COMMENT_BOX).send_keys(reason)
        time.sleep(1)

        # Click assign
        self.driver.find_element(By.XPATH, self.ASSIGN_BUTTON).click()
        print("Leave assigned successfully")
        time.sleep(3)

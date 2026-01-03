import time
from selenium import webdriver
from Page.login import LoginPage
from Page.Dashboard import DashboardPage
from Page.Search import SearchPage
from Page.Leavecan import LeaveCancelPage
from Page.Assign_leave import AssignLeavePage

class TestLogin:
    def __init__(self):
        self.driver = None

    def setup(self):
        browser = input("Enter your browser name (chrome/firefox/edge): ").strip().lower()
        if browser == "chrome":
            self.driver = webdriver.Chrome()
        elif browser == "firefox":
            self.driver = webdriver.Firefox()
        elif browser == "edge":
            self.driver = webdriver.Edge()
        else:
            raise Exception("Unsupported browser")
        self.driver.maximize_window()

    def test_login(self):
        self.setup()
        login_page = LoginPage(self.driver)
        login_page.login("Admin", "admin123")
        print("Login test executed")
        time.sleep(5)
        self.teardown()



    dashboard = DashboardPage(test.driver)
    dashboard.create_user("manda akhil user", "DhineshVicky", "Welcome@123")



    search_page = SearchPage(test.driver)
    search_page.search_user("dhinesh")
    search_page.delete_user()

    assign_page = AssignLeavePage (test.driver)
    assign_page.assign_leave(
        emp_name="Dhinesh",
        leave_type="CAN - Bereavement",
        from_date="2025-08-10",
        to_date="2025-08-11",
        reason="Personal Reason"
    )

    leave_page = LeaveCancelPage(test.driver)
    leave_page.search_leave_cancel(
        from_date="2025-08-10",
        to_date="2025-08-11",
        leave_status="Cancelled",
        leave_type="CAN - Bereavement",
        emp_name="Dhinesh",
        sub_unit="Development"
    )


    def teardown(self):
        self.driver.quit()


if __name__ == "__main__":
    test = TestLogin()
    test.test_login()

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException
)


class LoginPage:

    URL = "https://v2.zenclass.in/login"

    USERNAME = (
        By.XPATH,
        "//input[@type='text']"
    )

    PASSWORD = (
        By.XPATH,
        "//input[@type='password']"
    )

    LOGIN_BTN = (
        By.XPATH,
        "//button[@type='submit']"
    )

    DASHBOARD = (
        By.XPATH,
        "//*[contains(text(),'Dashboard')]"
    )

    AVATAR = (
        By.XPATH,
        "//img[contains(@class,'MuiAvatar-img')]"
    )

    TASK_REFERRAL_POPUP = (
        By.CSS_SELECTOR,
        ".task-referral-popup"
    )

    TASK_REFERRAL_CONTAINER = (
        By.CSS_SELECTOR,
        ".common-popup-main-container"
    )

    LOGOUT = (
        By.XPATH,
        "//div[contains(@class,'user-avatar-menu') and normalize-space()='Log out']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_portal(self):
        self.driver.get(self.URL)

        self.wait.until(
            EC.visibility_of_element_located(
                self.USERNAME
            )
        )

    def enter_username(self, username):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(
                    self.USERNAME
                )
            )

            element.clear()
            element.send_keys(username)

        except TimeoutException as e:
            raise AssertionError(
                "Username input box was not displayed"
            ) from e

    def enter_password(self, password):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(
                    self.PASSWORD
                )
            )

            element.clear()
            element.send_keys(password)

        except TimeoutException as e:
            raise AssertionError(
                "Password input box was not displayed"
            ) from e

    def click_login(self):
        try:
            button = self.wait.until(
                EC.element_to_be_clickable(
                    self.LOGIN_BTN
                )
            )

            button.click()

        except TimeoutException as e:
            raise AssertionError(
                "Login button was not clickable"
            ) from e

        except ElementClickInterceptedException as e:
            raise AssertionError(
                "Login button was blocked by another element"
            ) from e

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def username_displayed(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.USERNAME
                )
            ).is_displayed()

        except (
            TimeoutException,
            NoSuchElementException
        ):
            return False

    def password_displayed(self):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    self.PASSWORD
                )
            ).is_displayed()

        except (
            TimeoutException,
            NoSuchElementException
        ):
            return False

    def login_button_enabled(self):
        try:
            return self.wait.until(
                EC.element_to_be_clickable(
                    self.LOGIN_BTN
                )
            ).is_enabled()

        except (
            TimeoutException,
            NoSuchElementException
        ):
            return False

    def dashboard_displayed(self):
        try:
            self.wait.until(
                EC.url_contains("/dashboard")
            )

            return True

        except TimeoutException:
            return False

    def login_page_displayed(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    self.USERNAME
                )
            )

            return True

        except TimeoutException:
            return False

    def close_task_referral_popup(self):
        try:
            popup = self.driver.find_elements(
                *self.TASK_REFERRAL_POPUP
            )

            if not popup:
                return

            container = self.driver.find_elements(
                *self.TASK_REFERRAL_CONTAINER
            )

            if container:
                self.driver.execute_script(
                    """
                    arguments[0].remove();
                    """,
                    container[0]
                )

            self.wait.until(
                EC.invisibility_of_element_located(
                    self.TASK_REFERRAL_POPUP
                )
            )

        except (
            TimeoutException,
            NoSuchElementException
        ):
            pass

    def logout(self):
        self.close_task_referral_popup()

        try:
            avatar = self.wait.until(
                EC.element_to_be_clickable(
                    self.AVATAR
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                avatar
            )

            logout = self.wait.until(
                EC.element_to_be_clickable(
                    self.LOGOUT
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                logout
            )

            self.wait.until(
                EC.url_contains("/login")
            )

        except TimeoutException as e:
            raise AssertionError(
                f"Logout failed. Current URL: {self.driver.current_url}"
            ) from e

        except ElementClickInterceptedException as e:
            raise AssertionError(
                "Logout element was blocked by another element"
            ) from e
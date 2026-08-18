from pages.login_page import LoginPage


VALID_USER = "arunsakthivel3107@outlook.com"
VALID_PASS = "Anh3107"


def test_successful_login(driver):

    page = LoginPage(driver)

    page.open_portal()

    page.login(
        VALID_USER,
        VALID_PASS
    )

    assert page.dashboard_displayed(), \
        "Successful login failed"


def test_unsuccessful_login(driver):

    page = LoginPage(driver)

    page.open_portal()

    page.login(
        "wrong@gmail.com",
        "wrong123"
    )

    assert page.login_page_displayed(), \
        "Invalid login should remain on login page"


def test_username_box(driver):

    page = LoginPage(driver)

    page.open_portal()

    assert page.username_displayed(), \
        "Username input box is not displayed"


def test_password_box(driver):

    page = LoginPage(driver)

    page.open_portal()

    assert page.password_displayed(), \
        "Password input box is not displayed"


def test_submit_button(driver):

    page = LoginPage(driver)

    page.open_portal()

    assert page.login_button_enabled(), \
        "Login button is not enabled"


def test_logout(driver):

    page = LoginPage(driver)

    page.open_portal()

    page.login(
        VALID_USER,
        VALID_PASS
    )

    assert page.dashboard_displayed(), \
        "Login failed before logout"

    page.logout()

    assert page.login_page_displayed(), \
        "Logout failed"
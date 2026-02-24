import pytest
from pages.login_page import LoginPage

def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.enter_username("tomsmith")
    login_page.enter_password("SuperSecretPassword!")
    login_page.click_login()

    message = login_page.get_flash_message()

    assert "You logged into a secure area!" in message

def test_login_failed(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.enter_username("wronguser")
    login_page.enter_password("wrongpass")
    login_page.click_login()

    message = login_page.get_flash_message()

    assert "Your username is invalid!" in message
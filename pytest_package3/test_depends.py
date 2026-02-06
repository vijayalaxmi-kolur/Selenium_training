import time
import pytest

from selenium import webdriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

@pytest.fixture(scope='module')
def setup():
        driver=webdriver.Chrome(opts)
        driver.get('https://www.saucedemo.com/')
        time.sleep(2)
        yield driver
        driver.close()

@pytest.mark.dependency()
def test_login(setup):
    setup.find_element('id','user-name').send_keys('standard_user')
    time.sleep(2)
    setup.find_element('id','password').send_keys('secret_sauce')
    time.sleep(2)
    setup.find_element('id','login-button').click()
    time.sleep(3)
    wait=WebDriverWait(setup,5)
    wait.until(expected_conditions.url_contains("inventory"))

@pytest.mark.dependency(depends=['test_login'])
def test_logout(setup):
    setup.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
    time.sleep(2)
    setup.find_element('id','logout_sidebar_link').click()



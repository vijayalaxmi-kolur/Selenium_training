import pytest
import time

from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

@pytest.fixture(scope='class',params=['chrome','firefox','edge'])
def setup(request):
    parameter=request.param

    if parameter == 'chrome':
        driver=webdriver.Chrome(opts)
    elif parameter == 'firefox':
        driver=webdriver.Firefox()
    elif parameter == 'edge':
        driver=webdriver.Edge()

    driver.get('https://demowebshop.tricentis.com/')
    time.sleep(2)
    yield driver
    driver.close()

class TestRegister:

    def test_register(self,setup):
        setup.find_element('xpath', '//a[text()="Register"]').click()
        time.sleep(1)

    def test_gender_button(self,setup):
        setup.find_element('id','gender-female').click()

    def test_first_name(self,setup):
        setup.find_element('id','FirstName').send_keys('vijaya')

    def test_last_name(self,setup):
        setup.find_element('id','LastName').send_keys('kolur')

    def test_email(self,setup):
        setup.find_element('id','Email').send_keys('vijaya@gmail.com')

    def test_password(self,setup):
        setup.find_element('id','Password').send_keys('laxmi')

    def test_confirm_password(self,setup):
        setup.find_element('id','ConfirmPassword').send_keys('laxmi')

class TestLogin:
    def test_login(self,setup):
        setup.find_element('xpath','//a[text()="Log in"]').click()

    def test_login_email(self,setup):
        setup.find_element('id','Email').send_keys('vijaya@gmail.com')

    def test_login_password(self,setup):
        setup.find_element('id','Password').send_keys('laxmi')
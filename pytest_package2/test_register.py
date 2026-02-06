import time
import pytest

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

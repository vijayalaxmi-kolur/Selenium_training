import pytest
class TestLogin:
    def test_login(self,setup):
        setup.find_element('xpath','//a[text()="Log in"]').click()

    def test_login_email(self,setup):
        setup.find_element('id','Email').send_keys('vijaya@gmail.com')

    def test_login_password(self,setup):
        setup.find_element('id','Password').send_keys('laxmi')
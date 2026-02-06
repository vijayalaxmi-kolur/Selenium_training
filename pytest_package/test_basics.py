#def test_login():
#     print('login executing')
#
# def test_logout():
#     print('logout executing')


#-------------------------------------------------------------------------------------------------------------------------

import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver=webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')

time.sleep(2)

class TestRegister:
    def test_register(self):
        driver.find_element('xpath','')
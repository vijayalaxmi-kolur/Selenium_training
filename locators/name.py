import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get('https://www.saucedemo.com/')
driver.find_element('name','user-name').send_keys('standard_user')
driver.find_element('name','password').send_keys('secret_sauce')
driver.find_element('name','login-button').click()
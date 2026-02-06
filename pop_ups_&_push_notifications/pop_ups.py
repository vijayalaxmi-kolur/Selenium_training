import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)
#driver.get('https://the-internet.herokuapp.com/basic_auth')
# to enter the username and password we need to edit the url like 'https://username:password@url'
driver.get('https://admin:admin@the-internet.herokuapp.com/basic_auth')
time.sleep(2)
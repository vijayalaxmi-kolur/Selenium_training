#1)click():

import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)
driver.get('https://www.amazon.in/')
time.sleep(5)
# driver.find_element('partial link text','Sell').click()
# time.sleep(2)

#2)send_keys():
driver.find_element('xpath','//input[@type="text"]').send_keys('phone')
time.sleep(2)

#3)submit:
# driver.find_element('xpath','//input[@type="submit"]').submit()

#4)clear():
driver.find_element('xpath','//input[@type="text"]').clear()
time.sleep(2)


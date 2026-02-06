import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get('https://www.kushals.com/')
time.sleep(4)
driver.find_element('partial link text','Bangles').click()
time.sleep(1)
driver.find_element('partial link text','Accessories').click()
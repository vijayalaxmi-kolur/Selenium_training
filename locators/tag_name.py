import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\css_selector.html')
time.sleep(4)
driver.find_element('tag name','input').send_keys('vijaya')
time.sleep(2)
driver.find_element('tag name','input').send_keys('laxmi')
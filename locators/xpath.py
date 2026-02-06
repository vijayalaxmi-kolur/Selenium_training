import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)
driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\css_selector.html')
time.sleep(2)
driver.find_element('xpath','html/body/table[1]/tbody/tr[2]/td/input[1]').send_keys('vijayalxmi')
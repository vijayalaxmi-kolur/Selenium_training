
# example 1
# import time
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# driver.get('https://www.saucedemo.com/')
# time.sleep(5)
# driver.find_element('id','user-name').send_keys('standard_user')
# driver.find_element('id','password').send_keys('secret_sauce')
# driver.find_element('id','login-button').click()
# time.sleep(5)
# driver.find_element('id','react-burger-menu-btn').click()
# time.sleep(2)
# driver.find_element('id','logout_sidebar_link').click()

#example2
import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)
driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)
driver.find_element('id','name').send_keys('vijayalaxmi')
time.sleep(2)
driver.find_element('id','email').send_keys('vijaya@gmail.com')
time.sleep(2)
driver.find_element('id','phone').send_keys('946738930')
time.sleep(2)
driver.find_element('id','textarea').send_keys('bengaluru')
time.sleep(2)
driver.find_element('id','female').click()
time.sleep(2)
driver.find_element('id','saturday').click()
time.sleep(2)
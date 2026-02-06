#1)is_displayed():

# from selenium import webdriver
# import time
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# time.sleep(2)
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(5)
# books1=driver.find_element('xpath','(//a[contains(text(),"Books")])[1]')
# print(books1.is_displayed())
# books2=driver.find_element('xpath','(//a[contains(text(),"Books")])[2]')
# print(books2.is_displayed())

#2)is_enabled:

# from selenium import webdriver
# import time
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
# time.sleep(2)
# driver.get("https://www.instagram.com/accounts/emailsignup/")
# time.sleep(2)
# sign_up=driver.find_element('xpath','//button[@type="button"]')
# print(sign_up.is_enabled())
# log_in=driver.find_element('xpath',"//button[text()='Sign Up']")
# print(log_in.is_enabled())

#3)is_selected

from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)
driver.get('https://demowebshop.tricentis.com/register')
time.sleep(2)
male=driver.find_element('id','gender-male')
print(male.is_selected())
time.sleep(2)
female=driver.find_element('id','gender-female')
print(female.is_selected())



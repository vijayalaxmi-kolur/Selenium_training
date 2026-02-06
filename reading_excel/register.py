import time
from selenium import webdriver
from read_excel import read_test_data

opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)
data=read_test_data()
driver.get('https://demowebshop.tricentis.com/')

time.sleep(2)
driver.find_element('xpath',"//a[text()='Register']").click()
time.sleep(2)

driver.find_element('id','gender-male').click()
driver.find_element('id','FirstName').send_keys(data['fname'])
driver.find_element('id','LastName').send_keys(data['lname'])
driver.find_element('id','Email').send_keys(data['email_id'])
driver.find_element('id','Password').send_keys(data['pwd'])
driver.find_element('id','ConfirmPassword').send_keys(data['confirm_pwd'])
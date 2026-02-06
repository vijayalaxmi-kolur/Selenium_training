from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver=webdriver.Chrome(opts)
driver.get('https://demowebshop.tricentis.com/')
id=driver.find_element('id','bar-notification')
#tag_name
print(id.tag_name)
reg=driver.find_element('xpath',"//a[text()='Register']")
#text_name
print(reg.text)
login=driver.find_element('xpath',"//a[text()='Log in']")
#get_attribute
print(login.get_attribute('href'))
#get_dom_attribute
print(login.get_dom_attribute('href'))
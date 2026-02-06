from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)
driver.get('https://testautomationpractice.blogspot.com')
time.sleep(2)
driver.find_element('xpath',"//button[text()='Confirmation Alert']").click()
time.sleep(2)
alert_obj=driver.switch_to.alert
alert_obj.accept() #to accept the alert
time.sleep(2)
driver.find_element('xpath',"//button[text()='Confirmation Alert']").click()
time.sleep(2)
alert_obj.dismiss()#to dismiss the alert

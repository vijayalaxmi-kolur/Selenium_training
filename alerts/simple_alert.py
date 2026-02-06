from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)

#simple alert

driver.get('https://testautomationpractice.blogspot.com')
time.sleep(2)
driver.find_element('xpath',"//button[text()='Simple Alert']").click()
time.sleep(2)
alert_obj=driver.switch_to.alert
#alert_obj.accept() this or dismiss to click ok in simple alert
alert_obj.dismiss()


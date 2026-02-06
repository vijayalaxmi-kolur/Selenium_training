from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)
driver=webdriver.Chrome(opts)
wait=WebDriverWait(driver,50)
driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\progressbar.html')
time.sleep(2)

driver.find_element('xpath',"//button[text()='Click Me']").click()
wait.until(expected_conditions.visibility_of_element_located(('xpath',"//div[text()='100%']")))
time.sleep(2)
driver.find_element('xpath',"//button[text()='Click Me']").click()


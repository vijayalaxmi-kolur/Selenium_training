# mouse_hovering or move_to_element
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)

driver.get('https://www.myntra.com/')
time.sleep(2)

act_obj=ActionChains(driver)

#move_to_element or hovering
men=driver.find_element('xpath',"//a[text()='Men']")
act_obj.move_to_element(men).perform()
time.sleep(2)

women=driver.find_element('xpath',"(//a[text()='Women'])[1]")
act_obj.move_to_element(women).perform()
time.sleep(2)

#double click

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)

act_obj=ActionChains(driver)
















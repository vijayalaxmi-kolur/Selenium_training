from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)
ac=ActionChains(driver)
driver.implicitly_wait(10)
driver.get('https://www.linkedin.com')

 #locate the iframe
google_frame=driver.find_element('xpath','//iframe[@title="Sign in with Google Button"]')

#switch the driver to the iframe

driver.switch_to.frame(google_frame)

#perfrom the operations on the frame

driver.find_element('xpath',"//span[text()='Continue with Google']").click()

#back to parent frame

driver.switch_to.parent_frame()

#-------------------------------------------------------------------------------------------------------------------
#scoll down using action chains

ele=driver.find_element('xpath','//h2[@id="bottom-cta-section__header"]')
ac.scroll_to_element(ele).perform()

#locate the iframe

youtube_frame=driver.find_element('xpath','//iframe[@class="w-full h-full lazy-loaded"]')

#switch the driver

driver.switch_to.frame(youtube_frame)

#perfrom the operation in the frame

driver.find_element('xpath','//button[@title="Play"]').click()

#back to parent-frame

driver.switch_to.parent_frame()




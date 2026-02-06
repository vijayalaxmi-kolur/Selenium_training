from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)
driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)
parent_handle=driver.current_window_handle
print(parent_handle)  #address of the parent_handle
driver.find_element('xpath',"//a[text()='YouTube']").click()

for handle in driver.window_handles:
    driver.switch_to.window(handle)
    if 'youtube' in driver.current_url:
        driver.find_element('xpath','//input[@name="search_query"]').send_keys('selenium classes')
        time.sleep(2)

driver.switch_to.window(parent_handle)
time.sleep(2)
driver.find_element('xpath',"//a[text()='Google+']").click()
time.sleep(2)

for handle in driver.window_handles:
    driver.switch_to.window(handle)
    if 'googleblog' in driver.current_url:
        driver.find_element('xpath','//input[@placeholder="Search blog"]').send_keys('google pixel')
        time.sleep(2)

driver.switch_to.window(parent_handle)
time.sleep(2)




#example1
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
# #press control on the keyboard and hover on expected_conditions to get the details of the expected conditions
# import time
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# driver=webdriver.Chrome(opts)
# wait=WebDriverWait(driver,10)
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
# driver.find_element('id','user-name').send_keys('standard_user')
# time.sleep(2)
# driver.find_element('id','password').send_keys('secret_sauce')
# time.sleep(2)
# driver.find_element('id','login-button').click()
# try:
#     wait.until(expected_conditions.visibility_of_element_located(('xpath','//span[text()="Products"]')))
#     print('successful login')
# except:
#     print('unsuccessful login')


#example 2:(implicit wait):

# from selenium import webdriver
# import time
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
# driver.implicitly_wait(50)
# driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\progressbar.html')
# driver.find_element('xpath','//button[text()="Click Me"]').click()
# driver.find_element('xpath','//div[text()="100%"]')
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Click Me"]').click()

#explicit_wait example 2

# import time
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)
# wait=WebDriverWait(driver,50)
# driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\progressbar.html')
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Click Me"]')
# wait.until(expected_conditions.visibility_of_element_located(('xpath','//button[text()="Click Me"]')))
# time.sleep(2)
# driver.find_element('xpath','//button[text()="Click Me"]').click()








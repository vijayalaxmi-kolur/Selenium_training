#to launch the application in Chrome browser
import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
driver.get('https://www.myntra.com/')
time.sleep(5)

#to maximize the window
driver.maximize_window()
time.sleep(5)

#to minimise the window
# driver.minimize_window()
# time.sleep(5)

#to go back
driver.back()
time.sleep(3)

#to go forward
driver.forward()
time.sleep(3)

#to refresh
driver.refresh()
time.sleep(3)

#to close the browser
# driver.close()
# time.sleep(3)

#properties of the browser
#current_url
print(driver.current_url)

#title of the page
print(driver.title)

#name of the browser
print(driver.name)

#page source
print(driver.page_source)

#to take the screenshot of the current page
# driver.save_screenshot('myntra_homepage.png')

#to take the screenshot in the different location/directory
driver.save_screenshot(r'C:\Users\Admin\PycharmProjects\selenium_training\training\screenshot\Myntra_homepage.png')


import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)

#1)locating web element using attribute name and attribute value

# driver.get('https://www.jiomart.com/')
# time.sleep(2)
# driver.find_element('xpath','//img[@alt="close icon"]').click()
# time.sleep(2)

#2)locating web element using text

# driver.get('https://www.amazon.in/')
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Mobiles"]').click()

#3)locating when multiple occurences are there

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
# driver.find_element('xpath','(//input[@type="text"])[2]').send_keys('kolur')

#4)indexing and contains

# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
# driver.find_element('xpath','(//a[contains(text(),"Books")])[3]').click()
# time.sleep(2)

#5) locating dependent and independent elements
# driver.get('https://www.python.org/')
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Downloads"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Python 3.13.8"]/../..//a[text()="Release notes"]').click()
# time.sleep(2)


driver.get('https://www.amazon.in/')
time.sleep(4)
driver.find_element('xpath', '//input[@name="field-keywords"]').send_keys('Perfume')
time.sleep(2)
driver.find_element('xpath', '//input[@id="nav-search-submit-button"]').click()
time.sleep(2)
driver.find_element('xpath', '//span[@class="a-truncate-cut"]').click()
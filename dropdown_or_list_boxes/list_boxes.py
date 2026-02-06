from selenium import webdriver
from selenium.webdriver.support.select import Select
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Chrome(opts)

driver.get(r'C:\Users\Admin\PycharmProjects\selenium_training\files\demo.html')
time.sleep(2)

#single select drop down

# std_cars=driver.find_element('xpath','//select[@id="standard_cars"]')
#
# select_obj=Select(std_cars)
#
# select_obj.select_by_index(1)
# time.sleep(2)
#
# select_obj.select_by_value('bmw')
# time.sleep(2)
#
# select_obj.select_by_visible_text('Honda')
# time.sleep(2)

#---------------------------------------------------------------------------------------------------------

#multi_select_dropdown

multiple_cars=driver.find_element('xpath','//select[@id="multiple_cars"]')
select_obj=Select(multiple_cars)

#select by index

# select_obj.select_by_index(1)
# time.sleep(2)
# select_obj.select_by_index(3)
# time.sleep(2)

##select by value

# select_obj.select_by_value('aud')
# time.sleep(2)
# select_obj.select_by_value('lr')
# time.sleep(2)
# select_obj.select_by_value('min')
# time.sleep(2)

##select_by_visible_text

# select_obj.select_by_visible_text('Land Rover')
# time.sleep(2)
# select_obj.select_by_visible_text('Nissan')
# time.sleep(2)
# select_obj.select_by_visible_text('Volvo')
# time.sleep(2)

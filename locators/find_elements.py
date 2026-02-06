import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver=webdriver.Chrome(opts)
time.sleep(2)
# driver.get('https://www.myntra.com/')
# time.sleep(2)
# popular_searches=driver.find_elements('xpath','//div[@class="desktop-pSearchlinks"]/a')
#
# for ele in popular_searches:
#     print(ele.text)

# ASSIGNMENT
# 1)wap to print the shoe name and shoe price of adidas original shoes in myntra

# driver.find_element('xpath','//input[@placeholder="Search for products, brands and more"]').send_keys('Adidas Originals')
# time.sleep(2)
# driver.find_element('xpath','//a[@class="desktop-submit"]').click()
# time.sleep(2)
# product_name=driver.find_elements('xpath','//h4[@class="product-product"]')
# time.sleep(2)
# for prod in product_name:
#     print(prod.text)
# product_price=driver.find_elements('xpath','//span[@class="product-discountedPrice"]')
# time.sleep(2)
# for price in product_price:
#     print(price.text)

#2)wap to print the colors available for adidas original shoes in https://www.myntra.com/
# driver.find_element('xpath','//div[@class="colour-more"]/span').click()
# time.sleep(2)
# colors_adidas=driver.find_elements('xpath','//label[@class="common-customCheckbox"]')
# time.sleep(2)
# for colors in colors_adidas:
#     print(colors.text)


#3)wap to fetch all the recommended movies in https://in.bookmyshow.com/

# driver.get('https://in.bookmyshow.com/explore/home/bengaluru')
# time.sleep(2)
# movies_name=driver.find_elements('xpath','//div[@class="sc-7o7nez-0 lkwOqB"]')
# time.sleep(2)
# for movie in movies_name:
#     print(movie.text)

#4)wap to print the menu items of the items available in domino's pizza in https://www.zomato.com/bangalore/delivery

driver.get('https://www.zomato.com/bangalore/delivery')
time.sleep(2)
driver.find_element('xpath','//input[@placeholder="Search for restaurant, cuisine or a dish"]').send_keys('pizza')
time.sleep(2)
driver.find_element('xpath','//input[@placeholder="Search for restaurant, cuisine or a dish"]').click()
time.sleep(2)
driver.find_element('xpath','//div[@class="sc-bTiqRo sc-bEufUU bnShdz"]').click()
time.sleep(2)
driver.find_element('xpath','''//h4[text()="Domino's Pizza"]''').click()
time.sleep(2)
pizza_names=driver.find_elements('xpath','//h4[@class="sc-dZQrDN drOzEM"]')

for pizza in pizza_names:
    print(pizza.text)
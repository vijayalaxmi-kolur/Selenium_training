# to comment and uncomment use cntrl+/

#to launch/initialise Chrome browser
# import time
# from selenium import webdriver
# c_driver=webdriver.Chrome()
# time.sleep(20)

#to launch Firefox browser
# from selenium import webdriver
# f_driver=webdriver.Firefox()

#to launch Edge browser
# import time
# from selenium import webdriver
# e_driver=webdriver.Edge()
# time.sleep(5)

#to stop the Chrome browser from closing automatically
# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts.add_experimental_option('detach',True)
# driver=webdriver.Chrome(opts)

#to stop firefox browser from closing automatically
# from selenium import webdriver
# driver=webdriver.Firefox()

#to stop edge browser from closing automatically
from selenium import webdriver
opts=webdriver.EdgeOptions()
opts.add_experimental_option('detach',True)
driver=webdriver.Edge(opts)


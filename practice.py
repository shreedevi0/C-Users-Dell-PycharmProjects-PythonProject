import time
from selenium import webdriver
from selenium.webdriver.support.select import Select

class Multiselect():
    def Locate_myltiselect(self):
        browser=webdriver.Chrome(executable_path="")
        browser.maximize_window()
        browser.get("")
        time.sleep(3)
        browser.find_element_by_xpath(//select[@id='et_pb_contact_courses_0']).click()
        time.sleep(3)

       dropdown= broser.find_element_by_xpath("")
       dd=select(dropdown)
       dd.select_by_value()
    time.sleep(3)




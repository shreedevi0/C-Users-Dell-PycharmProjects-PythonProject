import time
from selenium import webdriver

class login():
    def login_method(self):
        browser=webdriver.Chrome(executable_path="")
        browser.maximize_window()
        browser.get("")
        time.sleep(3)
        browser.find_element_by_xpath("").clear()
        time.sleep(3)
        browser.find_element_by_xpath("").send_keys("nsr@gmail.com")
        time.sleep(3)
        browser.find_element_by_xpath("").clear()
        browser.find_element_by_xpath("").send_keys("as@123")
        time.sleep(3)
        browser.find_element_by_xpath("").click()
        time.sleep(3)

obj_login=login()
obj_login.login_method()

//iframe[@class='demo-frame']
/iframe[@class='demo-frame'

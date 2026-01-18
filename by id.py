import time
from selenium import webdriver

class Element_by_id():
    def Locate_by_id(self):
        browser = webdriver.Chrome(executable_path=r"D:\chromedriver.exe")
        browser.maximize_window()
        browser.get("https://secure.yatra.com/social/common/yatra/signin.htm")
        browser.find_element_by_id("login-input").send_keys("nsr.email.com")
        time.sleep(1)

Login=Element_by_id()
Login.Locate_by_id()

##3########

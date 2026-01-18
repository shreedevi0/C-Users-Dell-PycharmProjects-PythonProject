import time
from selenium import webdriver

class Login_button():
    def Element_Login_button(self):
        browser = webdriver.Chrome(executable_path=r"D:\chromedriver.exe")
        browser.maximize_window()
        browser.get("https://admin-demo.nopcommerce.com/login")
        time.sleep(3)
        browser.find_element_by_xpath("//input[@id='Email']").clear()
        time.sleep(3)
        browser.find_element_by_xpath("//input[@id='Email']").send_keys("nsr@gmail.com")
        time.sleep(3)
        browser.find_element_by_xpath("//input[@id='Password']").clear()
        time.sleep(3)
        browser.find_element_by_xpath("//input[@id='Password']").send_keys("admin")
        time.sleep(3)
        browser.find_element_by_xpath("//button[normalize-space()='Log in']").click()
        time.sleep(3)

Login=Login_button()
Login.Element_Login_button()
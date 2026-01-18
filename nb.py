import time
from selenium import webdriver

class screenshot():
    def screen(self):
        browser = webdriver.Chrome(executable_path=r"D:\chromedriver.exe")
        browser.maximize_window()
        browser.get("https://secure.yatra.com/social/common/yatra/signin.htm")
        time.sleep(3)

        ctn_btn_scrn=browser.find_element_by_xpath("//button[@id='login-continue-btn']")
        ctn_btn_scrn.screenshot(".\\tn_btn_scrn.png")

        browser.save_screenshot(".\\full_screen.png")

        #if it is full screenshot
        browser.save_screenshot(r"D:\Screen shots\practice.png")

obj=screenshot()
obj.screen()

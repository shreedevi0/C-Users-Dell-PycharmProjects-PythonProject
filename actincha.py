import time
from selenium import webdriver
from selenium.webdriver import ActionChains

class action():
    def actionchain(self):
        browser =webdriver.Chrome(executable_path=r"D:\chromedriver.exe")
        browser.maximize_window()
        time.sleep(3)
        browser.get("https://www.snapdeal.com/products/mobiles-mobile-phones?sort=plrty")
        time.sleep(3)

        browser.find_element_by_xpath("//input[@id='inputValEnter']").send_keys("Women Kurtis")
        time.sleep(3)
        browser.find_element_by_xpath("//span[@class='searchTextSpan']").click()
        time.sleep(3)
        right_scroll=browser.find_element_by_xpath("//a[@class='price-slider-scroll right-handle ui-slider-handle ui-state-default ui-corner-all hashAdded']")
        ActionChains(browser).move_to_element(right_scroll).click_and_hold(right_scroll).move_by_offset(-80,0).release().perform()
        time.sleep(3)

obj=action()
obj.actionchain()


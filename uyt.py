import time
from selenium import webdriver
from selenium.webdriver import ActionChains

class scroo_bar():
    def scrooll(self):
        browser=webdriver.Chrome("executable_path")
        browser.maximize_window()
        browser.get("")
        time.sleep(1)
        browser.find_element_by_xpath("").click()
        time.sleep(1)
        browser..find_element_by_xpath("").click()
        time.sleep(1)
        right_scroll=find_elemenent_by_xpath("")
        ActionChains(browser).move_to_element(rightscroll).clcik_and_hold(right_scroll)_move_by_offset(-81,0).release().perform

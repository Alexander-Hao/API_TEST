from selenium import webdriver
import time
from selenium.webdriver.support.wait import WebDriverWait
import time

class Base:
    def __init__(self,driver):
        self.driver = driver

    #点击方法
    def base_log_click(self,loc):
        self.base_find_ele(loc).click()

    #查找元素
    def base_find_ele(self,loc,timeout=10,poll_frequency=0.5):
        return WebDriverWait(self.driver,timeout = timeout,poll_frequency= poll_frequency).until(lambda x: x.find_element(*loc))

    #输入方法
    def base_input(self,loc,text):
        ele = self.base_find_ele(loc)
        ele.clear()
        ele.send_keys(text)

    #获取文本方法
    def base_get_txt(self):
        return self.driver.switch_to.alert.text

    # 确认提示框方法
    def base_click_alert(self):
        return self.driver.switch_to.alert.accept()

    #截图方法
    def base_get_screenshot(self):
        self.driver.get_screenshot_as_file("v4/image/{}.png".format(time.strftime("%Y_%m_%d_%H_%M_%S")))
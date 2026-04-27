import time
from selenium.webdriver.support.wait import WebDriverWait


class Base:
    def __init__(self,driver):
        self.driver = driver
    #查找元素
    def base_find_element(self,loc ,t = 10,p = 0.5):
        return WebDriverWait(self.driver, timeout = t, poll_frequency= p).until(lambda x: x.find_element(*loc))

    #点击元素
    def base_click(self,loc):
        self.base_find_element(loc).click()

    #截图
    def base_screenshot(self):
        self.driver.get_screenshot_as_file("cal_test/photo/p{}.png".format(time.strftime("%Y_%m_%d_%H_%M_%S")))

    #获取value值
    def base_get_value(self,loc):
        return self.base_find_element(loc).get_attribute("value")
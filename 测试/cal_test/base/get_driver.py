from selenium import webdriver
from cal_test.page import *

class GetDriver:
    driver = None

    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            cls.driver = webdriver.Chrome()
            cls.driver.get(cal_url)
            cls.driver.maximize_window()
            return cls.driver

    @classmethod
    def qiut_driver(cls):
        if cls.driver:
            cls.driver.quit()
            #注意：一定要置空浏览器
            cls.driver = None
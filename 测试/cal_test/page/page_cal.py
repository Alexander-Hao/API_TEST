from selenium.webdriver.common.by import By
from cal_test.base.base import Base
from cal_test import page

class Page_cal(Base):
    #点击数字
    def page_click_num(self,num):
        for n in str(num):
            loc = By.ID,"simple{}".format(n)
            self.base_click(loc)

    #选择运算符号
    def page_click_sign(self):
        self.base_click(page.cal_plussign)

    #点击等号
    def page_click_equ(self):
        self.base_click(page.cal_equsign)

    #截图
    def page_get_screenshot(self):
        self.base_screenshot()

    #获得结果
    def page_get_equ(self):
        return self.base_get_value(page.cal_result)

    #整合方法
    def page_testPlus(self,a,b):
        self.page_click_num(a)
        self.page_click_sign()
        self.page_click_num(b)
        self.page_click_equ()
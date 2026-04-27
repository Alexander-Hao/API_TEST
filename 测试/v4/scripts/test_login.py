import unittest
from time import sleep
from parameterized import parameterized
from v4.base.get_driver import GetDriver
from v4.page import txt
from v4.page.page_log import PageLogin
from v4.tools.read_json import read_json

def get_data() :
    arrs = []
    for data in read_json("login.json").values():
        arrs.append((data.get("username"),
                    data.get("password"),
                    data.get("code"),
                    data.get("expect_result"),
                     data.get("type")))
    return arrs#注意：必须返回

class TestLogin(unittest.TestCase):
    driver = None

    @classmethod
    def setUpClass(cls):
        # 获取driver并初始化计算页面,注：这里一定要传driver
        cls.login = PageLogin(GetDriver().get_driver())

    @classmethod
    def tearDownClass(cls):
        GetDriver.qiut_driver()

    @parameterized.expand(get_data())
    def test_login(self,username,password,code,expect_result,type):
        self.login.page_login(username,password,code)
        # 获取文本
        mse = self.login.page_get_error_message()
        print(mse)
        #断言
        self.assertEqual(mse,expect_result)
        #确认异常按钮
        self.login.page_click_error_message()
        if type:
            #登录成功后进行断言并点击退出
            self.login.page_click_logout()
            #断言
            mse = self.login.page_get_error_message()
            print(mse)
            self.assertEqual(mse,txt)
            #确认alert框
            self.login.page_click_error_message()
            #截图
            self.login.page_get_screenshot()
            sleep(1)
        else:
            self.login.page_get_screenshot()
            sleep(1)
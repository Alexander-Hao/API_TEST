import unittest
from parameterized import parameterized
from cal_test.base.get_driver import GetDriver
from cal_test.page.page_cal import Page_cal

class TestCal(unittest.TestCase):
    driver = None
    @classmethod
    def setUpClass(cls):
        #获取driver并初始化计算页面,注：这里一定要传driver
        cls.cal = Page_cal(GetDriver().get_driver())

    @classmethod
    def tearDownClass(cls):
        GetDriver.qiut_driver()

    @parameterized.expand([(1,2,'3'),(11,22,'23')])
    def test_plus(self,a,b,sum):
        #调用page的整合方法
        self.cal.page_testPlus(a,b)
        #获得结果
        res = self.cal.page_get_equ()
        try:
            #断言
            self.assertEqual(sum,res)
        except:
            self.cal.page_get_screenshot()
            raise



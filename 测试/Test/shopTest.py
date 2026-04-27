import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


class shopTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(r"file:///C:/Users/13293/Desktop/testweb2/testweb1/src/web.html")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    def tearDown(self):
        sleep(2)
        self.driver.close()

    def test_web(self):
        #提交表单
        self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys("huang")
        self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys("12345")
        self.driver.find_element(By.CSS_SELECTOR, "#submit-btn").click()
        #获取提示框文本并关闭（这里不把提示框关了会报错）
        alert_text = self.driver.switch_to.alert.text
        print(alert_text)
        self.driver.switch_to.alert.accept()
        #测试成功
        self.assertEqual("表单提交成功！（模拟）", alert_text)
        #测试失败
        #self.assertEqual("表单提交成功！？？？？？？？（模拟）", alert_text)


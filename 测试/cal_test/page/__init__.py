from selenium.webdriver.common.by import By
"""以下为服务器url配置"""
cal_url = "http://cal.apple886.com/"
"""以下信息是计算器测试配置文件"""
#数字在页面层定位
#等号
cal_equsign = By.ID,"simpleEqual"
#加号
cal_plussign = By.ID,"simpleAdd"
#清除
cal_clear = By.ID,"simpleClearAllBtn"
#运算结果
cal_result = By.ID,"resultIpt"
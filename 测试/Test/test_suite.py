#导包
import unittest
from Test.test01 import test01,test02

#实例化 suite
suite = unittest.TestSuite()
#调用添加方法
# 类名("方法名")注意：方法名称使用双引号
suite.addTest(test01("test_add"))
suite.addTest(test02("test_des"))
#执行测试套件
runner = unittest.TextTestRunner()
runner.run(suite)

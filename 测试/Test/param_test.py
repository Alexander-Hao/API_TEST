import unittest
from parameterized import parameterized

# 参数化
class param(unittest.TestCase):
    #多组数据
    #data = [(1,2,3),(2,3,5)]
    #@parameterized.expand(data)
    #@parameterized.expand(["1","2","3"])#单个数据
    @parameterized.expand([(1, 2, 3), (2, 3, 5)])
    def test_add(self,num1,num2,result):
        self.assertEqual(num1+num2,result)

class test02(unittest.TestCase):
    def test_02(self):
        self.assertEqual("你好","你好")#前后是否相等
        self.assertIn("he1","hello")#后面的字符是否包含前面
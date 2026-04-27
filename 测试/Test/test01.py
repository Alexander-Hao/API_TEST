import unittest


def add(x,y):
    return x+y

class test01(unittest.TestCase):
    def test_add(self):
        result = add(1,2)
        print("结果是",result)
        self.assertEqual(result,3)


class test02(unittest.TestCase):
    def test_des(self):
        result = add(1,5)
        print("结果是",result)
        self.assertEqual(result,6)
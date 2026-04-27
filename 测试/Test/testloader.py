import unittest

suite = unittest.TestLoader().discover("./",pattern="testloader.py")
#等价于
#suite = unittest.DefaultTestLoader.discover("./",pattern="testloader.py")
unittest.TextTestRunner().run(suite)
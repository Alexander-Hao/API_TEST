from selenium.webdriver.common.by import By

"""以下内容为登录配置信息存放处"""
#登录链接(暂无)
url = "file:///C:/Users/13293/Desktop/testweb2/testweb1/src/web.html"
#用户名
login_username = By.ID,"username"
#密码
login_password = By.ID,"password"
#验证码
login_verify = By.ID,"code"
#登录按钮
login_button = By.CSS_SELECTOR,".login-btn"
#退出按钮
logout_button = By.CSS_SELECTOR,".logout-btn"
#退出显示文本
txt = "您已安全退出系统！"
# #获取异常信息
# login_error_mes = By.ID,"errorMsg"
# #点击确认异常信息
# login_error_button = By.CSS_SELECTOR,"#confirmBtn"

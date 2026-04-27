from v4 import page
from v4.base.base import Base

class PageLogin(Base):
    #输入用户名
    def page_input_username(self,username):
        self.base_input(page.login_username,username)

    # 输入密码
    def page_input_password(self,password):
        self.base_input(page.login_password,password)

    #输入验证码
    def page_input_verify_code(self,code):
        self.base_input(page.login_verify,code)

    #登录
    def page_click_login_bot(self):
        self.base_log_click(page.login_button)

    #获取异常信息
    def page_get_error_message(self):
        return self.base_get_txt()

    #点击确定异常信息框
    def page_click_error_message(self):
        self.base_click_alert()

    #截图
    def page_get_screenshot(self):
        self.base_get_screenshot()

    #点击退出按钮
    def page_click_logout(self):
        self.base_find_ele(page.logout_button).click()

    #组合业务
    def page_login(self,username,password,code):
        self.page_input_username(username)
        self.page_input_password(password)
        self.page_input_verify_code(code)
        self.page_click_login_bot()


from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

#设置驱动
driver = webdriver.Edge()
#driver = webdriver.Chrome()
driver.get(r'C:\Users\13293\Desktop\Webb\src\web.html')
#最大化屏幕
driver.maximize_window()
sleep(1)
#设置隐性显示
driver.implicitly_wait(6)

# #输入用户名
# driver.find_element(By.CSS_SELECTOR,'#username').send_keys('TaylorS')
# sleep(1)
# driver.find_element(By.CSS_SELECTOR,'#username').send_keys(Keys.BACKSPACE)
# sleep(1)
# #将用户名复制到邮箱并加上@edu.com
# driver.find_element(By.CSS_SELECTOR,'#username').send_keys(Keys.CONTROL,"a")
# driver.find_element(By.CSS_SELECTOR,'#username').send_keys(Keys.CONTROL,"c")
# driver.find_element(By.CSS_SELECTOR,'#email').send_keys(Keys.CONTROL,"v")
# sleep(3)

# #下拉框选择
# driver.find_element(By.CSS_SELECTOR, '[value="bachelor"]').click()
# sleep(3)

# #提示框
# driver.find_element(By.CSS_SELECTOR,'#openModal').click()
# #切换到提示框
# sleep(1)
# driver.switch_to.alert.accept()

# #用JS控制滚动条(""里面，前面代表水平向右移动值，后面代表水平向下移动值)
# js = "window.scrollTo(0, document.body.scrollHeight)"
# driver.execute_script(js)#该方法用来实现js语句

# #切换frame表单(先在主表单输入用户名，再切入iframe输入，最后退出iframe在主表单输入邮箱)
# driver.find_element(By.CSS_SELECTOR, '#username').send_keys('hahaha')
# sleep(1)
# #切iframe
# driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR, 'iframe'))
# driver.find_element(By.CSS_SELECTOR, '#iframe-username').send_keys('hahaha')
# sleep(1)
# #切主表单
# driver.switch_to.default_content()
# driver.find_element(By.CSS_SELECTOR,'#email').send_keys('hahaha@qq.com')

# #获取当前窗口句柄->>目的：判断只要不是当前主窗口句柄，就一定是新开的窗口句柄
# current_handle = driver.current_window_handle
# print("当前主窗口句柄为:", current_handle)
# # 点击注册baidu网页
# driver.find_element(By.CSS_SELECTOR,'.text-primary').click()
# sleep(2)
# # 获取所有窗口句柄
# handles = driver.window_handles
# #判断不是主窗口句柄
# for h in handles:
#     if h!= current_handle:
# # 切换
#         driver.switch_to.window(h)
# ## 填写注册A***
# # 用户名
# driver.find_element_by_css_selector("userA").send_keys("admin")
# # 密码
# driver.find_element_by_css_selector("passwordA").send_keys("admin")

# #截图并保存到photo目录下
# driver.find_element(By.CSS_SELECTOR,'#username').send_keys('Alexander')
# driver.get_screenshot_as_file("./photo/p02.png")

sleep(3)
driver.quit()
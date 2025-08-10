from selenium import webdriver
import allure
from selenium.webdriver.common.by import By
from datetime import datetime

@allure.feature("用户登录模块")
class TestUserLogin:
    @allure.title("用户登录场景")
    @allure.story("testcase1")
    def test_web_usr_login(self):
        with allure.step("创建浏览器,打开网址"):
            driver=webdriver.Chrome()
            driver.get("http://10.1.2.14:8080/#/login")
            driver.implicitly_wait(10)
        with allure.step("清空并输入账号"):
            driver.find_element(By.XPATH,'//*[@id="username"]').clear()
            driver.find_element(By.XPATH,'//*[@id="username"]').send_keys("admin")
        with allure.step("清空并输入密码"):
            driver.find_element(By.XPATH,'//*[@id="password"]').clear()
            driver.find_element(By.XPATH,'//*[@id="password"]').send_keys("123456")
        with allure.step("点击登录按钮"):
            driver.find_element(By.XPATH,'//*[@id="loginbutton"]').click()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),datetime.now().strftime("%Y-%m-%d %H:%M:%S"),allure.attachment_type.PNG)
            res=driver.find_element(By.XPATH,'//*[@id="breadcrumb-container"]/span/span/span[1]/span').text
            assert res=="首页"
            driver.close()
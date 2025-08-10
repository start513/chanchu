from time import sleep
import pytest
from selenium import webdriver
import allure
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from datetime import datetime


@allure.feature("商品新增模块")
class TestGoodsAdd:
    @pytest.mark.parametrize("path",[(r"C:\Users\ks\Pictures\eight.png"),(r"C:\Users\ks\Pictures\six.jpg")])
    @allure.title("商品新增场景")
    @allure.story("testcase5")
    def test_web_goods_add(self,path):
        with allure.step("创建浏览器,打开网址"):
            driver=webdriver.Chrome()
            driver.get("http://10.1.2.14:8080/#/login")
            driver.maximize_window()
            driver.implicitly_wait(10)
        with allure.step("清空并输入账号"):
            driver.find_element(By.XPATH,'//*[@id="username"]').clear()
            driver.find_element(By.XPATH,'//*[@id="username"]').send_keys("admin")
        with allure.step("清空并输入密码"):
            driver.find_element(By.XPATH,'//*[@id="password"]').clear()
            driver.find_element(By.XPATH,'//*[@id="password"]').send_keys("123456")
        with allure.step("点击登录按钮"):
            driver.find_element(By.XPATH,'//*[@id="loginbutton"]').click()
        with allure.step("打开商品管理"):
            driver.get("http://10.1.2.14:8080/#/shop/goods")
        with allure.step("点击新增"):
            driver.find_element(By.XPATH,'//*[@id="pane-first"]/div/div[1]/div[4]/button[1]').click()
        with allure.step("输入商品名称"):
            driver.find_element(By.XPATH,'//form/div[1]/div[1]/div/div/div[1]/input').send_keys("t9")
        with allure.step("选择商品分类"):
            driver.find_element(By.XPATH,'//section/div[1]/div/div/form/div[1]/div[2]/div/div/div/div/input').click()
            sleep(5)
            driver.find_element(By.XPATH,'/html/body/div[3]/div[1]/div[1]/ul/li[2]').click()
        with allure.step("输入关键字"):
            driver.find_element(By.XPATH,'//form/div[1]/div[3]/div/div/div/input').send_keys("t9")

        with allure.step("输入单位"):
            driver.find_element(By.XPATH,'//section/div[1]/div/div/form/div[1]/div[4]/div/div/div[1]/input').send_keys("t9")
        with allure.step("选择商品封面图"):
            driver.find_element(By.XPATH,'//form/div[1]/div[6]/div/div/div/div[1]').click()
            sleep(1)
            driver.find_element(By.XPATH,'//main/div/div[1]/div/div/div[2]/div/div/input').send_keys(path)
            sleep(1)
            el=driver.find_element(By.XPATH,'//section/main/div/div[2]/div/div[1]/div/div[1]/div/div/div[2]/label')
            el.click()
            driver.find_element(By.XPATH,'//section/main/div/div[2]/div/div[1]/div/div[1]/div/div/div[2]/label').send_keys(Keys.PAGE_DOWN)
            sleep(1)

            driver.find_elements(By.CSS_SELECTOR,".el-button--primary")[4].click()
        with allure.step("选择商品轮播图"):
            driver.find_element(By.XPATH,'//form/div[1]/div[7]/div/div/div/div[1]').click()
            driver.find_element(By.XPATH,'//label[@class="el-checkbox material-name"]').click()
            sleep(1)
            driver.find_element(By.XPATH,'//label[@class="el-checkbox material-name"]').send_keys(Keys.PAGE_DOWN)

            sleep(1)

            driver.find_elements(By.XPATH,'//button[@class="el-button el-button--primary el-button--small"]')[4].click()

        with allure.step("输入库存"):
            driver.find_element(By.XPATH,'//table/tbody/tr/td[5]/div/div/input').clear()
            driver.find_element(By.XPATH,'//table/tbody/tr/td[5]/div/div/input').send_keys("4")

        with allure.step("选择运费模板"):
            driver.find_element(By.XPATH,'//form/div[1]/div[11]/div/div/div/div/div[1]/span').click()
            driver.find_elements(By.XPATH,'//li[@class="el-select-dropdown__item"]')[3].click()
            driver.execute_script("window.scrollBy(0, 450);")
            sleep(5)
        with allure.step("输入商品详情"):
            frame=driver.find_element(By.XPATH,'//*[@id="ueditor_0"]')
            driver.switch_to.frame(frame)
            driver.find_element(By.XPATH,'/html/body/p').send_keys("66666")
            driver.switch_to.default_content()
            driver.execute_script("window.scrollBy(0, 450);")
            sleep(3)
        with allure.step("点击确认"):
            driver.find_element(By.XPATH,'//section/div[1]/div/div/form/div[4]/div/button').click()
        with allure.step("断言结果"):
            allure.attach(driver.get_screenshot_as_png(),datetime.now().strftime("%Y-%m-%d %H:%M:%S"),allure.attachment_type.PNG)
            res=driver.find_element(By.XPATH,'/html/body/div[3]/p').text
            assert "操作成功" in res
            driver.close()
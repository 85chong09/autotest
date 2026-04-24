import pytest
import allure

class TestUi:
    @allure.feature("UI 测试")
    @allure.story("登录功能")
    @pytest.mark.ui
    @pytest.mark.smoke
    @pytest.mark.high
    def test_login(self, ui_driver):
        with allure.step("访问登录页面"):
            ui_driver.goto("https://www.saucedemo.com/")
        
        with allure.step("输入用户名和密码"):
            ui_driver.fill("#user-name", "standard_user")
            ui_driver.fill("#password", "secret_sauce")
        
        with allure.step("点击登录按钮"):
            ui_driver.click("#login-button")
        
        with allure.step("验证登录成功"):
            assert "inventory.html" in ui_driver.url
    
    @allure.feature("UI 测试")
    @allure.story("商品排序和购物车操作")
    @pytest.mark.ui
    @pytest.mark.regression
    @pytest.mark.high
    def test_product_sort_and_cart(self, ui_driver):
        # 登录
        ui_driver.goto("https://www.saucedemo.com/")
        ui_driver.fill("#user-name", "standard_user")
        ui_driver.fill("#password", "secret_sauce")
        ui_driver.click("#login-button")
        
        # 等待页面加载完成
        ui_driver.locator(".inventory_container").wait_for()
        
        with allure.step("按价格从低到高排序"):
            # 使用Page对象的select_option方法
            ui_driver.select_option(".product_sort_container", "lohi")
        
        # 等待排序完成
        ui_driver.locator(".inventory_item").first.wait_for()
        
        with allure.step("添加前2个商品到购物车"):
            add_buttons = ui_driver.locator(".btn_inventory")
            add_buttons.nth(0).click()
            add_buttons.nth(1).click()
        
        with allure.step("进入购物车"):
            ui_driver.click(".shopping_cart_link")
            ui_driver.locator(".cart_list").wait_for()
            assert "cart.html" in ui_driver.url
        
        with allure.step("清空购物车"):
            # 循环点击remove按钮，直到没有按钮为止
            while True:
                remove_button = ui_driver.locator(".cart_button").first
                try:
                    remove_button.wait_for(timeout=5000)
                    remove_button.click()
                except:
                    break
        
        with allure.step("退出登录"):
            ui_driver.click(".bm-burger-button")
            ui_driver.locator("#logout_sidebar_link").wait_for()
            ui_driver.click("#logout_sidebar_link")
            ui_driver.locator("#login-button").wait_for()
            assert ui_driver.url == "https://www.saucedemo.com/"

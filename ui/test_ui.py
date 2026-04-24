import pytest
import allure
import yaml
import os
from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage
from ui.pages.cart_page import CartPage

# 加载测试数据
test_data_path = os.path.join(os.path.dirname(__file__), 'testdata', 'login_data.yaml')
with open(test_data_path, 'r', encoding='utf-8') as f:
    test_data = yaml.safe_load(f)

class TestUi:
    @allure.feature("UI 测试")
    @allure.story("登录功能")
    @pytest.mark.ui
    @pytest.mark.smoke
    @pytest.mark.high
    @pytest.mark.parametrize("credentials", test_data['login_credentials'])
    def test_login(self, ui_driver, credentials):
        login_page = LoginPage(ui_driver)
        
        with allure.step("访问登录页面"):
            login_page.goto()
        
        with allure.step(f"输入用户名和密码: {credentials['username']}"):
            login_page.login(credentials['username'], credentials['password'])
        
        with allure.step("验证登录成功"):
            if credentials['username'] == 'locked_out_user':
                # 锁定用户应该登录失败，显示错误消息
                error_message = ui_driver.locator(".error-message-container.error").text_content()
                assert "Epic sadface: Sorry, this user has been locked out." in error_message
            else:
                # 其他用户应该登录成功
                assert login_page.is_logged_in()
    
    @allure.feature("UI 测试")
    @allure.story("商品排序和购物车操作")
    @pytest.mark.ui
    @pytest.mark.regression
    @pytest.mark.high
    def test_product_sort_and_cart(self, ui_driver):
        # 登录
        login_page = LoginPage(ui_driver)
        login_page.goto()
        login_page.login("standard_user", "secret_sauce")
        
        # 商品页面操作
        inventory_page = InventoryPage(ui_driver)
        with allure.step("等待商品页面加载完成"):
            inventory_page.wait_for_page_load()
        
        with allure.step("按价格从低到高排序"):
            inventory_page.sort_by_price_low_to_high()
        
        with allure.step("添加前2个商品到购物车"):
            inventory_page.add_first_two_products_to_cart()
        
        with allure.step("进入购物车"):
            assert inventory_page.go_to_cart()
        
        # 购物车页面操作
        cart_page = CartPage(ui_driver)
        with allure.step("等待购物车页面加载完成"):
            cart_page.wait_for_page_load()
        
        with allure.step("清空购物车"):
            cart_page.clear_cart()
        
        with allure.step("退出登录"):
            assert cart_page.logout()

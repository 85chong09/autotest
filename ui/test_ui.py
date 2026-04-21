import pytest
import allure
from common.config import config_manager

class TestUi:
    @allure.feature("UI 测试")
    @allure.story("访问首页")
    @pytest.mark.ui
    @pytest.mark.smoke
    @pytest.mark.high
    def test_homepage(self, ui_driver):
        url = config_manager.get_ui_url()
        ui_driver.goto(url)
        assert ui_driver.title == "Example Domain"
    
    @allure.feature("UI 测试")
    @allure.story("验证页面内容")
    @pytest.mark.ui
    @pytest.mark.regression
    @pytest.mark.medium
    def test_page_content(self, ui_driver):
        url = config_manager.get_ui_url()
        ui_driver.goto(url)
        heading = ui_driver.text_content("h1")
        assert heading == "Example Domain"
        paragraph = ui_driver.text_content("p")
        assert "This domain is for use in illustrative examples in documents" in paragraph
    
    @allure.feature("UI 测试")
    @allure.story("点击链接")
    @pytest.mark.ui
    @pytest.mark.regression
    @pytest.mark.low
    def test_click_link(self, ui_driver):
        url = config_manager.get_ui_url()
        ui_driver.goto(url)
        link = ui_driver.locator("a")
        link.click()
        assert "iana.org" in ui_driver.url

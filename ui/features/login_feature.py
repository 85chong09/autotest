import allure
from ui.pages.login_page import LoginPage
from common.logger import logger
from common.decorators import log_function

class LoginFeature:
    """登录功能封装"""
    
    def __init__(self, page):
        self.page = page
        self.login_page = LoginPage(page)
    
    @log_function
    @allure.feature("登录功能")
    @allure.story("访问登录页面")
    def goto_login_page(self):
        """访问登录页面"""
        logger.info("访问登录页面")
        self.login_page.goto()
    
    @log_function
    @allure.feature("登录功能")
    @allure.story("用户登录")
    def login(self, username, password):
        """用户登录"""
        logger.info(f"用户登录: {username}")
        self.login_page.login(username, password)
    
    @log_function
    @allure.feature("登录功能")
    @allure.story("验证登录状态")
    def is_logged_in(self):
        """验证是否登录成功"""
        result = self.login_page.is_logged_in()
        logger.info(f"登录状态验证: {result}")
        return result
    
    @log_function
    @allure.feature("登录功能")
    @allure.story("完整登录流程")
    def complete_login(self, username, password):
        """完整登录流程"""
        with allure.step("访问登录页面"):
            self.goto_login_page()
        
        with allure.step(f"输入用户名和密码: {username}"):
            self.login(username, password)
        
        with allure.step("验证登录成功"):
            return self.is_logged_in()

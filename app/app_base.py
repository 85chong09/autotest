import allure
from appium import webdriver
from airtest.core.api import *
from common.config import config_manager
from common.logger import logger
from common.decorators import log_function
import os
from datetime import datetime

class AppBase:
    def __init__(self):
        self.driver = None
        self.app_config = config_manager.get_app_config()
        self.timeout = self.app_config.get('timeout', 60)
        self.capabilities = self.app_config.get('capabilities', {})
        self.screenshot_path = config_manager.get_ui_config().get('screenshot_path', './reports/screenshots')
        os.makedirs(self.screenshot_path, exist_ok=True)
    
    @log_function
    def setup_appium(self):
        with allure.step("启动 Appium 驱动"):
            self.driver = webdriver.Remote(
                command_executor='http://localhost:4723/wd/hub',
                desired_capabilities=self.capabilities
            )
            self.driver.implicitly_wait(self.timeout)
            return self.driver
    
    @log_function
    def setup_airtest(self):
        with allure.step("启动 Airtest"):
            auto_setup(__file__)
            return True
    
    @log_function
    def teardown(self):
        if self.driver:
            self.driver.quit()
    
    @log_function
    def click(self, locator):
        with allure.step(f"点击元素: {locator}"):
            if self.driver:
                self.driver.find_element(*locator).click()
            else:
                touch(locator)
    
    @log_function
    def fill(self, locator, text):
        with allure.step(f"输入文本: {text} 到 {locator}"):
            if self.driver:
                self.driver.find_element(*locator).send_keys(text)
            else:
                text(locator, text)
    
    @log_function
    def screenshot(self, name=None):
        screenshot_name = name or f"app_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        screenshot_file = os.path.join(self.screenshot_path, screenshot_name)
        if self.driver:
            self.driver.save_screenshot(screenshot_file)
        else:
            snapshot(screenshot_file)
        allure.attach.file(screenshot_file, name="APP 截图", attachment_type=allure.attachment_type.PNG)
        logger.info(f"APP 截图保存到: {screenshot_file}")
        return screenshot_file

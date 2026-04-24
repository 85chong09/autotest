import allure
from playwright.sync_api import sync_playwright
from common.config import config_manager
from common.logger import logger
from common.decorators import log_function
import os
from datetime import datetime

class UiBase:
    def __init__(self):
        self.browser = None
        self.context = None
        self.page = None
        self.timeout = config_manager.get_ui_config().get('timeout', 60)
        self.screenshot_path = config_manager.get_ui_config().get('screenshot_path', './reports/screenshots')
        os.makedirs(self.screenshot_path, exist_ok=True)
    
    @log_function
    def setup(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=False)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        self.page.set_default_timeout(self.timeout * 1000)
        return self.page
    
    @log_function
    def teardown(self):
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if hasattr(self, 'playwright'):
            self.playwright.stop()
    
    @log_function
    def goto(self, url):
        with allure.step(f"访问页面: {url}"):
            self.page.goto(url)
    
    @log_function
    def click(self, selector):
        with allure.step(f"点击元素: {selector}"):
            self.page.click(selector)
    
    @log_function
    def fill(self, selector, text):
        with allure.step(f"输入文本: {text} 到 {selector}"):
            self.page.fill(selector, text)
    
    @log_function
    def get_text(self, selector):
        with allure.step(f"获取元素文本: {selector}"):
            text = self.page.text_content(selector)
            allure.attach(text, name="元素文本", attachment_type=allure.attachment_type.TEXT)
            return text
    
    @log_function
    def screenshot(self, name=None):
        if name and not name.endswith('.png'):
            screenshot_name = f"{name}.png"
        else:
            screenshot_name = name or f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        screenshot_file = os.path.join(self.screenshot_path, screenshot_name)
        self.page.screenshot(path=screenshot_file)
        allure.attach.file(screenshot_file, name="截图", attachment_type=allure.attachment_type.PNG)
        logger.info(f"截图保存到: {screenshot_file}")
        return screenshot_file
    
    @log_function
    def select_option(self, selector, value):
        with allure.step(f"选择选项: {value} 到 {selector}"):
            self.page.select_option(selector, value)
    
    @log_function
    def locator(self, selector):
        with allure.step(f"定位元素: {selector}"):
            return self.page.locator(selector)
    
    @log_function
    def text_content(self, selector):
        with allure.step(f"获取元素文本: {selector}"):
            return self.page.text_content(selector)
    
    @property
    def url(self):
        return self.page.url

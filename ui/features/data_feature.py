import allure
import yaml
import os
from common.logger import logger
from common.decorators import log_function

class DataFeature:
    """数据加载功能封装"""
    
    def __init__(self):
        self.test_data = {}
    
    @log_function
    @allure.feature("数据加载")
    @allure.story("加载登录数据")
    def load_login_data(self):
        """加载登录测试数据"""
        logger.info("加载登录测试数据")
        test_data_path = os.path.join(os.path.dirname(__file__), '..', 'testdata', 'login_data.yaml')
        with open(test_data_path, 'r', encoding='utf-8') as f:
            self.test_data['login_credentials'] = yaml.safe_load(f)['login_credentials']
        logger.info(f"登录数据加载完成，共 {len(self.test_data['login_credentials'])} 条")
        return self.test_data['login_credentials']
    
    @log_function
    @allure.feature("数据加载")
    @allure.story("获取登录数据")
    def get_login_data(self):
        """获取登录测试数据"""
        if 'login_credentials' not in self.test_data:
            return self.load_login_data()
        return self.test_data['login_credentials']
    
    @log_function
    @allure.feature("数据加载")
    @allure.story("加载所有测试数据")
    def load_all_data(self):
        """加载所有测试数据"""
        logger.info("加载所有测试数据")
        self.load_login_data()
        logger.info("所有测试数据加载完成")
        return self.test_data

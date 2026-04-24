import requests
import allure
from common.config import config_manager
from common.logger import logger
from common.decorators import log_function, retry

class ApiBase:
    def __init__(self, base_url=None):
        self.base_url = base_url or config_manager.get_base_url()
        self.timeout = config_manager.get_api_config().get('timeout', 30)
        self.session = requests.Session()
    
    @log_function
    @retry(max_retries=3, delay=1)
    def get(self, endpoint, params=None, headers=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"GET 请求: {url}"):
            allure.attach(str(params), name="请求参数", attachment_type=allure.attachment_type.JSON)
            response = self.session.get(url, params=params, headers=headers, timeout=self.timeout, **kwargs)
            self._log_response(response)
            return response
    
    @log_function
    @retry(max_retries=3, delay=1)
    def post(self, endpoint, data=None, json=None, headers=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"POST 请求: {url}"):
            allure.attach(str(data or json), name="请求数据", attachment_type=allure.attachment_type.JSON)
            response = self.session.post(url, data=data, json=json, headers=headers, timeout=self.timeout, **kwargs)
            self._log_response(response)
            return response
    
    @log_function
    @retry(max_retries=3, delay=1)
    def put(self, endpoint, data=None, json=None, headers=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"PUT 请求: {url}"):
            allure.attach(str(data or json), name="请求数据", attachment_type=allure.attachment_type.JSON)
            response = self.session.put(url, data=data, json=json, headers=headers, timeout=self.timeout, **kwargs)
            self._log_response(response)
            return response
    
    @log_function
    @retry(max_retries=3, delay=1)
    def delete(self, endpoint, headers=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        with allure.step(f"DELETE 请求: {url}"):
            response = self.session.delete(url, headers=headers, timeout=self.timeout, **kwargs)
            self._log_response(response)
            return response
    
    def _log_response(self, response):
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应内容: {response.text}")
        allure.attach(str(response.status_code), name="响应状态码", attachment_type=allure.attachment_type.TEXT)
        allure.attach(response.text, name="响应内容", attachment_type=allure.attachment_type.JSON)

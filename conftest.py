import pytest
import allure
from common.config import config_manager
from common.logger import logger
import os

@pytest.fixture(scope="session")
def env():
    return config_manager.get_env()

@pytest.fixture(scope="session")
def base_url():
    return config_manager.get_base_url()

@pytest.fixture(scope="session")
def ui_url():
    return config_manager.get_ui_url()

@pytest.fixture(scope="function")
def logger_fixture():
    return logger

@pytest.fixture(scope="function")
def screenshot_dir():
    dir_path = config_manager.get_ui_config().get('screenshot_path', './reports/screenshots')
    os.makedirs(dir_path, exist_ok=True)
    return dir_path

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        logger.error(f"测试用例 {item.name} 执行失败")

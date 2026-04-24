import pytest
import allure
from common.config import config_manager
from common.logger import logger
from common.report_utils import ReportUtils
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

@pytest.fixture(scope="session")
def report_utils():
    base_path = os.path.dirname(os.path.abspath(__file__))
    return ReportUtils(base_path)

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        logger.error(f"测试用例 {item.name} 执行失败")

@pytest.hookimpl(tryfirst=True)
def pytest_sessionstart(session):
    logger.info("开始测试会话")

@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    logger.info("测试会话结束")
    # 生成Allure报告
    base_path = os.path.dirname(os.path.abspath(__file__))
    report_utils = ReportUtils(base_path)
    try:
        report_utils.generate_allure_report()
        logger.info("Allure报告生成成功")
        # 备份报告
        backup_dir = report_utils.backup_report()
        logger.info(f"报告备份成功: {backup_dir}")
        # 清理旧报告
        report_utils.clean_old_reports()
        logger.info("旧报告清理完成")
    except Exception as e:
        logger.error(f"报告处理失败: {str(e)}")

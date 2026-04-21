import pytest
import allure
from app.app_base import AppBase

@pytest.fixture(scope="function")
def app_driver():
    app = AppBase()
    try:
        driver = app.setup_appium()
        yield driver
    except Exception as e:
        # 如果 Appium 启动失败，尝试使用 Airtest
        app.setup_airtest()
        yield True
    finally:
        app.teardown()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        if hasattr(item, 'fixturenames') and 'app_driver' in item.fixturenames:
            app = AppBase()
            app.screenshot(f"app_failed_{item.name}")

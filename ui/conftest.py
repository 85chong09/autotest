import pytest
import allure
from ui.ui_base import UiBase

@pytest.fixture(scope="function")
def ui_driver():
    ui = UiBase()
    page = ui.setup()
    yield page
    ui.teardown()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        if hasattr(item, 'fixturenames') and 'ui_driver' in item.fixturenames:
            ui = UiBase()
            ui.page = item.funcargs['ui_driver']
            ui.screenshot(f"failed_{item.name}")

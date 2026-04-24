@echo off
::使用pytest生成allure报告
pytest --alluredir=reports/allure-results
::使用allure命令行工具生成并打开HTML报告
allure serve reports/allure-results
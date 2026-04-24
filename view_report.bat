@echo off
::当前目录
set filepath=%cd%
set reportpath=%filepath%\reports\allure-html
set allurepath=%filepath%\allure\bin
::进入目录并执行allure命令
cd %allurepath%
allure open %reportpath%
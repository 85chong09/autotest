@echo off
setlocal enabledelayedexpansion

echo === 生成并打开单文件 Allure 报告 ===
echo.

:: 检查 allure-results 目录是否存在
if not exist "%~dp0allure-results" (
    echo 错误: allure-results 目录不存在
    echo 请先运行测试生成测试结果
    pause
    exit /b 1
)

:: 生成单文件报告
echo 正在生成单文件报告...
allure generate allure-results -o allure-report --clean --single-file

if %ERRORLEVEL% neq 0 (
    echo 错误: 报告生成失败
    pause
    exit /b 1
)

echo 报告生成成功!
echo.

:: 查找Chrome路径
set "chrome_path="
for /f "tokens=2*" %%A in ('reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe" /ve 2^>nul') do (
    if "%%A"=="REG_SZ" (
        set "chrome_path=%%B"
    )
)

:: 查找Edge路径
set "edge_path="
for /f "tokens=2*" %%A in ('reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe" /ve 2^>nul') do (
    if "%%A"=="REG_SZ" (
        set "edge_path=%%B"
    )
)

:: 确定使用的浏览器
if defined chrome_path (
    echo 使用 Chrome 浏览器打开报告
    "%chrome_path%" --disable-web-security --user-data-dir="%~dp0tmp" "%~dp0allure-report\index.html"
) else if defined edge_path (
    echo 使用 Edge 浏览器打开报告
    "%edge_path%" --disable-web-security --user-data-dir="%~dp0tmp" "%~dp0allure-report\index.html"
) else (
    echo 未找到 Chrome 或 Edge 浏览器
    echo 请手动打开: %~dp0allure-report\index.html
    pause
)

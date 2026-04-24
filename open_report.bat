@echo off
setlocal enabledelayedexpansion

echo ============================================
echo 双击打开 Allure 报告
echo ============================================
echo.

set "SCRIPT_DIR=%~dp0"

set "REPORT_DIR=%SCRIPT_DIR%allure-report"
set "REPORT_INDEX=%REPORT_DIR%\index.html"

set "REPORT_DIR2=%SCRIPT_DIR%reports\allure-html"
set "REPORT_INDEX2=%REPORT_DIR2%\index.html"

if exist "%REPORT_INDEX%" (
    set "USE_REPORT_INDEX=%REPORT_INDEX%"
) else if exist "%REPORT_INDEX2%" (
    set "USE_REPORT_INDEX=%REPORT_INDEX2%"
) else (
    echo [错误] 未找到报告文件
    echo.
    echo 请确保以下任一目录存在并包含 index.html:
    echo   - allure-report\index.html
    echo   - reports\allure-html\index.html
    echo.
    pause
    exit /b 1
)

echo [信息] 报告文件: !USE_REPORT_INDEX!
echo.

set "chrome_path="

echo [信息] 正在查找 Chrome 浏览器...
for /f "tokens=2*" %%A in ('reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe" /ve 2^>nul') do (
    if "%%A"=="REG_SZ" (
        set "chrome_path=%%B"
    )
)

if not defined chrome_path (
    for /f "tokens=2*" %%A in ('reg query "HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe" /ve 2^>nul') do (
        if "%%A"=="REG_SZ" (
            set "chrome_path=%%B"
        )
    )
)

if not defined chrome_path (
    echo [警告] 未找到 Chrome 浏览器
    echo.
    echo 提示: 请使用以下方式打开报告:
    echo   python view_allure_report.py
    echo.
    pause
    exit /b 1
)

echo [信息] 找到 Chrome: !chrome_path!
echo.
echo [信息] 正在打开报告 (禁用安全模式)...
echo.

"!chrome_path!" --disable-web-security --user-data-dir="%SCRIPT_DIR%tmp" "!USE_REPORT_INDEX!"

echo [信息] 报告已打开
echo.
echo 注意: --disable-web-security 模式会禁用浏览器安全策略
echo       仅用于本地查看测试报告
echo.
pause

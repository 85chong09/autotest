@echo off
REM Allure Report Viewer (No dependencies)
REM This script opens the Allure report directly in browser

set "REPORT_DIR=D:\apiframework\allure_sigle\allure_html"

echo === Allure Report Viewer ===
echo Checking report files...

REM Check if report directory exists
if not exist "%REPORT_DIR%" (
    echo ERROR: Report directory not found: %REPORT_DIR%
    echo Please ensure Allure report is generated in allure_html directory
    pause
    exit /b 1
)

REM Check if index.html exists
if not exist "%REPORT_DIR%\index.html" (
    echo ERROR: Report file not found: %REPORT_DIR%\index.html
    echo Please ensure Allure report is generated correctly
    pause
    exit /b 1
)

echo Opening Allure report...

REM Open the HTML file directly
start "Allure Report" "%REPORT_DIR%\index.html"

echo Allure report opened!
echo Note: Directly opening HTML file may have limited functionality due to browser security restrictions.
echo For full functionality, use HTTP server method.

echo.
echo Press any key to exit...
pause >nul
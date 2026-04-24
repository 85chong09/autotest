@echo off
setlocal enabledelayedexpansion

echo ============================================
echo Allure 报告查看工具
echo ============================================
echo.

:: 检查 Python 是否可用
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [错误] 未找到 Python，请先安装 Python 并添加到 PATH
    pause
    exit /b 1
)

echo [信息] Python 已安装
echo.

:: 获取脚本所在目录
set "SCRIPT_DIR=%~dp0"
cd /d "%SCRIPT_DIR%"

:: 检查是否有 view_allure_report.py
if exist "%SCRIPT_DIR%view_allure_report.py" (
    echo [信息] 正在启动报告查看器...
    echo.
    python "%SCRIPT_DIR%view_allure_report.py"
) else (
    echo [错误] 未找到 view_allure_report.py
    pause
    exit /b 1
)

pause

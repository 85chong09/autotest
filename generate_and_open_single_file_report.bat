@echo off
setlocal enabledelayedexpansion

echo ============================================
echo 生成并打开单文件 Allure 报告
echo ============================================
echo.

set "SCRIPT_DIR=%~dp0"

set "RESULTS_DIR=%SCRIPT_DIR%reports\allure-results"
set "LEGACY_RESULTS_DIR=%SCRIPT_DIR%allure-results"

set "REPORT_DIR=%SCRIPT_DIR%reports\allure-html"
set "LEGACY_REPORT_DIR=%SCRIPT_DIR%allure-report"

set "LOCAL_ALLURE=%SCRIPT_DIR%tools\allure\bin\allure.bat"

if exist "%RESULTS_DIR%" (
    set "USE_RESULTS_DIR=%RESULTS_DIR%"
) else if exist "%LEGACY_RESULTS_DIR%" (
    set "USE_RESULTS_DIR=%LEGACY_RESULTS_DIR%"
) else (
    echo [错误] 未找到测试结果目录
    echo.
    echo [提示] 请先运行测试生成测试结果:
    echo   pytest --alluredir=reports/allure-results
    echo.
    pause
    exit /b 1
)

echo [信息] 测试结果目录: !USE_RESULTS_DIR!
echo.

set "ALLURE_CMD="

echo [信息] 检查 Allure 命令行工具...
echo.

if exist "%LOCAL_ALLURE%" (
    echo [信息] 找到本地 Allure: %LOCAL_ALLURE%
    echo [信息] 检查 Java 环境...
    
    java -version >nul 2>&1
    if %ERRORLEVEL% equ 0 (
        echo [信息] Java 已安装
        set "ALLURE_CMD=%LOCAL_ALLURE%"
    ) else (
        echo [警告] Java 未安装或未在 PATH 中
        echo.
    )
)

if not defined ALLURE_CMD (
    allure --version >nul 2>&1
    if %ERRORLEVEL% equ 0 (
        echo [信息] 找到系统 Allure 命令
        set "ALLURE_CMD=allure"
    )
)

if not defined ALLURE_CMD (
    echo ============================================
    echo 错误: 无法生成 Allure 报告
    echo ============================================
    echo.
    echo [原因] 缺少以下条件之一:
    echo   1. Java 环境（JRE 8+）
    echo   2. Allure Commandline 工具
    echo.
    echo [当前状态]
    echo   - 本地 Allure: %LOCAL_ALLURE%
    echo   - Java: 未安装或未配置
    echo   - 系统 Allure: 未安装或未配置
    echo.
    echo [解决方案]
    echo.
    echo 方案 1: 安装 Java（推荐）
    echo   - 下载地址: https://adoptium.net/
    echo   - 安装后重启命令行
    echo   - 然后重新运行此脚本
    echo.
    echo 方案 2: 安装 Allure 到系统 PATH
    echo   - 下载: https://github.com/allure-framework/allure2/releases
    echo   - 解压并配置环境变量
    echo.
    echo 方案 3: 使用 HTTP 服务器查看现有报告
    echo   - 如果已有 allure-report 目录
    echo   - 运行: python view_allure_report.py
    echo.
    echo 方案 4: 使用在线 Allure 查看器
    echo   - 上传测试结果目录到在线查看器
    echo   - 测试结果位置: !USE_RESULTS_DIR!
    echo.
    echo ============================================
    echo [测试结果已保存]
    echo !USE_RESULTS_DIR!
    echo ============================================
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================
echo 正在生成 Allure 报告
echo ============================================
echo.

if exist "%REPORT_DIR%" (
    set "USE_REPORT_DIR=%REPORT_DIR%"
) else (
    set "USE_REPORT_DIR=%LEGACY_REPORT_DIR%"
)

echo [信息] 执行命令: !ALLURE_CMD! generate !USE_RESULTS_DIR! -o !USE_REPORT_DIR! --clean --single-file
echo.

cd /d "%SCRIPT_DIR%"
"!ALLURE_CMD!" generate "!USE_RESULTS_DIR!" -o "!USE_REPORT_DIR!" --clean --single-file

if %ERRORLEVEL% neq 0 (
    echo.
    echo [错误] 报告生成失败
    echo.
    echo [提示] 尝试不使用 --single-file 参数:
    echo   !ALLURE_CMD! generate !USE_RESULTS_DIR! -o !USE_REPORT_DIR! --clean
    echo.
    pause
    exit /b 1
)

echo.
echo [信息] 报告生成成功!
echo [信息] 报告目录: !USE_REPORT_DIR!
echo.

set "REPORT_INDEX=!USE_REPORT_DIR!\index.html"

if not exist "%REPORT_INDEX%" (
    echo [错误] 报告文件不存在: %REPORT_INDEX%
    echo.
    pause
    exit /b 1
)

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

set "edge_path="
echo [信息] 正在查找 Edge 浏览器...
for /f "tokens=2*" %%A in ('reg query "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe" /ve 2^>nul') do (
    if "%%A"=="REG_SZ" (
        set "edge_path=%%B"
    )
)

if not defined edge_path (
    for /f "tokens=2*" %%A in ('reg query "HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe" /ve 2^>nul') do (
        if "%%A"=="REG_SZ" (
            set "edge_path=%%B"
        )
    )
)

echo.

if defined chrome_path (
    echo [信息] 找到 Chrome 浏览器: !chrome_path!
    echo [信息] 使用 Chrome 浏览器打开报告...
    echo.
    "!chrome_path!" --disable-web-security --user-data-dir="%SCRIPT_DIR%tmp" "%REPORT_INDEX%"
) else if defined edge_path (
    echo [信息] 找到 Edge 浏览器: !edge_path!
    echo [信息] 使用 Edge 浏览器打开报告...
    echo.
    "!edge_path!" --disable-web-security --user-data-dir="%SCRIPT_DIR%tmp" "%REPORT_INDEX%"
) else (
    echo [警告] 未找到 Chrome 或 Edge 浏览器
    echo [信息] 尝试使用默认方式打开报告...
    echo.
    start "" "%REPORT_INDEX%"
    if %ERRORLEVEL% neq 0 (
        echo [错误] 无法打开报告
        echo.
        echo [提示] 请手动打开: %REPORT_INDEX%
        echo 或使用: python view_allure_report.py
        pause
        exit /b 1
    )
)

echo [信息] 报告已在浏览器中打开
echo.
pause

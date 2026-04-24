@echo off

setlocal enabledelayedexpansion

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
    echo 使用Chrome浏览器打开报告
    "%chrome_path%" --disable-web-security --user-data-dir="%~dp0\tmp" "%~dp0\allure-report\index.html"
) else if defined edge_path (
    echo 使用Edge浏览器打开报告
    "%edge_path%" --disable-web-security --user-data-dir="%~dp0\tmp" "%~dp0\allure-report\index.html"
) else (
    echo 未找到Chrome或Edge浏览器
    pause
)

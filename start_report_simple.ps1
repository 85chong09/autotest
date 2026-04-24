# 不依赖 Java 或 Python 的 Allure 报告查看器
$reportDir = "D:\apiframework\allure_sigle\allure_html"

# 检查报告文件
if (-not (Test-Path "$reportDir\index.html")) {
    Write-Host "错误: 报告文件不存在: $reportDir\index.html" -ForegroundColor Red
    Read-Host "按 Enter 键退出..."
    exit 1
}

Write-Host "=== Allure 报告查看器 ===" -ForegroundColor Green
Write-Host "正在打开 Allure 报告..." -ForegroundColor Yellow

# 直接打开 HTML 文件
Start-Process "$reportDir\index.html"

Write-Host "Allure 报告已打开！" -ForegroundColor Green
Write-Host "注意：直接打开 HTML 文件可能会有部分功能受限，因为浏览器的安全限制。" -ForegroundColor Yellow
Write-Host "如果需要完整功能，建议使用 HTTP 服务器方式查看。" -ForegroundColor Yellow

Read-Host "按 Enter 键退出..."
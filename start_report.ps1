# 不依赖 Java 或 Python 的 Allure 报告查看器
# 使用 PowerShell 内置的 HttpListener 启动 HTTP 服务器

$reportDir = "D:\apiframework\allure_sigle\allure_html"
$port = 8080

# 检查报告目录是否存在
if (-not (Test-Path $reportDir)) {
    Write-Host "错误: 报告目录不存在: $reportDir" -ForegroundColor Red
    Write-Host "请确保 Allure 报告已生成到 allure_html 目录" -ForegroundColor Yellow
    Read-Host "按 Enter 键退出..."
    exit 1
}

# 检查报告文件是否存在
if (-not (Test-Path "$reportDir\index.html")) {
    Write-Host "错误: 报告文件不存在: $reportDir\index.html" -ForegroundColor Red
    Write-Host "请确保 Allure 报告已正确生成" -ForegroundColor Yellow
    Read-Host "按 Enter 键退出..."
    exit 1
}

Write-Host "=== Allure 报告查看器 ===" -ForegroundColor Green
Write-Host "报告目录: $reportDir" -ForegroundColor Cyan
Write-Host "服务器端口: $port" -ForegroundColor Cyan
Write-Host "正在启动 HTTP 服务器..." -ForegroundColor Yellow

# 创建 HTTP 监听器
try {
    $listener = New-Object System.Net.HttpListener
    $listener.Prefixes.Add("http://*:$port/")
    $listener.Start()
    
    Write-Host "HTTP 服务器已启动:" -ForegroundColor Green
    Write-Host "访问地址: http://localhost:$port" -ForegroundColor Green
    Write-Host "按 Ctrl+C 停止服务器" -ForegroundColor Yellow
    
    # 启动浏览器
    Start-Process "http://localhost:$port"
    
    while ($listener.IsListening) {
        $context = $listener.GetContext()
        $request = $context.Request
        $response = $context.Response
        
        # 处理请求
        $url = $request.Url.LocalPath
        if ($url -eq '/') {
            $url = '/index.html'
        }
        
        $filePath = Join-Path $reportDir $url.TrimStart('/')
        
        if (Test-Path $filePath -PathType Leaf) {
            # 读取文件
            $content = Get-Content $filePath -Raw -ErrorAction SilentlyContinue
            if ($content) {
                # 设置响应内容类型
                $extension = [System.IO.Path]::GetExtension($filePath)
                switch ($extension) {
                    '.html' { $response.ContentType = 'text/html' }
                    '.css'  { $response.ContentType = 'text/css' }
                    '.js'   { $response.ContentType = 'application/javascript' }
                    '.json' { $response.ContentType = 'application/json' }
                    '.txt'  { $response.ContentType = 'text/plain' }
                    '.ico'  { $response.ContentType = 'image/x-icon' }
                    default { $response.ContentType = 'application/octet-stream' }
                }
                
                # 发送响应
                $buffer = [System.Text.Encoding]::UTF8.GetBytes($content)
                $response.ContentLength64 = $buffer.Length
                $response.OutputStream.Write($buffer, 0, $buffer.Length)
            } else {
                $response.StatusCode = 404
            }
        } else {
            $response.StatusCode = 404
        }
        
        $response.Close()
    }
} catch {
    Write-Host "服务器启动失败: $($_.Exception.Message)" -ForegroundColor Red
    Read-Host "按 Enter 键退出..."
} finally {
    if ($listener) {
        $listener.Stop()
        $listener.Close()
    }
}
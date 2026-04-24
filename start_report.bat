@echo off
:: 不依赖 Java 或 Python 的 Allure 报告查看器
:: 启动一个简单的 HTTP 服务器来查看 Allure 报告

echo === Allure 报告查看器 ===
echo 正在启动本地 HTTP 服务器...

:: 设置报告目录
set "REPORT_DIR=D:\apiframework\allure_sigle\allure_html"
set "PORT=8080"

:: 检查报告目录是否存在
if not exist "%REPORT_DIR%" (
    echo 错误: 报告目录不存在: %REPORT_DIR%
    echo 请确保 Allure 报告已生成到 allure_html 目录
    pause
    exit /b 1
)

:: 检查报告文件是否存在
if not exist "%REPORT_DIR%\index.html" (
    echo 错误: 报告文件不存在: %REPORT_DIR%\index.html
    echo 请确保 Allure 报告已正确生成
    pause
    exit /b 1
)

echo 报告目录: %REPORT_DIR%
echo 服务器端口: %PORT%

:: 尝试使用不同的方法启动 HTTP 服务器
:try_methods

:: 方法 1: 使用 PowerShell 启动 HTTP 服务器
echo 尝试使用 PowerShell 启动 HTTP 服务器...
powershell -Command "& {
    $reportDir = '%REPORT_DIR%'
    $port = %PORT%
    
    # 导入需要的命名空间
    Add-Type -AssemblyName System.Web
    Add-Type -AssemblyName System.Net
    
    # 创建 HTTP 监听器
    $listener = New-Object System.Net.HttpListener
    $listener.Prefixes.Add('http://*:' + $port + '/')
    $listener.Start()
    
    Write-Host 'HTTP 服务器已启动:'
    Write-Host '访问地址: http://localhost:' $port
    Write-Host '按 Ctrl+C 停止服务器'
    
    try {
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
    } finally {
        $listener.Stop()
        $listener.Close()
    }
}"

if %ERRORLEVEL% equ 0 (
    echo PowerShell 服务器启动成功！
    echo 访问地址: http://localhost:%PORT%
    goto end
)

echo PowerShell 方法失败，尝试其他方法...

:: 方法 2: 直接打开 HTML 文件（可能功能受限）
echo 尝试直接打开 HTML 文件...
start "Allure 报告" "%REPORT_DIR%\index.html"

echo 已尝试直接打开 HTML 文件。
echo 注意：直接打开 HTML 文件可能会有部分功能受限，因为浏览器的安全限制。
echo 建议使用 HTTP 服务器方式查看以获得完整功能。

goto end

:end
echo.
echo 按任意键退出...
pause >nul
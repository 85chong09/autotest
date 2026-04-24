#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import webbrowser
import threading
import time
from http.server import HTTPServer, SimpleHTTPRequestHandler
from functools import partial


def find_report_directory():
    """查找 Allure 报告目录"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    possible_paths = [
        os.path.join(script_dir, 'allure-report'),
        os.path.join(script_dir, 'reports', 'allure-html'),
        os.path.join(os.getcwd(), 'allure-report'),
        os.path.join(os.getcwd(), 'reports', 'allure-html'),
    ]
    
    for path in possible_paths:
        if os.path.exists(path) and os.path.isdir(path):
            index_html = os.path.join(path, 'index.html')
            if os.path.exists(index_html):
                return path
    
    return None


class MyHTTPRequestHandler(SimpleHTTPRequestHandler):
    """自定义 HTTP 请求处理器"""
    
    def log_message(self, format, *args):
        pass


def start_http_server(directory, port=8080):
    """启动 HTTP 服务器"""
    handler = partial(MyHTTPRequestHandler, directory=directory)
    server = HTTPServer(('localhost', port), handler)
    
    def run_server():
        print(f"\nHTTP 服务器已启动: http://localhost:{port}")
        print(f"报告目录: {directory}")
        print("按 Ctrl+C 停止服务器")
        server.serve_forever()
    
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    return server, port


def open_browser(url):
    """打开浏览器"""
    print(f"正在打开浏览器: {url}")
    webbrowser.open(url)


def main():
    print("=" * 60)
    print("Allure 报告 HTTP 服务器")
    print("=" * 60)
    
    report_path = find_report_directory()
    
    if not report_path:
        print("\n错误: 未找到 Allure 报告目录")
        print("\n请确保以下任一目录存在并包含 index.html:")
        print("  - allure-report/")
        print("  - reports/allure-html/")
        print("\n提示: 如果只有 allure-results 目录，需要先使用 Allure 命令行工具生成报告:")
        print("  allure generate allure-results -o allure-report --clean")
        return
    
    print(f"\n找到报告目录: {report_path}")
    
    index_html = os.path.join(report_path, 'index.html')
    print(f"报告文件: {index_html}")
    
    port = 8080
    try:
        server, port = start_http_server(report_path, port=8080)
    except OSError:
        port = 8081
        server, port = start_http_server(report_path, port=8081)
    
    url = f"http://localhost:{port}/index.html"
    
    time.sleep(1)
    open_browser(url)
    
    print("\n" + "=" * 60)
    print("报告查看说明")
    print("=" * 60)
    print()
    print(f"访问地址: {url}")
    print()
    print("说明: Allure 报告包含 Ajax 请求，必须通过 HTTP 服务器访问")
    print("      直接双击 index.html 可能无法正常显示")
    print()
    print("按 Ctrl+C 停止服务器")
    print("=" * 60)
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n服务器已停止")
        server.shutdown()


if __name__ == "__main__":
    main()

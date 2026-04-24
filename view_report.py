#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import os
import subprocess
import webbrowser

def main():
    print("=== Allure报告查看工具 ===")
    
    # 检查allure-results目录是否存在
    results_dir = os.path.abspath('reports/allure-results')
    if not os.path.exists(results_dir):
        print("生成Allure测试结果...")
        try:
            # 运行pytest生成allure-results
            subprocess.run(['pytest', '--alluredir=reports/allure-results'], check=True)
            print("Allure results generated successfully")
        except Exception as e:
            print(f"生成测试结果失败: {str(e)}")
            return
    else:
        print("发现已存在的Allure测试结果")
    
    # 检查是否有allure命令
    try:
        # 生成HTML报告
        print("生成HTML报告...")
        html_dir = os.path.abspath('reports/allure-html')
        subprocess.run(['allure', 'generate', 'reports/allure-results', '-o', 'reports/allure-html', '--clean'], check=True)
        print("Allure HTML report generated successfully")
        
        # 打开报告
        report_url = 'file://' + os.path.join(html_dir, 'index.html')
        webbrowser.open(report_url)
        print(f"Allure report opened at: {report_url}")
    except FileNotFoundError:
        # 如果allure命令不存在，提示用户
        print("\n警告: 未找到allure命令，无法生成HTML报告")
        print("原因: 系统可能未安装Java或Allure Commandline工具")
        print("\n建议:")
        print("1. 安装Java JDK 8或更高版本")
        print("2. 下载Allure Commandline工具并添加到PATH")
        print("3. 或使用在线Allure报告查看器")
        print("\n当前已打开Allure结果目录，您可以将其上传到在线查看器")
        subprocess.run(['start', results_dir], shell=True)
    except Exception as e:
        print(f"生成HTML报告失败: {str(e)}")

if __name__ == "__main__":
    main()
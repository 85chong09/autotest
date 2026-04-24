#!/usr/bin/env python3
import os
import subprocess

def generate_single_file_report():
    """生成单文件Allure报告"""
    # 切换到项目根目录
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(project_root)
    
    # 执行生成单文件报告的命令
    command = [
        'allure', 'generate', 'allure-results', 
        '-o', 'allure-report', 
        '--clean', 
        '--single-file'
    ]
    
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        print("单文件报告生成成功!")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("生成报告失败:")
        print(e.stderr)
        return False

if __name__ == "__main__":
    generate_single_file_report()

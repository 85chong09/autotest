#!/usr/bin/env python3
# -*- coding:utf-8 -*-
import os
import shutil
import time
import datetime

class ReportUtils:
    def __init__(self, base_path):
        self.base_path = base_path
        self.reports_path = os.path.join(base_path, 'reports')
        self.allure_results_path = os.path.join(self.reports_path, 'allure-results')
        self.allure_html_path = os.path.join(self.reports_path, 'allure-html')
        self.allure_history_path = os.path.join(self.allure_html_path, 'history')
        self.backup_path = os.path.join(self.reports_path, 'backup')
        
    def copy_history(self, source_path, target_path):
        if os.path.exists(target_path):
            shutil.rmtree(target_path)
        if os.path.exists(source_path):
            shutil.copytree(source_path, target_path)
    
    def backup_report(self):
        if not os.path.exists(self.backup_path):
            os.makedirs(self.backup_path)
        
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_dir = os.path.join(self.backup_path, f'report_{timestamp}')
        
        # 创建备份目录
        os.makedirs(backup_dir)
        
        # 复制allure-results目录
        if os.path.exists(self.allure_results_path):
            shutil.copytree(self.allure_results_path, os.path.join(backup_dir, 'allure-results'))
        
        # 复制allure-html目录（如果存在）
        if os.path.exists(self.allure_html_path):
            shutil.copytree(self.allure_html_path, os.path.join(backup_dir, 'allure-html'))
        
        return backup_dir
    
    def clean_old_reports(self, days=7):
        if not os.path.exists(self.backup_path):
            return
        
        current_time = time.time()
        for item in os.listdir(self.backup_path):
            item_path = os.path.join(self.backup_path, item)
            if os.path.isdir(item_path):
                item_mtime = os.path.getmtime(item_path)
                if (current_time - item_mtime) / (24 * 3600) > days:
                    shutil.rmtree(item_path)
    
    def generate_allure_report(self):
        import subprocess
        import shutil
        
        if not os.path.exists(self.allure_html_path):
            os.makedirs(self.allure_html_path)
        
        # 复制历史记录
        if os.path.exists(self.allure_history_path):
            target_history = os.path.join(self.allure_results_path, 'history')
            self.copy_history(self.allure_history_path, target_history)
        
        # 生成报告
        try:
            subprocess.run(
                ['allure', 'generate', self.allure_results_path, '-o', self.allure_html_path, '--clean'],
                check=True
            )
            return True
        except FileNotFoundError:
            # 如果allure命令不存在，跳过报告生成
            print("Allure command not found, skipping report generation")
            return False
        except subprocess.CalledProcessError:
            # 如果allure命令执行失败，跳过报告生成
            print("Allure report generation failed")
            return False
    
    def open_allure_report(self):
        import subprocess
        import webbrowser
        import platform
        
        if not os.path.exists(self.allure_html_path):
            self.generate_allure_report()
        
        index_path = os.path.join(self.allure_html_path, 'index.html')
        
        if platform.system() == 'Windows':
            subprocess.run(['start', index_path], shell=True)
        else:
            webbrowser.open(f'file://{index_path}')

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
        
        if not os.path.exists(self.allure_results_path):
            print(f"Allure results directory not found: {self.allure_results_path}")
            print("Please run tests first to generate test results")
            return False
        
        if not os.path.exists(self.allure_html_path):
            os.makedirs(self.allure_html_path)
        
        if os.path.exists(self.allure_history_path):
            target_history = os.path.join(self.allure_results_path, 'history')
            self.copy_history(self.allure_history_path, target_history)
        
        allure_commands = [
            os.path.join(self.base_path, 'tools', 'allure', 'bin', 'allure.bat'),
            'allure'
        ]
        
        allure_cmd = None
        for cmd in allure_commands:
            try:
                result = subprocess.run(
                    [cmd, '--version'],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    allure_cmd = cmd
                    print(f"Found Allure command: {allure_cmd}")
                    break
            except FileNotFoundError:
                continue
        
        if not allure_cmd:
            print("=" * 60)
            print("WARNING: Allure command not found")
            print("=" * 60)
            print()
            print("Allure report generation requires Java and Allure Commandline.")
            print()
            print("Option 1: Install Java and Allure Commandline")
            print("  - Download Java: https://adoptium.net/")
            print("  - Download Allure: https://github.com/allure-framework/allure2/releases")
            print("  - Or use the local Allure at: tools/allure/bin/allure.bat")
            print("    (requires Java to be installed)")
            print()
            print("Option 2: Use HTTP server to view existing reports")
            print("  - Run: python view_allure_report.py")
            print("  - (requires allure-report directory to exist)")
            print()
            print("Option 3: Use online Allure viewer")
            print("  - Upload allure-results directory to online viewer")
            print()
            print("=" * 60)
            print("Test results are saved in:")
            print(f"  {self.allure_results_path}")
            print("=" * 60)
            return False
        
        try:
            print(f"Generating Allure report using: {allure_cmd}")
            result = subprocess.run(
                [allure_cmd, 'generate', self.allure_results_path, '-o', self.allure_html_path, '--clean'],
                capture_output=True,
                text=True
            )
            if result.returncode == 0:
                print(f"Allure report generated successfully: {self.allure_html_path}")
                return True
            else:
                print(f"Allure report generation failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"Allure report generation failed: {e}")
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

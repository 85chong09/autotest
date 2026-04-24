import yaml
import os
from dotenv import load_dotenv

load_dotenv()

class ConfigManager:
    def __init__(self):
        self.config_path = os.path.join(os.path.dirname(__file__), "..", "config", "config.yaml")
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.load_config()
    
    def load_config(self):
        with open(self.config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
    
    def get_env(self):
        return os.getenv('ENV', 'dev')
    
    def get_base_url(self):
        env = self.get_env()
        return self.config['environments'][env]['base_url']
    
    def get_ui_url(self):
        env = self.get_env()
        return self.config['environments'][env]['ui_url']
    
    def get_app_url(self):
        env = self.get_env()
        return self.config['environments'][env]['app_url']
    
    def get_api_config(self):
        return self.config.get('api', {})
    
    def get_ui_config(self):
        return self.config.get('ui', {})
    
    def get_app_config(self):
        return self.config.get('app', {})
    
    def get_performance_config(self):
        return self.config.get('performance', {})
    
    def get_security_config(self):
        return self.config.get('security', {})
    
    def get_reports_path(self):
        return os.path.join(self.base_path, 'reports')
    
    def get_allure_results_path(self):
        return os.path.join(self.get_reports_path(), 'allure-results')
    
    def get_allure_html_path(self):
        return os.path.join(self.get_reports_path(), 'allure-html')
    
    def get_backup_path(self):
        return os.path.join(self.get_reports_path(), 'backup')

config_manager = ConfigManager()

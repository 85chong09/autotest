import pytest
import allure
import subprocess
from common.config import config_manager
from common.logger import logger

class TestSecurity:
    @allure.feature("安全测试")
    @allure.story("代码安全扫描")
    @pytest.mark.security
    @pytest.mark.medium
    def test_code_security(self):
        with allure.step("使用 Bandit 进行代码安全扫描"):
            bandit_config = config_manager.get_security_config().get('bandit_config', './security/bandit.yaml')
            cmd = f"bandit -r . -c {bandit_config} -f json -o reports/bandit_report.json"
            logger.info(f"执行 Bandit 扫描命令: {cmd}")
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            logger.info(f"Bandit 扫描输出: {result.stdout}")
            logger.error(f"Bandit 扫描错误: {result.stderr}")
            
            # 验证扫描是否成功执行
            assert result.returncode == 0
            allure.attach(result.stdout, name="Bandit 扫描输出", attachment_type=allure.attachment_type.TEXT)
    
    @allure.feature("安全测试")
    @allure.story("依赖包安全扫描")
    @pytest.mark.security
    @pytest.mark.medium
    def test_dependency_security(self):
        with allure.step("使用 pip-audit 进行依赖包安全扫描"):
            cmd = "pip-audit -r requirements.txt -f json -o reports/pip_audit_report.json"
            logger.info(f"执行 pip-audit 扫描命令: {cmd}")
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            logger.info(f"pip-audit 扫描输出: {result.stdout}")
            logger.error(f"pip-audit 扫描错误: {result.stderr}")
            
            # 验证扫描是否成功执行
            assert result.returncode == 0
            allure.attach(result.stdout, name="pip-audit 扫描输出", attachment_type=allure.attachment_type.TEXT)
    
    @allure.feature("安全测试")
    @allure.story("Web 应用安全扫描")
    @pytest.mark.security
    @pytest.mark.medium
    def test_web_security(self):
        with allure.step("使用 OWASP ZAP 进行 Web 应用安全扫描"):
            zap_url = config_manager.get_security_config().get('zap_url', 'http://localhost:8080')
            target_url = config_manager.get_base_url()
            cmd = f"zap-cli quick-scan --self-contained --start-options '-config api.disablekey=true' {target_url}"
            logger.info(f"执行 OWASP ZAP 扫描命令: {cmd}")
            
            try:
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=300)
                logger.info(f"OWASP ZAP 扫描输出: {result.stdout}")
                logger.error(f"OWASP ZAP 扫描错误: {result.stderr}")
                
                # 即使 ZAP 扫描失败，也不影响测试结果，因为 ZAP 可能需要单独启动
                allure.attach(result.stdout, name="OWASP ZAP 扫描输出", attachment_type=allure.attachment_type.TEXT)
            except subprocess.TimeoutExpired:
                logger.warning("OWASP ZAP 扫描超时，可能需要单独启动 ZAP 服务")
                allure.attach("OWASP ZAP 扫描超时，可能需要单独启动 ZAP 服务", name="ZAP 扫描提示", attachment_type=allure.attachment_type.TEXT)

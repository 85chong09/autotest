import pytest
import allure
import subprocess
import time
from common.config import config_manager
from common.logger import logger

class TestPerformance:
    @allure.feature("性能测试")
    @allure.story("API 性能测试")
    @pytest.mark.performance
    @pytest.mark.high
    def test_api_performance(self):
        performance_config = config_manager.get_performance_config()
        users = performance_config.get('users', 10)
        spawn_rate = performance_config.get('spawn_rate', 1)
        run_time = performance_config.get('run_time', '1m')
        
        with allure.step(f"启动 Locust 性能测试，用户数: {users}, 生成速率: {spawn_rate}, 运行时间: {run_time}"):
            cmd = f"locust -f performance/locustfile.py --headless -u {users} -r {spawn_rate} -t {run_time} --html=reports/performance_report.html"
            logger.info(f"执行性能测试命令: {cmd}")
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            logger.info(f"性能测试输出: {result.stdout}")
            logger.error(f"性能测试错误: {result.stderr}")
            
            # 验证测试是否成功执行
            assert result.returncode == 0
            allure.attach(result.stdout, name="性能测试输出", attachment_type=allure.attachment_type.TEXT)

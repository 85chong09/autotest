import time
from functools import wraps
from .logger import logger

class Decorators:
    @staticmethod
    def log_function(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f"开始执行函数: {func.__name__}")
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                logger.info(f"函数 {func.__name__} 执行成功，耗时: {time.time() - start_time:.2f}秒")
                return result
            except Exception as e:
                logger.error(f"函数 {func.__name__} 执行失败: {str(e)}")
                raise
        return wrapper
    
    @staticmethod
    def retry(max_retries=3, delay=1):
        def decorator(func):
            @wraps(func)
            def wrapper(*args, **kwargs):
                retries = 0
                while retries < max_retries:
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        retries += 1
                        if retries < max_retries:
                            logger.warning(f"执行失败，第 {retries} 次重试...")
                            time.sleep(delay)
                        else:
                            logger.error(f"达到最大重试次数 {max_retries}，执行失败: {str(e)}")
                            raise
            return wrapper
        return decorator

log_function = Decorators.log_function
retry = Decorators.retry

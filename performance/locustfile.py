from locust import HttpUser, task, between
from common.config import config_manager

class PerformanceUser(HttpUser):
    wait_time = between(1, 3)
    base_url = config_manager.get_base_url()
    
    @task(3)
    def get_users(self):
        self.client.get("/users")
    
    @task(2)
    def get_posts(self):
        self.client.get("/posts")
    
    @task(1)
    def get_comments(self):
        self.client.get("/comments")

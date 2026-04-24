import pytest
import allure
from api.api_base import ApiBase

class TestApi:
    @pytest.fixture(scope="class")
    def api_client(self):
        return ApiBase()
    
    @allure.feature("API 测试")
    @allure.story("获取用户列表")
    @pytest.mark.api
    @pytest.mark.smoke
    @pytest.mark.high
    def test_get_users(self, api_client):
        response = api_client.get("/users")
        assert response.status_code == 200
        assert len(response.json()) > 0
    
    @allure.feature("API 测试")
    @allure.story("获取单个用户")
    @pytest.mark.api
    @pytest.mark.regression
    @pytest.mark.medium
    def test_get_user(self, api_client):
        response = api_client.get("/users/1")
        assert response.status_code == 200
        assert response.json()["id"] == 1
    
    @allure.feature("API 测试")
    @allure.story("创建用户")
    @pytest.mark.api
    @pytest.mark.regression
    @pytest.mark.medium
    def test_create_user(self, api_client):
        user_data = {
            "name": "John Doe",
            "username": "johndoe",
            "email": "john@example.com"
        }
        response = api_client.post("/users", json=user_data)
        assert response.status_code == 201
        assert response.json()["name"] == user_data["name"]
    
    @allure.feature("API 测试")
    @allure.story("更新用户")
    @pytest.mark.api
    @pytest.mark.regression
    @pytest.mark.medium
    def test_update_user(self, api_client):
        update_data = {
            "name": "Jane Doe"
        }
        response = api_client.put("/users/1", json=update_data)
        assert response.status_code == 200
        assert response.json()["name"] == update_data["name"]
    
    @allure.feature("API 测试")
    @allure.story("删除用户")
    @pytest.mark.api
    @pytest.mark.regression
    @pytest.mark.low
    def test_delete_user(self, api_client):
        response = api_client.delete("/users/1")
        assert response.status_code == 200

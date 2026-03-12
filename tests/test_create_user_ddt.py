import allure
import pytest
from utils.api_client import APIClient
from utils.response_validator import validate_status_code
from utils.data_reader import read_csv
from utils.config_reader import ConfigReader


BASE_URL = ConfigReader.get("base_url")

# Read CSV data
test_data = read_csv("data/test_users.csv")

# Generate readable test ids
test_ids = [user["name"] for user in test_data]

@allure.title("Create user API test")
@allure.description("Validate POST /users API using CSV data")
@pytest.mark.parametrize("user_data", test_data, ids=test_ids)
def test_create_user_data_driven(user_data):
    """
    Data Driven Test for POST /users API
    """

    payload = {
        "name": user_data["name"],
        "username": user_data["username"],
        "email": user_data["email"]
    }

    response = APIClient.send_request(
        "POST",
        f"{BASE_URL}/users",
        payload
    )

    validate_status_code(response, 201)

    response_body = response.json()

    assert response_body["name"] == payload["name"]
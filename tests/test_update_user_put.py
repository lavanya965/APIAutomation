import pytest
from utils.response_validator import (
    validate_status_code,
    validate_json_value
)


def test_update_user_put(api_client):
    """
    Test Case: Validate PUT /users/1 API
    """

    payload = {
        "id": 1,
        "name": "Updated Lavanya",
        "username": "updateduser",
        "email": "updated@test.com"
    }

    response = api_client.put("/users/1", payload)

    # Validate response
    validate_status_code(response, 200)
    validate_json_value(response, "name", "Updated Lavanya")
import pytest
from utils.response_validator import (
    validate_status_code,
    validate_json_value
)


def test_update_user_patch(api_client):
    """
    Test Case: Validate PATCH /users/1 API
    """

    payload = {
        "name": "Patched Name"
    }

    response = api_client.patch("/users/1", payload)

    # Validate response
    validate_status_code(response, 200)
    validate_json_value(response, "name", "Patched Name")
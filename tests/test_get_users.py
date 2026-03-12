import pytest
from utils.response_validator import (
    validate_status_code,
    validate_response_time
)

@pytest.mark.smoke
@pytest.mark.api
def test_get_users(api_client):
    """
    Test Case: Validate GET /users API
    """

    # Send GET request
    response = api_client.get("/users")

    # Validate status code
    validate_status_code(response, 200)

    # Validate response time (should be less than 3 seconds)
    validate_response_time(response, 3)

    # Convert response to JSON
    response_body = response.json()

    # Validate response is not empty
    assert len(response_body) > 0

    # Validate id field exists
    assert "id" in response_body[0]
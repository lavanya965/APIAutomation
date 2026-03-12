import os
from utils.response_validator import validate_status_code
from utils.schema_validator import validate_json_schema
from utils.api_client import APIClient

def test_create_user(api_client):

    payload = {
        "name": "Lavanya",
        "username": "lavanya123",
        "email": "lavanya@test.com"
    }

    response = api_client.post("/users", payload)

    # Validate status code
    validate_status_code(response, 201)

    # Build schema path
    schema_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "schemas",
        "user_schema.json"
    )

    # Validate response schema
    validate_json_schema(response, schema_path)
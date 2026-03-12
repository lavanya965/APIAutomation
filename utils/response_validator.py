import json


def validate_status_code(response, expected_status):
    """
    Validate API response status code.

    Parameters:
    response : API response object
    expected_status : expected HTTP status code
    """

    actual_status = response.status_code

    assert actual_status == expected_status, (
        f"Expected status code {expected_status}, "
        f"but got {actual_status}"
    )


def validate_json_key(response, key):
    """
    Validate if a key exists in response JSON.

    Parameters:
    response : API response
    key : JSON key to validate
    """

    response_body = response.json()

    assert key in response_body, (
        f"Key '{key}' not found in response"
    )


def validate_response_time(response, max_time):
    """
    Validate response time.

    Parameters:
    response : API response
    max_time : maximum allowed response time (seconds)
    """

    response_time = response.elapsed.total_seconds()

    assert response_time <= max_time, (
        f"Response time {response_time}s exceeded "
        f"maximum allowed {max_time}s"
    )


def validate_json_value(response, key, expected_value):
    """
    Validate specific key value in response.

    Parameters:
    response : API response
    key : JSON key
    expected_value : expected value
    """

    response_body = response.json()

    actual_value = response_body.get(key)

    assert actual_value == expected_value, (
        f"Expected value '{expected_value}' for key '{key}', "
        f"but got '{actual_value}'"
    )
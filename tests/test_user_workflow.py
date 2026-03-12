import pytest
from utils.api_client import APIClient
from utils.response_validator import validate_status_code
from utils.config_reader import ConfigReader

BASE_URL = ConfigReader.get("base_url")


@pytest.fixture
def create_post():
    """
    Create post dynamically and return post_id
    """

    payload = {
        "title": "API Automation",
        "body": "Learning dependency flow",
        "userId": 1
    }

    response = APIClient.send_request(
        "POST",
        f"{BASE_URL}/posts",
        payload
    )

    validate_status_code(response, 201)

    post_id = response.json().get("id")

    assert post_id is not None

    return post_id


def test_get_post(create_post):
    """
    Validate GET post API
    """

    post_id = create_post

    response = APIClient.send_request(
        "GET",
        f"{BASE_URL}/posts/{post_id}"
    )

    # jsonplaceholder may return 200 or 404
    assert response.status_code in [200, 404]


def test_update_post(create_post):
    """
    Validate PUT update API
    """

    post_id = create_post

    payload = {
        "id": post_id,
        "title": "Updated Title",
        "body": "Updated body",
        "userId": 1
    }

    response = APIClient.send_request(
        "PUT",
        f"{BASE_URL}/posts/{post_id}",
        payload
    )

    assert response.status_code in [200, 201]

    if response.status_code == 200:
        assert response.json().get("title") == "Updated Title"


def test_patch_post(create_post):
    """
    Validate PATCH API
    """

    post_id = create_post

    payload = {
        "title": "Patched Title"
    }

    response = APIClient.send_request(
        "PATCH",
        f"{BASE_URL}/posts/{post_id}",
        payload
    )

    assert response.status_code in [200, 201]

    if response.status_code == 200:
        assert response.json().get("title") == "Patched Title"


def test_delete_post(create_post):
    """
    Validate DELETE API
    """

    post_id = create_post

    response = APIClient.send_request(
        "DELETE",
        f"{BASE_URL}/posts/{post_id}"
    )

    assert response.status_code in [200, 204]
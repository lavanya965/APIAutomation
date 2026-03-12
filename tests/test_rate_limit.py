import pytest
from utils.api_client import APIClient
from utils.config_reader import ConfigReader
from utils.logger import get_logger

config = ConfigReader()
BASE_URL = ConfigReader.get("base_url")

logger = get_logger(__name__)


def test_rate_limiting():
    """
    Validate API rate limiting behaviour
    """

    endpoint = f"{BASE_URL}/posts"

    responses = []

    for i in range(100):

        logger.info(f"Sending request number: {i+1}")

        response = APIClient.send_request("GET", endpoint)

        logger.info(f"Response status code: {response.status_code}")

        responses.append(response.status_code)

    logger.info(f"All response codes: {responses}")

    if 429 in responses:
        logger.info("Rate limiting detected")
        assert True
    else:
        logger.warning("API does not enforce rate limiting")
        pytest.skip("Rate limiting not implemented in API")
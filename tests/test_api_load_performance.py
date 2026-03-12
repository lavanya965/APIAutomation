import time
import pytest
from utils.api_client import APIClient
from utils.config_reader import ConfigReader
from utils.logger import get_logger

config = ConfigReader()
BASE_URL = ConfigReader.get("base_url")

logger = get_logger(__name__)


@pytest.mark.skip(reason="API has no rate limit")
def test_multiple_requests_performance():
    """
    Validate performance for multiple requests
    """

    endpoint = f"{BASE_URL}/posts"

    start_time = time.time()

    for i in range(20):

        logger.info(f"Sending request {i+1}")

        response = APIClient.send_request("GET", endpoint)

        logger.info(f"Response status code: {response.status_code}")

        assert response.status_code == 200

    end_time = time.time()

    total_time = end_time - start_time

    logger.info(f"Total execution time for 20 requests: {total_time}")

    assert total_time < 10
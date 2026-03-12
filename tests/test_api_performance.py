import time
from api.user_api import UserAPI
from utils.logger import get_logger

logger = get_logger(__name__)


def test_get_users_response_time():
    """
    Validate API response time is within acceptable limit
    """

    api = UserAPI()

    start_time = time.time()

    response = api.get_users()

    end_time = time.time()

    response_time = end_time - start_time

    logger.info(f"API Response Time: {response_time} seconds")

    assert response.status_code == 200
    assert response_time < 2
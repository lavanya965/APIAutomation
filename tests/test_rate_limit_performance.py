import pytest
import time
from api.user_api import UserAPI
from utils.config_reader import ConfigReader


@pytest.mark.skip(reason="API has no rate limit")
def test_api_throttling_performance():

    config = ConfigReader.load_config()
    base_url = config["base_url"]


    api = UserAPI()

    start_time = time.time()

    for _ in range(50):
        response = api.client.get("/posts")
        assert response.status_code == 200

    end_time = time.time()

    total_time = end_time - start_time

    print("Total execution time:", total_time)

    assert total_time < 10
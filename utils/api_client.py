import requests
import yaml
import os
import logging

from utils.logger import get_logger
from utils.token_manager import TokenManager

logger = logging.getLogger(__name__)
class APIClient:
    """
    APIClient class is responsible for sending HTTP requests
    like GET, POST, PUT, PATCH and DELETE.

    It reads base_url, headers and timeout from config.yaml
    so that tests do not need to hardcode these values.
    """

    def __init__(self):
        """
        Constructor method.
        This will execute automatically when APIClient object is created.

        It reads configuration values from config.yaml file.
        """
        # Create logger object so that we can log API requests and responses
        self.logger = get_logger()
        # Construct path to config.yaml file
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),  # go one level up
            "config",
            "config.yaml"
        )

        # Open and read YAML config file
        with open(config_path) as file:
            config = yaml.safe_load(file)

        # Store base URL from config
        self.base_url = config["base_url"]

        # Store common headers from config
        self.headers = config["headers"]

        # Store timeout value
        self.timeout = config["timeout"]

    @staticmethod
    def get_headers():
        """
        Returns headers with token
        """
        # if not TokenManager.token:
        #     TokenManager.generate_token()
        #
        # return {
        #     "Authorization": f"Bearer {TokenManager.token}",
        #     "Content-Type": "application/json"
        #
        # }
        return {
            "Content-Type": "application/json"
        }

    @staticmethod
    def send_request(method, url, payload=None):

        headers = APIClient.get_headers()

        response = requests.request(method, url, headers=headers, json=payload)

        # Token expired handling
        if response.status_code == 401:
            logger.warning("Token expired. Generating new token...")

            TokenManager.generate_token()

            headers = APIClient.get_headers()

            response = requests.request(method, url, headers=headers, json=payload)

        return response
    def get(self, endpoint, params=None):
        """
        Send GET request to API
        """

        # Build complete URL
        url = self.base_url + endpoint

        # Log request details
        self.logger.info("========== API REQUEST ==========")
        self.logger.info(f"Request Method : GET")
        self.logger.info(f"Request URL : {url}")
        self.logger.info(f"Request Headers : {self.headers}")
        self.logger.info(f"Query Params : {params}")

        # Send API request
        response = requests.get(
            url,
            headers=self.headers,
            params=params,
            timeout=self.timeout
        )

        # Log response details
        self.logger.info("========== API RESPONSE ==========")
        self.logger.info(f"Status Code : {response.status_code}")
        self.logger.info(f"Response Body : {response.text}")

        return response

    def post(self, endpoint, payload=None):
        """
        Send POST request to API
        """

        url = self.base_url + endpoint

        # Log request details
        self.logger.info("========== API REQUEST ==========")
        self.logger.info("Request Method : POST")
        self.logger.info(f"Request URL : {url}")
        self.logger.info(f"Request Headers : {self.headers}")
        self.logger.info(f"Request Payload : {payload}")

        response = requests.post(
            url,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )

        # Log response
        self.logger.info("========== API RESPONSE ==========")
        self.logger.info(f"Status Code : {response.status_code}")
        self.logger.info(f"Response Body : {response.text}")

        return response

    def put(self, endpoint, payload=None):
        """
        Send PUT request
        """

        url = self.base_url + endpoint

        self.logger.info("========== API REQUEST ==========")
        self.logger.info("Request Method : PUT")
        self.logger.info(f"Request URL : {url}")
        self.logger.info(f"Request Payload : {payload}")

        response = requests.put(
            url,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )

        self.logger.info("========== API RESPONSE ==========")
        self.logger.info(f"Status Code : {response.status_code}")
        self.logger.info(f"Response Body : {response.text}")

        return response

    def patch(self, endpoint, payload=None):
        """
        Send PATCH request to API.

        PATCH is used when we want to partially update a resource
        instead of updating the entire resource like PUT.

        Parameters:
        endpoint (str) : API endpoint (example: /users/1)
        payload (dict) : request body data

        Returns:
        response object
        """

        # Construct full API URL
        url = self.base_url + endpoint

        # Log request details
        self.logger.info("========== API REQUEST ==========")
        self.logger.info("Request Method : PATCH")
        self.logger.info(f"Request URL : {url}")
        self.logger.info(f"Request Headers : {self.headers}")
        self.logger.info(f"Request Payload : {payload}")

        # Send PATCH request
        response = requests.patch(
            url,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )

        # Log response details
        self.logger.info("========== API RESPONSE ==========")
        self.logger.info(f"Status Code : {response.status_code}")
        self.logger.info(f"Response Body : {response.text}")

        # Return API response
        return response

    def delete(self, endpoint):
        """
        Send DELETE request
        """

        url = self.base_url + endpoint

        self.logger.info("========== API REQUEST ==========")
        self.logger.info("Request Method : DELETE")
        self.logger.info(f"Request URL : {url}")

        response = requests.delete(
            url,
            headers=self.headers,
            timeout=self.timeout
        )

        self.logger.info("========== API RESPONSE ==========")
        self.logger.info(f"Status Code : {response.status_code}")
        self.logger.info(f"Response Body : {response.text}")

        return response
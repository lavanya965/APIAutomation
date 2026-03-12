import requests
import yaml
import os


class AuthUtility:
    """
    This class handles authentication token generation.
    """

    def __init__(self):

        # Load configuration
        config_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "config",
            "config.yaml"
        )

        with open(config_path) as file:
            config = yaml.safe_load(file)

        self.base_url = config["base_url"]
        self.username = config["auth"]["username"]
        self.password = config["auth"]["password"]
        self.auth_endpoint = config["auth"]["auth_endpoint"]

    def get_token(self):
        """
        Generate authentication token using login API
        """

        url = self.base_url + self.auth_endpoint

        payload = {
            "username": self.username,
            "password": self.password
        }

        response = requests.post(url, json=payload)

        token = response.json().get("token")

        return token
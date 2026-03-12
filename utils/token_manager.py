import requests
import logging

logger = logging.getLogger(__name__)

class TokenManager:
    token = None

    @staticmethod
    def generate_token():
        """
        Generates new authentication token
        """
        url = "https://api.example.com/auth/login"

        payload = {
            "username": "testuser",
            "password": "testpassword"
        }

        headers = {
            "Content-Type": "application/json"
        }

        response = requests.post(url, json=payload, headers=headers)

        if response.status_code == 200:
            TokenManager.token = response.json().get("token")
            logger.info("New token generated successfully")
            return TokenManager.token
        else:
            logger.error("Token generation failed")
            raise Exception("Unable to generate token")
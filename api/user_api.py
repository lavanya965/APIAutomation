from utils.api_client import APIClient


class UserAPI:

    def __init__(self):
        self.client = APIClient()

    def create_user(self, payload):
        return self.client.post("/users", payload)

    def get_users(self):
        return self.client.get("/users")

    def update_user_put(self, user_id, payload):
        return self.client.put(f"/users/{user_id}", payload)

    def update_user_patch(self, user_id, payload):
        return self.client.patch(f"/users/{user_id}", payload)

    def delete_user(self, user_id):
        return self.client.delete(f"/users/{user_id}")
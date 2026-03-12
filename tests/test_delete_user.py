from api.user_api import UserAPI


def test_delete_user():

    api = UserAPI()

    response = api.delete_user(1)

    assert response.status_code in [200, 204]
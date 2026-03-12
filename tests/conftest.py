import pytest
from utils.api_client import APIClient


from utils.auth_util import AuthUtility


@pytest.fixture(scope="session")
def auth_token():
    """
    Fixture to generate authentication token once
    for the entire test session.
    """

    auth = AuthUtility()

    token = auth.get_token()

    return token


@pytest.fixture(scope="session")
def api_client(auth_token):
    """
    Pytest Fixture to create APIClient object.

    scope="session" means:
    APIClient object will be created only once
    and reused across all test files.

    This avoids creating object again and again
    in every test.

    API client fixture with authentication token
    """

    client = APIClient()

    # Add token to headers
    client.headers["Authorization"] = f"Bearer {auth_token}"

    # Return client so that tests can use it
    return client
def pytest_runtest_logstart(nodeid, location):
    """
    Hook that runs when a test starts.

    nodeid -> test name
    location -> file location
    """

    print(f"\nSTARTING TEST: {nodeid}")


def pytest_runtest_logreport(report):
    """
    Hook that runs after each test phase.

    report.when == "call" means test execution phase.
    """

    if report.when == "call":

        if report.passed:
            print(f"TEST PASSED: {report.nodeid}")

        elif report.failed:
            print(f"TEST FAILED: {report.nodeid}")


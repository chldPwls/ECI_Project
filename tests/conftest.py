import pytest
import requests
from scripts.get_token import get_valid_token

BASE_URL = "https://portal.gov.elice.cloud/api"

@pytest.fixture(scope="session")
def access_token():
    return get_valid_token()

@pytest.fixture
def api_headers(access_token):
    return {
        "Authorization": f"Bearer {access_token}",
        "Host": "portal.gov.elice.cloud",
        "Content-Type": "application/json"
    }

@pytest.fixture
def api_base_url():
    return BASE_URL
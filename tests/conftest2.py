import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
# from src.api.api_method import api_get, api_post, api_patch, api_delete
from scripts.get_token import get_valid_token

import src.api.api_method as api_method
import src.utils.object_generate_names as name_gen


BASE_URL = "https://portal.gov.elice.cloud/api"


@pytest.fixture(scope="session")
def driver():
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1400,900")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def api_headers(driver):
    token = get_valid_token(driver)
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Host": "portal.gov.elice.cloud"
    }


@pytest.fixture(scope="session")
def api_base_url():
    return BASE_URL

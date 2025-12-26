import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.api.api_method import api_get, api_post, api_patch, api_delete
from scripts.get_token import get_valid_token


BASE_URL = "https://portal.gov.elice.cloud/api"


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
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

@pytest.fixture(scope="function")
def resource_manager(api_base_url, api_headers):
    created_resources = []

    def create(
        method,
        path,
        json=None,
        params=None
    ):
        if method == "post":
            res = api_post(
                api_base_url,
                path,
                headers=api_headers,
                json=json,
                params=params,
            )
        else:
            raise ValueError(f"지원하지 않는 method: {method}")

        assert res.status_code == 200, f"실패: {res.text}"

        status_code = res.status_code
        resource_id = res.json()["id"]
        assert resource_id, "응답에서 id 추출 실패"

        created_resources.append((path, resource_id))
        return status_code, resource_id

    yield create
    
    for path, resource_id in reversed(created_resources):
        res = api_delete(
            api_base_url,
            f"{path}/{resource_id}",
            headers=api_headers,
        )
        assert res.status_code in (200, 202, 204), f"cleanup 실패: {path}/{resource_id}"


import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.api.api_method import api_get, api_post, api_patch, api_delete
from scripts.get_token import get_valid_token
from src.api.object_fixture import *
from src.utils.object_utils import *


BASE_URL = "https://portal.gov.elice.cloud/api"


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1400,900")

    driver = webdriver.Chrome(options=options)
    try:
        yield driver
    finally:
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

    def create(path, json=None, params=None):
        res = api_post(
            api_base_url,
            path,
            headers=api_headers,
            json=json,
            params=params
        )
        assert res.status_code == 200, f"실패: {res.text}"

        status_code = res.status_code
        resource_id = res.json()

        created_resources.append((path, resource_id))
        return status_code, resource_id

    yield create

    for path, resource in reversed(created_resources):
        if path == "/user/resource/network/public_ip" and resource.get("attached_network_interface_id"):
            # 공인 IP가 네트워크 인터페이스에 연결된 상태라면 먼저 해제
            patch = api_patch(
                api_base_url,
                f"{path}/{resource['id']}",
                headers=api_headers,
                json={"attached_network_interface_id": None}
            )
            if patch.status_code not in (200, 404, 409):
                pytest.fail(f"공인 IP 연결 해제 실패: {patch.text}")
        
        res = api_delete(
            api_base_url,
            f"{path}/{resource['id']}",
            headers=api_headers,
            raise_on_error=False
        )

        if res.status_code not in (200, 404, 409):
            pytest.fail(f"리소스 정리 실패: {res.text}")
        


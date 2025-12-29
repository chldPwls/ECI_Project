import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from src.api.api_method import api_get, api_post, api_patch, api_delete
import time
import logging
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

# @pytest.fixture(scope="function")
# def resource_manager(api_base_url, api_headers):
#     created_resources = []
    
#     def create(path, json=None, params=None, raise_on_error=True):
#         res = api_post(
#             api_base_url,
#             path,
#             headers=api_headers,
#             json=json,
#             params=params,
#             raise_on_error=raise_on_error   # 추가 부분
#         )
#         status_code = res.status_code
#         resource_id = res.json()

#         if status_code == 200 and "id" in resource_id:       # 생성이 성공한 경우에만 티어다운, 생성 안된거는 티어다운x
#             created_resources.append((path, resource_id))
#         return status_code, resource_id

#     yield create

#     for path, resource in reversed(created_resources):
#         res = api_delete(
#             api_base_url,
#             f"{path}/{resource['id']}",
#             headers=api_headers,
#             raise_on_error=False
#         )

#         if res.status_code not in (200, 404, 409):
#             pytest.fail(f"리소스 정리 실패: {res.text}")

# 로거 설정 (팀의 설정에 따라 수준을 조정하세요)
logger = logging.getLogger(__name__)

@pytest.fixture(scope="function")
def resource_manager(api_base_url, api_headers):
    created_resources = []
    
    def create(path, json=None, params=None, raise_on_error=True):
        res = api_post(api_base_url, path, headers=api_headers, json=json, params=params, raise_on_error=False)
        status_code = res.status_code
        try:
            body = res.json()
        except:
            body = {}
            
        if status_code == 200 and isinstance(body, dict) and "id" in body:
            created_resources.append((path, body))
            
        if raise_on_error and status_code != 200:
            raise AssertionError(f"리소스 생성 실패: {res.text}")
        return status_code, body

    yield create

    # --- 티어다운(Teardown) Silent 버전 ---
    for path, resource in reversed(created_resources):
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            res = api_delete(
                api_base_url,
                f"{path}/{resource['id']}",
                headers=api_headers,
                raise_on_error=False
            )

            # 성공(200, 204)하거나 이미 없는 경우(404) 조용히 넘어감
            if res.status_code in (200, 204, 404):
                break
            
            # 409 Conflict 발생 시에만 내부적으로 대기 (로그는 생략하거나 debug로 남김)
            elif res.status_code == 409:
                retry_count += 1
                time.sleep(1)
            else:
                # 409 이외의 심각한 에러는 나중에 디버깅을 위해 기록만 남김
                logger.error(f"Cleanup failed for {path}/{resource['id']}: {res.status_code}")
                break

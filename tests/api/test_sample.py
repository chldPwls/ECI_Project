# test_sample.py
import requests
from src.utils.token_utils import get_access_token, save_token, build_headers

BASE_URL = "https://portal.gov.elice.cloud/api"


def test_api(driver_logged_in):
    token = get_access_token(driver_logged_in)
    save_token(token, "token.txt") 
    headers = build_headers(token)

    response = requests.get(
        f"{BASE_URL}/user/resource/compute/virtual_machine?sort_by=created_desc&count=100",
        headers=headers
    )
    assert response.status_code == 200
    # 디버깅용 출력
    print("Status:", response.status_code)
    print("BODY:", response.json())
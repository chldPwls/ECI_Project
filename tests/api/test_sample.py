# test_sample.py
import requests

BASE_URL = "https://portal.gov.elice.cloud/api"


def test_api(login):

    response = requests.get(
        f"{BASE_URL}/user/resource/network/network_interface",
        headers=login
    )
    # 디버깅용 출력
    print("Status:", response.status_code)
    print("BODY:", response.json())
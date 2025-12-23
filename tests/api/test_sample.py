# test_sample.py
import requests
from scripts.get_token import get_access_token

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_api(login):
    
    headers = {
        "Authorization": f"Bearer {get_access_token()}",
        "Host": "portal.gov.elice.cloud",
        "Content-Type": "application/json"
    }

    response = requests.get(
        f"{BASE_URL}/user/resource/network/network_interface",
        headers=headers
    )
    #디버깅용 출력
    print("Status:", response.status_code)
    print("BODY:", response.json())
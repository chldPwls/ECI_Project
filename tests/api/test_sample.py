# test_sample.py
import requests

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_api(access_token):
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Host": "portal.gov.elice.cloud",
        "Content-Type": "application/json"
    }

    response = requests.get(
        f"{BASE_URL}/user/resource/network/network_interface",
        headers=headers
    )
    print("Status:", response.status_code)
    print("BODY:", response.json())
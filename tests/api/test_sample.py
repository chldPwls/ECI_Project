import requests

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_api(auth_headers):
    response = requests.get(
        f"{BASE_URL}/user/resource/compute/virtual_machine?sort_by=created_desc&count=100",
        headers=auth_headers
    )
    print("Status:", response.status_code)
    print("BODY:", response.json())

    assert response.status_code == 200

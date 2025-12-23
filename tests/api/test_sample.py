import requests

def test_api(api_base_url, api_headers):
    response = requests.get(
        f"{api_base_url}/user/resource/network/network_interface",
        headers=api_headers
    )
    print("Status:", response.status_code)
    print("BODY:", response.json())
# import requests
# import pytest

# BASE_URL = "https://portal.gov.elice.cloud/api"

# def test_dashboard_get(access_token):
#     headers = {
#         "Authorization": f"Bearer {access_token}",
#         "Host": "portal.gov.elice.cloud",
#         "Content-Type": "application/json"
#     }

#     response = requests.get(
#         f"{BASE_URL}/user/resource/storage/object_storage?filter_status=activated&count=50",
#         headers=headers
#     )
#     print("Status:", response.status_code)
#     print("BODY:", response.json())
#     assert response.status_code == 200, f"dashboard status code {response.status_code}"

# def test_dashboard_(access_token):
#     headers = {
#         "Authorization": f"Bearer {access_token}",
#         "Host": "portal.gov.elice.cloud",
#         "Content-Type": "application/json"
#     }

#     response = requests.get(
#         f"{BASE_URL}/user/resource/storage/object_storage?filter_status=activated&count=50",
#         headers=headers
#     )
#     print("Status:", response.status_code)
#     print("BODY:", response.json())
#     assert response.status_code == 200, f"dashboard status code {response.status_code}"
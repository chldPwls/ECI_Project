import requests
from src.api.logic import ensure_network, ensure_subnet
from src.api.api_method import api_get, api_post, api_patch, api_delete


def test_networkinterface_get(api_base_url, api_headers):
    network_id = ensure_network(api_base_url, api_headers)
    subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    
    response = api_get(api_base_url, "/user/resource/network/network_interface", headers=api_headers)
    assert response.status_code == 200
    
def test_networkinterface_post(api_base_url, api_headers):
    network_id = ensure_network(api_base_url, api_headers)
    subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    
    response = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        json={
            "name": "test_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_id,
            "dr": False
        }
    )
    assert response.status_code == 200
#TC-NETWORK-API-001
# def test_networkinterface_api(api_base_url, api_headers):
    
#     network_id = ensure_network(api_base_url, api_headers)
#     subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    
    
#     test_interface_get = requests.get(
#         f"{api_base_url}/user/resource/network/network_interface",
#         headers=api_headers
#     )
#     assert test_interface_get.status_code == 200

#     test_interface_post = requests.post(
#         f"{api_base_url}/user/resource/network/network_interface",
#         headers=api_headers,
#         json={"name":"test_04",
#             "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
#             "attached_subnet_id":subnet_id,
#             "dr":False}
#     )
#     assert test_interface_post.status_code == 200
#     interfaceID = test_interface_post.json()["id"]
    
#     test_interface_specific_get = requests.get(
#         f"{api_base_url}/user/resource/network/network_interface/{interfaceID}",
#         headers=api_headers
#     )
#     assert test_interface_specific_get.status_code == 200

#     test_interface_specific_patch = requests.patch(
#         f"{api_base_url}/user/resource/network/network_interface/{interfaceID}",
#         headers=api_headers,
#         json={"name":"test_04_modified"}
#     )
#     assert test_interface_specific_patch.status_code == 200

#     test_interface_delete = requests.delete(
#         f"{api_base_url}/user/resource/network/network_interface/{interfaceID}",
#         headers=api_headers
#     )
#     print(test_interface_delete.json())
#     assert test_interface_delete.status_code == 200 
    
# #TC-NETWORK-API-002   
# def test_networksubnet_api(api_base_url, api_headers):
    
#     network_id = ensure_network(api_base_url, api_headers)
#     subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    
#     test_subnet_get = requests.get(
#         f"{api_base_url}/user/resource/network/subnet",
#         headers=api_headers
#     )
#     assert test_subnet_get.status_code == 200

#     test_subnet_post = requests.post(
#         f"{api_base_url}/user/resource/network/subnet",
#         headers=api_headers,
#         json={"name":"test_04_subnet_post",
#             "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
#             "purpose":"virtual_machine",
#             "network_gw":"192.168.0.1/24",
#             "attached_network_id": network_id
#      }
#     )
    
#     assert test_subnet_post.status_code == 200
#     subnetID = test_subnet_post.json()["id"]

#     test_subnet_specific_get = requests.get(
#         f"{api_base_url}/user/resource/network/subnet/{subnetID}",
#         headers=api_headers
#     )
#     assert test_subnet_specific_get.status_code == 200

#     test_subnet_specific_patch = requests.patch(
#         f"{api_base_url}/user/resource/network/subnet/{subnetID}",
#         headers=api_headers,
#         json={"name": "test_04_subnet_post_modified"}
#     )
#     assert test_subnet_specific_patch.status_code == 200

#     test_subnet_delete = requests.delete(
#         f"{api_base_url}/user/resource/network/subnet/{subnetID}",
#         headers=api_headers
#     )
#     print(test_subnet_delete.json())
#     assert test_subnet_delete.status_code == 200
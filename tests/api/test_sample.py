# import requests
# from src.api.logic import ensure_network, ensure_subnet


            
#     #TC-NETWORK-API-001
# def test_networkinterface_api(api_base_url, api_headers):
    
#     TC_001 = requests.get(
#         f"{api_base_url}/user/resource/network/network_interface",
#         headers=api_headers
#     )
#     print(TC_001.json()[0])
#     assert TC_001.status_code == 200
    
#     TC_002 = requests.post(
#         f"{api_base_url}/user/resource/network/network_interface",
#         headers=api_headers,
#         json={"name":"test_04",
#             "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
#             "attached_subnet_id":essential_subnet.json().get("id"),
#             "dr":False}
#     )
#     assert TC_002.status_code == 200
    
#     TC_003 = requests.get(
#         f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get('id')}",
#         headers=api_headers
#     )
#     assert TC_003.status_code == 200

#     TC_004 = requests.patch(
#         f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get('id')}",
#         headers=api_headers,
#         json={"name":"test_04_modified"}
#     )
#     assert TC_004.status_code == 200
    
#     TC_005 = requests.delete(
#         f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get ('id')}",
#         headers=api_headers
#     )
#     print(TC_005.json())
#     assert TC_005.status_code == 200 

import requests


def test_api(api_base_url, api_headers):
    # 네트워크,서브넷 사전 조건 확인
    network_condition = requests.get(f"{api_base_url}/user/resource/network/virtual_network", headers=api_headers)
    assert network_condition.status_code == 200
    network_data = network_condition.json()

    if network_data["name"] != "test_04_network":
        essential_network = requests.post(
            f"{api_base_url}/user/resource/network/virtual_network",
            headers=api_headers,
            json={"name":"test_04_network",
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "network_cidr":"192.168.0.0/16"}
        )
        print(essential_network.json())
        
        subnet_condition = requests.get(f"{api_base_url}/user/resource/network/subnet", headers=api_headers)
        subnet_data = subnet_condition.json()
        if subnet_data["name"] != "test_04_subnet":
            essential_subnet = requests.post(
                f"{api_base_url}/user/resource/network/subnet",
                headers=api_headers,
                json={"name":"test_04_subnet",
                    "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                    "purpose":"virtual_machine",
                    "network_gw":"192.168.0.1/24",
                    "attached_network_id":essential_network.json().get("id")}
            )
            assert essential_subnet.status_code == 200
            

       
        
    #TC-NETWORK-API-001
def test_networkinterface_api(api_base_url, api_headers, essential_subnet):
    
    TC_001 = requests.get(
        f"{api_base_url}/user/resource/network/network_interface",
        headers=api_headers
    )
    assert TC_001.status_code == 200
    
    TC_002 = requests.post(
        f"{api_base_url}/user/resource/network/network_interface",
        headers=api_headers,
        json={"name":"test_04",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id":essential_subnet.json().get("id"),
            "dr":False}
    )
    assert TC_002.status_code == 200
    
    TC_003 = requests.get(
        f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get('id')}",
        headers=api_headers
    )
    assert TC_003.status_code == 200

    TC_004 = requests.patch(
        f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get('id')}",
        headers=api_headers,
        json={"name":"test_04_modified"}
    )
    assert TC_004.status_code == 200
    
    TC_005 = requests.delete(
        f"{api_base_url}/user/resource/network/network_interface/{TC_002.json().get ('id')}",
        headers=api_headers
    )
    print(TC_005.json())
    assert TC_005.status_code == 200 
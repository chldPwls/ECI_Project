import requests

def find_by_name(items, name):
    return next((i for i in items if i["name"] == name), None)

def find_by_tag(items, tag):
    return next((i for i in items if i["tags"] == tag), None)

def ensure_network(api_base_url, headers):
    res = requests.get(f"{api_base_url}/user/resource/network/virtual_network", headers=headers)
    assert res.status_code == 200

    data = res.json()
    network = find_by_name(data, "test_04_network")

    if network:
        return network["id"]
    else:     
        create = requests.post(
            f"{api_base_url}/user/resource/network/virtual_network",
            headers=headers,
            json={
                "name": "test_04_network",
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "network_cidr": "192.168.0.0/16"
            }
        )
        assert create.status_code == 200
        return create.json()["id"]

def ensure_subnet(api_base_url, headers, network_id):
    res = requests.get(f"{api_base_url}/user/resource/network/subnet", headers=headers)
    assert res.status_code == 200
    
    data = res.json()
    subnet = find_by_name(data, "test_04_subnet")
    
    if subnet:
        return subnet["id"]
    else:
        create = requests.post(
            f"{api_base_url}/user/resource/network/subnet",
            headers=headers,
            json={
                "name": "test_04_subnet",
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "purpose": "virtual_machine", #다른 옵션 있음
                "network_gw": "192.168.0.1/24",
                "attached_network_id": network_id
            }
        )
        assert create.status_code == 200
        return create.json()["id"]

def get_id_by_name(api_base_url, path, headers, name):
    res = requests.get(f"{api_base_url}{path}", headers=headers)
    assert res.status_code == 200
    
    data = res.json()
    interface = find_by_name(data, name)

    if interface:
        return interface["id"]
    else:
        raise ValueError(f"Interface with name {name} not found.")

def get_id_by_tag(api_base_url, path, headers, tag):
    res = requests.get(f"{api_base_url}{path}", headers=headers)
    assert res.status_code == 200
    
    data = res.json()
    interface = find_by_tag(data, tag)

    if interface:
        return interface["id"]
    else:
        raise ValueError(f"Interface with tag {tag} not found.")
    

import requests
from src.api.api_method import api_get, api_post, api_patch, api_delete



def test_networkinterface_get(api_base_url, api_headers):
    response = api_get(api_base_url, "/user/resource/network/network_interface", headers=api_headers, raise_on_error=False)
    assert response.status_code == 200

def test_networkinterface_post(resource_manager, network_with_subnet):
    network_body, subnet_body = network_with_subnet
    
    interface_code, interface_body = resource_manager(
        path="/user/resource/network/network_interface",
        json={
            "name":"test_interface_04",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id":subnet_body["id"],
            "dr":False}
    )
    assert interface_code == 200
    
def test_networkinterface_specific_get(network_with_interface, api_base_url, api_headers):
    interface_body = network_with_interface

    response = api_get(
        api_base_url,
        f"/user/resource/network/network_interface/{interface_body['id']}",
        headers=api_headers,     
    )
    assert response.status_code == 200

def test_networkinterface_specific_patch(network_with_interface, api_base_url, api_headers):
    interface_body = network_with_interface

    response = api_patch(
        api_base_url,
        f"/user/resource/network/network_interface/{interface_body['id']}",
        headers=api_headers,
        json={"name": "test_04_modified"}
    )
    assert response.status_code == 200
    
def test_networkinterface_delete(network_with_interface, api_base_url, api_headers):
    interface_body = network_with_interface

    response = api_delete(
        api_base_url,
        f"/user/resource/network/network_interface/{interface_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200
    
def test_networksubnet_get(api_base_url, api_headers):
    response = api_get(
        api_base_url,
        "/user/resource/network/subnet",
        headers=api_headers
    )
    assert response.status_code == 200

def test_networksubnet_post(network_with_virtual_network, resource_manager):
    network_body = network_with_virtual_network
    
    subnet_code, subnet_body = resource_manager(
        path="/user/resource/network/subnet",
        json={
            "name": "test_subnet_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "purpose": "virtual_machine",
            "network_gw": "192.168.0.1/24",
            "attached_network_id": network_body["id"],
        }
    )
    assert subnet_code == 200

def test_networksubnet_specific_get(api_base_url, api_headers, network_with_subnet):
    network_body, subnet_body = network_with_subnet
        
    response = api_get(
        api_base_url,
        f"/user/resource/network/subnet/{subnet_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200

def test_networksubnet_specific_patch(api_base_url, api_headers, network_with_subnet):
    network_body, subnet_body = network_with_subnet
    response = api_patch(
        api_base_url,
        f"/user/resource/network/subnet/{subnet_body['id']}",
        headers=api_headers,
        json={"name": "test_network_subnet_04_modified"}
    )
    assert response.status_code == 200

    
def test_networksubnet_specific_delete(api_base_url, api_headers, network_with_subnet):
    network_body, subnet_body = network_with_subnet

    response = api_delete(
        api_base_url,
        f"/user/resource/network/subnet/{subnet_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200

def test_virtualnetwork_get(api_base_url, api_headers):
    get = api_get(
        api_base_url,
        "/user/resource/network/virtual_network",
        headers=api_headers
    )
    assert get.status_code == 200
    
def test_virtualnetwork_post(resource_manager):
    virtual_code, virtual_body = resource_manager(
        path="/user/resource/network/virtual_network",
        json={
            "name":"virtual_network_test_04",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "network_cidr":"192.168.0.0/16"}
    )
    assert virtual_code == 200

def test_virtualnetwork_specific_get(api_base_url, api_headers, network_with_virtual_network):
    network_body = network_with_virtual_network
    
    response = api_get(
        api_base_url,
        f"/user/resource/network/virtual_network/{network_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200  

def test_virtualnetwork_specific_patch(api_base_url, api_headers, network_with_virtual_network):
    network_body = network_with_virtual_network

    response = api_patch(
        api_base_url,
        f"/user/resource/network/virtual_network/{network_body['id']}",
        headers=api_headers,
        json={"name": "virtual_network_test_04_modified"}
    )
    assert response.status_code == 200
    
def test_virtualnetwork_delete(api_base_url, api_headers, network_with_virtual_network):
    network_body = network_with_virtual_network

    response = api_delete(
        api_base_url,
        f"/user/resource/network/virtual_network/{network_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200

def test_ip_get(api_base_url, api_headers):
    response = api_get(
        api_base_url,
        "/user/resource/network/public_ip",
        headers=api_headers
    )
    assert response.status_code == 200

def test_ip_post(resource_manager):
    ip_code, ip_body = resource_manager(
        path="/user/resource/network/public_ip",
        json={
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "dr": False
        }
    )
    assert ip_code == 200

def test_ip_specific_get(network_with_ip, api_base_url, api_headers):
    ip_body = network_with_ip
    response = api_get(
        api_base_url,
        f"/user/resource/network/public_ip/{ip_body['id']}",
        headers=api_headers
    )
    assert response.status_code == 200

def test_ip_specific_patch(network_with_ip,  api_base_url, api_headers, network_with_interface):
    interface_body = network_with_interface
    ip_body = network_with_ip
    
    response = api_patch(
        api_base_url,
        f"/user/resource/network/public_ip/{ip_body['id']}",
        headers=api_headers,
        json={"name": "test_ip_04_modified"}
    )
    
    # 교체할 네트워크 인터페이스
    body, interface_id = resource_manager(
        method="post",
        path="/user/resource/network/network_interface",
        json={
            "name": "test_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_id,
            "dr": False
        }
    )
    # 공인 IP에 네트워크 인터페이스 연결
    patch = api_patch(
        api_base_url,
        f"/user/resource/network/public_ip/{ip_id}",
        headers=api_headers,
        json={"attached_network_interface_id": interface_id}
    )
    assert patch.status_code == 200
    
    # 정리: 연결 해제
    patch_cleanup = api_patch(
        api_base_url,
        f"/user/resource/network/public_ip/{ip_id}",
        headers=api_headers,
        json={"attached_network_interface_id": None}
    )
    assert patch_cleanup.status_code == 200
         
def test_no_header(api_base_url, api_headers):
    response = api_get(api_base_url, "/user/resource/network/network_interface", raise_on_error=False)
    assert response.status_code == 401
    
def test_wrong_jsonformat(api_base_url, api_headers):
    
    subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    network_id = ensure_network(api_base_url, api_headers)
    
    response = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        raise_on_error=False,
        json={
            "name":"test_04",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0}",
            "attached_subnet_id": subnet_id,
            "dr":False
            }
    )
    assert response.status_code == 422
    
    
def test_missing_required_field(api_base_url, api_headers):
    

    response = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        raise_on_error=False,
        json={
            "name":"test_04",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": "",
            "dr":False}
    )
    assert response.status_code == 422
    
def test_duplicate_name(api_base_url, api_headers):
    network_id = ensure_network(api_base_url, api_headers)
    subnet_id = ensure_subnet(api_base_url, api_headers, network_id)
    
    response1 = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        raise_on_error=False,
        json={
            "name":"test_04_duplicate",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_id,
            "dr":False}
    )
    assert response1.status_code == 200
    
    response2 = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        raise_on_error=False,
        json={
            "name":"test_04_duplicate",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_id,
            "dr":False}
    )
    assert response2.status_code == 400 or 409
    
    

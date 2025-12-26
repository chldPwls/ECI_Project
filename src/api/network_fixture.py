import pytest

@pytest.fixture(scope="function")
def network_with_subnet(resource_manager):
    # 1. virtual network 생성
    network_code, network_body = resource_manager(
        path="/user/resource/network/virtual_network",
        json={
            "name": "test_virtual_network_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "network_cidr": "192.168.0.0/16",
        }
    )
    assert network_code == 200

    # 2. subnet 생성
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

    # 3. 테스트에 필요한 최소 정보만 반환
    return network_body, subnet_body

@pytest.fixture(scope="function")
def network_with_interface(resource_manager):
     # 1. virtual network 생성
    network_code, network_body = resource_manager(
        path="/user/resource/network/virtual_network",
        json={
            "name": "test_virtual_network_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "network_cidr": "192.168.0.0/16",
        }
    )
    assert network_code == 200
    # 2. subnet 생성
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
    
    interface_code, interface_body = resource_manager(
        path="/user/resource/network/network_interface",
        json={
            "name": "test_interface_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_body["id"],
            "dr": False,
        }
    )
    assert interface_code == 200

    return interface_body

@pytest.fixture(scope="function")
def network_with_virtual_network(resource_manager):
    network_code, network_body = resource_manager(
        path="/user/resource/network/virtual_network",
        json={
            "name": "test_virtual_network_04",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "network_cidr": "192.168.0.0/16",
        }
    )
    assert network_code == 200
    return network_body

@pytest.fixture(scope="function")
def network_with_ip(resource_manager):
    ip_code, ip_body = resource_manager(
        path="/user/resource/network/public_ip",
        json={
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "dr": False
        }
    )
    assert ip_code == 200
    return ip_body


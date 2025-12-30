from src.api.api_method import api_post,api_get
from tests.conftest import *
import csv
import time

def wait_until_block_storage_prepared(block_id, api_base_url, api_headers, timeout=120, interval=3):
    start = time.time()

    while time.time() - start < timeout:
        res = api_get(
            api_base_url,
            f"/user/resource/storage/block_storage/{block_id}",
            headers=api_headers
        )
        data = res.json()
        last = data["status"]
        if last == "prepared":
            return data
        time.sleep(interval)

    raise AssertionError(f"block_storage가 prepared가 안 됨. last_status={last}")


net = api_post(
    api_base_url,
    "/user/resource/network/virtual_network",
    headers=api_headers,
    json={
        "name": "performance_test_virtual_network_04",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "network_cidr": "192.168.0.0/16",
    }
)
net_id = net.json()["id"]

subnet = api_post(
    api_base_url,
    "/user/resource/network/subnet",
    headers=api_headers,
    json={
        "name": "performance_test_subnet_04",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "purpose": "virtual_machine",
        "attached_network_id": net_id,
        "network_gw": "192.168.0.1/24",
    }
)
subnet_id = subnet.json()["id"]

count = 3
filed = []

for i in range(count):
    block_storage = api_post(
        api_base_url,
        "/user/resource/storage/block_storage",
        headers=api_headers,
        json = {
            "dr": False,
            "name": f"performance_test_block_storage_04_{i}",
            "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
            "size_gib": 30,
            "snapshot_id": None,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        }
    )
    network_interface = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        json={
            "name": f"performance_test_interface_04_{i}",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "attached_subnet_id": subnet_id,
            "dr": False,
        }
    )

    block_storage_id = block_storage.json()["id"]
    wait_until_block_storage_prepared(block_storage_id, api_base_url, api_headers)
    network_interface_id = network_interface.json()["id"]

    filed.append({"net_id": net_id, "subnet_id": subnet_id, "block_storage_id": block_storage_id, "network_interface_id": network_interface_id})

with open("performance_test_resources.csv", "w") as f:
    writer = csv.DictWriter(f, fieldnames=["net_id", "subnet_id", "block_storage_id", "network_interface_id"])
    writer.writeheader()
    writer.writerows(filed)

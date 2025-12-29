import requests
import src.utils.object_generate_names as random
import src.api.api_method as api
from src.api.block_storage_fixture import post_block_storage
    
def test_block_storage_get(api_base_url, api_headers):
    response = api.api_get(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage?skip=0&count=20",
        headers=api_headers,
    )
    assert response.status_code == 200, f"블록 스토리지 조회 실패:{response.status_code}"

def test_block_storage_post(resource_manager):
    status, block_id = post_block_storage(resource_manager)
    assert block_id & status == 200, f"블록 스토리지 생성 실패:{status}"
    
def test_block_storage_post(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": None,
        "size_gib": 10,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    response = api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
    )

    assert response.status_code == 200, f"블록 스토리지 생성 실패:{response.status_code}"
    
def test_block_storage_missing_required_fields(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": "",
        "image_id": None,
        "size_gib": "",
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    response = api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )
    assert response.status_code == 422, f"블록 스토리지 필수 입력 누락 유효성 검사 실패: {response.status_code}"
    
def test_block_storage_range_value(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": None,
        "size_gib": 9,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    response=api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )
    print("STATUS:", response.status_code)
    print("BODY:", response.json())
    assert response.status_code == 422, f"블록 스토리지 범위값 유효성 검사 실패: {response.status_code}"
    
def test_block_storage_duplicate_name(resource_manager, api_base_url, api_headers):
    status, block_id, name = post_block_storage(resource_manager)
    assert status == 200 and block_id, f"블록 스토리지 생성 실패:{status}"
    
    payload = {
        "dr": False,
        "name": name,
        "image_id": None,
        "size_gib": 10,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    response = api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
    )
    
    print(response.status_code)
    assert response.status_code == 422, f"블록 스토리지 생성 실패:{response.status_code}"
    
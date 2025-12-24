import requests
import src.utils.object_generate_names as random
import src.api.api_method as api
    
def test_block_storage_get(api_base_url, api_headers):
    r = api.api_get(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage?skip=0&count=20",
        headers=api_headers,
    )
    print("STATUS:", r.status_code)
    print("BODY:", r.json())
    
def test_block_storage_post(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": None,
        "size_gib": 10,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
    )
    
def test_block_storage_missing_required_fields(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": "",
        "image_id": None,
        "size_gib": "",
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    r=api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )
    assert r.status_code != 200
    
def test_block_storage_(api_base_url, api_headers):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": None,
        "size_gib": 11,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }
    
    r=api.api_post(
        base_url=api_base_url,
        path="/user/resource/storage/block_storage",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )
    assert r.status_code == 422
    

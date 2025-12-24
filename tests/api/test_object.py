import requests
import pytest
import random
import src.utils.object_generate_names as name_gen

# class TestDashboard:
def test_dashboard_get(api_base_url, api_headers):

    params = {
        "filter_status": "activated",
        "count": 50
    }

    response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage", params=params,
        headers=api_headers
    )
    body = response.json()

    assert response.status_code == 200, f"dashboard status code {response.status_code}"
    
    assert isinstance(body, list), "응답이 리스트 형태가 아님"

    assert len(body) <= 50, "항목 50개 초과"

    for bucket in body:
        assert "id" in bucket, "'id' 키가 존재하지 않습니다"
        assert "name" in bucket, "'name' 키가 존재하지 않습니다"
        assert bucket.get("status") == "activated", f"status 값이 'activated'가 아닙니다: {bucket.get('status')}"
    
    # if body:
    #     bucket = body[0]
    #     assert "id" in bucket
    #     assert "name" in bucket
    #     assert bucket["status"] == "activated"

def test_dashboard_count_error(api_base_url, api_headers):
    params = {
        "filter_status": "activated",
        "count": 101
    }

    response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage", params=params,
        headers=api_headers
    )
    body = response.json()

    assert response.status_code == 422, f"count error code {response.status_code}"
    assert body["code"] == "invalid_parameters"

def test_bucket_list_get(api_base_url, api_headers):
    response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage?count=50",
        headers=api_headers
    )
    
    body = response.json()

    assert response.status_code == 200, f"dashboard status code {response.status_code}"
    
    assert isinstance(body, list), "응답이 리스트 형태가 아님"

    assert len(body) <= 50, "항목 50개 초과"

    for bucket in body:
        assert "id" in bucket, "'id' 키 없음"
        assert "name" in bucket, "'name' 키 없음"
        assert bucket.get("status") == "activated", f"status 값이 'activated'가 아닙니다: {bucket.get('status')}"


def test_bucket_post(api_base_url, api_headers):
    payload = {
        "name": name_gen.generate_bucket_name(),
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib":10,
        "tags":{"description":"변경값"}
    }

    response = requests.post(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers,
        json = payload
    )
    
    body = response.json()
    assert response.status_code == 200, f"dashboard status code {response.status_code}"
    assert "id" in body, "'id' 키 없음"

def test_bucket_name_duplicated_error(api_base_url, api_headers):
    # 바로 만들어서 만든 버킷으로 동작 시키면 더 독립적으로 수행 가능!
    response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers
    )
    assert response.status_code == 200, "버킷 리스트 조회 실패"
    body = response.json()

    existing_bucket_name = None
    for bucket in body:
        if bucket["name"].startswith("team4"):
            existing_bucket_name = bucket["name"]
            break
    assert existing_bucket_name is not None, "team4로 시작하는 기존 버킷 없음"

    payload = {
        "name": existing_bucket_name,
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib":10,
        "tags":{"description":"변경값"}
    }

    response = requests.post(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers,
        json = payload
    )
    assert response.status_code == 409, f"bucket name duplicated code: {response.status_code}"

@pytest.mark.parametrize("invalid_name", [
    "한글" + name_gen.generate_bucket_name(),          
    "name with space", 
    "~name!^_^", 
    "a"*257, 
    "" 
])
def test_bucket_post_validation_name(api_base_url, api_headers, invalid_name):
    payload = {
        "name": invalid_name,
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib":10,
        "tags":{"description":"변경값"}
    }

    response = requests.post(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers,
        json = payload
    )    
    assert response.status_code == 422, f"bucket name validation code: {response.status_code}, '{invalid_name}' did not return 422"

def test_bucket_post_validation_size_gib(api_base_url, api_headers):
    size = random.randint(1, 9)
    payload = {
        "name": name_gen.generate_bucket_name(),
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib":size,
        "tags":{"description":"변경값"}
    }

    response = requests.post(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers,
        json = payload
    )
    assert response.status_code == 422, f"bucket size validation code: {response.status_code}, '{size}' did not return 422"

def test_bucket_detail_get(api_base_url, api_headers):
    # 상세 조회할 버킷의 id 값을 불러와서 url 뒤에 /{id} 넣어야 함
    response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage",
        headers=api_headers
    )
    assert response.status_code == 200, "버킷 리스트 조회 실패"
    body = response.json()

    existing_bucket_id = None
    for bucket in body:
        if bucket["name"].startswith("team4"):
            existing_bucket_id = bucket["id"]
            break
    assert existing_bucket_id is not None, "team4로 시작하는 기존 버킷 없음"
    
    detail_response = requests.get(
        f"{api_base_url}/user/resource/storage/object_storage/{existing_bucket_id}", 
        headers=api_headers
    )
    assert detail_response.status_code == 200, f"버킷 상세 조회 실패 {response.status_code}"

    detail_body = detail_response.json()
    
    assert isinstance(detail_body, dict), "응답이 dict 형태가 아님"
    # id 값과 불러온 데이터의 id 값이 동일한지 assert 문 입력

    assert detail_body["id"] == existing_bucket_id, "id 값이 요청한 id와 다름"
    assert "name" in detail_body, "'name' 키가 존재하지 않습니다"
    assert detail_body.get("status") == "activated", (f"status 값이 'activated'가 아닙니다: {detail_body.get('status')}")
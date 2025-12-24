import requests
import pytest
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

def test_get_bucket_list(api_base_url, api_headers):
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


def test_post_bucket(api_base_url, api_headers):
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

def test_post_duplicated_name_bucket(api_base_url, api_headers):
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
    assert response.status_code == 409, f"duplicated name code {response.status_code}"
import os
import time
import uuid
import pytest
import requests
from src.api.api_method import api_get, api_post, api_patch, api_delete
from src.api.logic import ensure_network, ensure_subnet
from src.api.compute_fixture import vm_post, cluster_post
from src.api.network_fixture import network_with_interface
from src.api.block_storage_fixture import post_block_storage

  


# def wait_until(predicate, timeout=180, interval=3, desc="condition"):
#     end = time.time() + timeout
#     last_exc = None
#     while time.time() < end:
#         try:
#             if predicate():
#                 return True
#         except Exception as e:
#             last_exc = e
#         time.sleep(interval)
#     if last_exc:
#         raise AssertionError(f"Timeout waiting for {desc}. Last error: {last_exc}")
#     raise AssertionError(f"Timeout waiting for {desc}")


def _json(resp):
    try:
        return resp.json()
    except Exception:
        return {}

def _extract_id(body: dict):
    
    if not isinstance(body, dict):
        return None
    return body.get("id") 

def wait_block_storage_prepared(api_base_url, api_headers, bs_id, timeout=120, interval=3):
    """block_storage 상태가 prepared 될 때까지 대기"""
    end = time.time() + timeout

    last = None
    while time.time() < end:
        res = api_get(api_base_url, f"/user/resource/storage/block_storage/{bs_id}", headers=api_headers)
        data = res.json()
        last = data.get("status")
        if last == "prepared":
            return data
        time.sleep(interval)

    raise AssertionError(f"block_storage가 prepared가 안 됨. last_status={last}, bs_id={bs_id}")

def test_vm_list_get(api_base_url, api_headers):
    resp = api_get(
        api_base_url,
        "/user/resource/compute/virtual_machine?sort_by=created_desc&count=100",
        headers=api_headers,
    )
    assert resp.status_code == 200

def test_vm_post(api_base_url, api_headers, vm_post):
    vm_post_resp_status = vm_post["vm_post_resp_status"]
    assert vm_post_resp_status == 200
    vm_post_resp_body = vm_post["vm_post_resp_body"]
    assert vm_post_resp_body is not None

def test_vm_get(api_base_url, api_headers, vm_post):
    vm_id = vm_post["vm_id"]
    vm_get_resp = api_get(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert vm_get_resp.status_code == 200
    vm_get_body = vm_get_resp.json()
    assert vm_get_body is not None

def test_vm_patch(api_base_url, api_headers, vm_post):
    vm_id = vm_post["vm_id"]
    
    patch_resp = api_patch(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
        json={"name": "team4-patch"},
    )
    assert patch_resp.status_code == 200

def test_vm_delete(api_base_url, api_headers, vm_post):
    vm_id = vm_post["vm_id"]
    
    delete_resp = api_delete(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert delete_resp.status_code in (200, 202, 204)
    assert _json(delete_resp)["status"] == "deleted"

def test_vm_get_invalid_token_returns_403(api_base_url, api_headers):
    bad_headers = dict(api_headers)
    bad_headers["Authorization"] = "Bearer INVALID_TOKEN_123"

    resp = api_get(
        api_base_url,
        "/user/resource/compute/virtual_machine?sort_by=created_desc&count=100",
        headers=bad_headers,
        raise_on_error=False,
    )

    assert resp.status_code in (401, 403), f"예상 외 응답: {resp.status_code}, {resp.text}"
    assert _json(resp).get("code") == "wrong_token_format"

def test_vm_post_missing_name_returns_422(api_base_url, api_headers):
    payload = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id": "abb0fa6a-dcdf-459d-9313-0f51e35e7632",
        "always_on": False,
        "dr": False,
        "username": "user1",
        "password": "securepass9#",
        "on_init_script": "",
    }

    resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )

    assert resp.status_code == 422, f"예상 외 응답: {resp.status_code}, {resp.text}"

def test_vm_post_invalid_username_returns_422(api_base_url, api_headers):
    payload = {
        "name": "test-vm-invalid-username",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id": "abb0fa6a-dcdf-459d-9313-0f51e35e7632",
        "always_on": False,
        "dr": False,
        "username": "invalid username!",  # 공백 및 특수문자 포함
        "password": "securepass9#",
        "on_init_script": "",
    }

    resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )

    assert resp.status_code == 422, f"예상 외 응답: {resp.status_code}, {resp.text}"

def test_vm_post_weak_password_returns_409(api_base_url, api_headers):
    payload = {
        "name": "test-vm-weak-password",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id": "abb0fa6a-dcdf-459d-9313-0f51e35e7632",
        "always_on": False,
        "dr": False,
        "username": "user1",
        "password": "123",  # 너무 약한 비밀번호
        "on_init_script": "",
    }

    resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine",
        headers=api_headers,
        json=payload,
        raise_on_error=False,
    )

    assert resp.status_code == 409, f"예상 외 응답: {resp.status_code}, {resp.text}"
    
def test_vm_allocation_post_and_delete(api_base_url, api_headers, vm_post):
    vm_id = vm_post["vm_id"]
    

    # VM 실행 POST
    alloc_resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine_allocation",
        headers=api_headers,
        json={"machine_id": vm_id, "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"},
    )
    assert alloc_resp.status_code in (200, 201, 202, 204)

    
    alloc_body = _json(alloc_resp)
    alloc_id = alloc_body.get("id")
    assert alloc_id, f"할당 응답에서 id를 못 찾음: {alloc_body}"
    
    # vm 실행 중지 DELETE
    alloc_del_resp = api_delete(
        api_base_url,
        f"/user/resource/compute/virtual_machine_allocation/{alloc_id}",
        headers=api_headers,
    )
    assert alloc_del_resp.status_code in (200, 202, 204)
    alloc_del_body = _json(alloc_del_resp)
    assert alloc_del_body is not None

def test_cluster_post(api_base_url, api_headers, cluster_post):
    cluster_post_resp_status = cluster_post["cluster_post_resp_status"]
    assert cluster_post_resp_status == 200
    cluster_post_resp_body = cluster_post["cluster_post_resp_body"]
    assert cluster_post_resp_body is not None

def test_cluster_get(api_base_url, api_headers, cluster_post):
    cluster_id = cluster_post["cluster_id"]
    cluster_get_resp = api_get(
        api_base_url,
        f"/user/resource/compute/virtual_cluster/{cluster_id}",
        headers=api_headers,
    )
    assert cluster_get_resp.status_code == 200
    cluster_get_body = cluster_get_resp.json()
    assert cluster_get_body is not None

def test_cluster_patch(api_base_url, api_headers, cluster_post):
    cluster_id = cluster_post["cluster_id"]
    
    patch_resp = api_patch(
        api_base_url,
        f"/user/resource/compute/virtual_cluster/{cluster_id}",
        headers=api_headers,
        json={"name": "team4-cluster-patch"},
    )
    assert patch_resp.status_code == 200

def test_cluster_delete(api_base_url, api_headers, cluster_post):
    cluster_id = cluster_post["cluster_id"]
    
    delete_resp = api_delete(
        api_base_url,
        f"/user/resource/compute/virtual_cluster/{cluster_id}",
        headers=api_headers,
    )
    assert delete_resp.status_code in (200, 202, 204)
    assert _json(delete_resp)["status"] == "deleted"

#     # 2) READ (상세 조회)
#     read_resp = api_get(
#         api_base_url,
#         f"/user/resource/compute/virtual_machine/{vm_id}",
#         headers=api_headers,
#     )
#     assert read_resp.status_code == 200

#     read_body = _json(read_resp)
#     # 응답에 필드가 있으면 강하게 검증
#     if isinstance(read_body, dict):
#         if "id" in read_body:
#             assert read_body["id"] == vm_id
#         if "name" in read_body:
#             assert read_body["name"] == vm_name

#     # 3) UPDATE (PATCH로 name 변경한다고 가정)
#     new_name = f"{vm_name}-renamed"
#     update_payload = {"name": new_name}

#     update_resp = api_patch(
#         api_base_url,
#         f"/user/resource/compute/virtual_machine/{vm_id}",
#         headers=api_headers,
#         json=update_payload,
#     )
#     assert update_resp.status_code in (200, 204)

#     # 업데이트 반영 재조회
#     read2_resp = api_get(
#         api_base_url,
#         f"/user/resource/compute/virtual_machine/{vm_id}",
#         headers=api_headers,
#     )
#     assert read2_resp.status_code == 200

#     read2_body = _json(read2_resp)
#     if isinstance(read2_body, dict) and "name" in read2_body:
#         assert read2_body["name"] == new_name

#     # 4) DELETE
#     delete_resp = api_delete(
#         api_base_url,
#         f"/user/resource/compute/virtual_machine/{vm_id}",
#         headers=api_headers,
#     )
#     assert delete_resp.status_code in (200, 202, 204)

#     # 삭제 검증(soft delete): GET이 200으로 남고 status=deleted, deleted timestamp가 찍힘
#     r = requests.get(
#         f"{api_base_url}/user/resource/compute/virtual_machine/{vm_id}",
#         headers=api_headers,
#     )
#     assert r.status_code == 200

#     body = r.json()
#     status = (body.get("status") or "").lower()
#     assert status == "deleted", f"삭제 상태 아님: status={status}, body={body}"
#     assert body.get("deleted"), f"deleted 타임스탬프 없음: body={body}"

# @pytest.fixture(scope="session")    
# def vm_create_post(api_base_url, api_headers):
#     suffix = uuid.uuid4().hex[:8]
#     nic_name = f"team4-nic-{suffix}"
#     vm_name = f"team4-vm-{suffix}"

#     network_id = ensure_network(api_base_url, api_headers)
#     SUBNET_ID = ensure_subnet(api_base_url, api_headers, network_id)

#     # 1) NIC 생성
#     nic_payload = {
#         "name": nic_name,
#         "zone_id": ZONE_ID,
#         "attached_subnet_id": SUBNET_ID,
#         "dr": False,
#     }
#     nic_resp = api_post(
#         api_base_url,
#         "/user/resource/network/network_interface",
#         headers=api_headers,
#         json=nic_payload,
#     )
#     nic_body = _json(nic_resp)
#     nic_id = nic_body.get("id") 
#     assert nic_id, f"NIC 생성 응답에서 id를 못 찾음: {nic_body}"

#     # 2) VM 생성 (POST 검증 핵심)
#     vm_payload = {
#         "name": vm_name,
#         "zone_id": ZONE_ID,
#         "instance_type_id": INSTANCE_TYPE_ID,
#         "always_on": False,
#         "dr": False,
#         "username": "user1",
#         "password": "securepass9#",
#         "on_init_script": "",
#     }
#     vm_resp = api_post(
#         api_base_url,
#         "/user/resource/compute/virtual_machine",
#         headers=api_headers,
#         json=vm_payload,
#     )

#     # (A) POST 응답 검증
#     assert vm_resp.status_code in (200, 201), f"VM 생성 status 이상: {vm_resp.status_code}, {vm_resp.text}"
#     vm_body = _json(vm_resp)

#     vm_id = vm_body.get("id") 
#     assert vm_id, f"VM 생성 응답에서 id를 못 찾음: {vm_body}"

#     # 4) NIC attach PATCH + 검증
#     api_patch(
#         api_base_url,
#         f"/user/resource/network/network_interface/{nic_id}",
#         headers=api_headers,
#         json={"attached_machine_id": vm_id},
#     )

#     nic_get = api_get(
#         api_base_url,
#         f"/user/resource/network/network_interface/{nic_id}",
#         headers=api_headers,
#     )
#     nic_get_body = _json(nic_get)
#     if "attached_machine_id" in nic_get_body:
#         assert nic_get_body["attached_machine_id"] == vm_id

#     # 5) (옵션) 블록스토리지 attach 검증
#     if BLOCK_STORAGE_ID:
#         api_patch(
#             api_base_url,
#             f"/user/resource/storage/block_storage/{BLOCK_STORAGE_ID}",
#             headers=api_headers,
#             json={"attached_machine_id": vm_id},
#         )
#         bs_get = api_get(
#             api_base_url,
#             f"/user/resource/storage/block_storage/{BLOCK_STORAGE_ID}",
#             headers=api_headers,
#         )
#         bs_body = _json(bs_get)
#         if "attached_machine_id" in bs_body:
#             assert bs_body["attached_machine_id"] == vm_id

#     return vm_id

# def test_vm_allocation_post_runs_and_stop(api_base_url, api_headers, vm_create_post):
#     vm_id = vm_create_post

#     # 실행(할당) POST
#     alloc_resp = api_post(
#         api_base_url,
#         "/user/resource/compute/virtual_machine_allocation",
#         headers=api_headers,
#         json={"machine_id": vm_id, "zone_id": ZONE_ID},
#     )
#     assert alloc_resp.status_code in (200, 201, 202, 204)

#     alloc_body = _json(alloc_resp)
#     alloc_id = alloc_body.get("id")
#     assert alloc_id, f"할당 응답에서 id를 못 찾음: {alloc_body}"

#     # 정지(할당 해제) DELETE
#     alloc_del_resp = api_delete(
#         api_base_url,
#         f"/user/resource/compute/virtual_machine_allocation/{alloc_id}",
#         headers=api_headers,
#     )
#     assert alloc_del_resp.status_code in (200, 202, 204)

#     alloc_del_body = _json(alloc_del_resp)
#     assert alloc_del_body is not None
    

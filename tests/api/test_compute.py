import os
import time
import uuid
import requests
from src.api.api_method import api_get, api_post, api_patch, api_delete

ZONE_ID = os.getenv("ECI_ZONE_ID", "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0")
INSTANCE_TYPE_ID = os.getenv("ECI_INSTANCE_TYPE_ID", "abb0fa6a-dcdf-459d-9313-0f51e35e7632")
SUBNET_ID = os.getenv("ECI_SUBNET_ID", "a5f16be4-e447-4b86-bfe7-ab083c65a43b")
BLOCK_STORAGE_ID = os.getenv("ECI_BLOCK_STORAGE_ID", "9f2fd5f6-ad76-496c-9868-775f01f46869")  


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
    # 응답이 {"id": "..."} 또는 {"virtual_machine_id": "..."} 같은 경우 커버
    if not isinstance(body, dict):
        return None
    return body.get("id") or body.get("virtual_machine_id")


def test_vm_list_get(api_base_url, api_headers):
    resp = api_get(
        api_base_url,
        "/user/resource/compute/virtual_machine?sort_by=created_desc&count=100",
        headers=api_headers,
    )
    assert resp.status_code == 200

    data = resp.json()
    # 예: {"items":[...], "total":...} 이런 형태일 수도 있으니 실제 응답 보고 키만 맞추면 됨
    assert data is not None

def test_virtual_machine_crud(api_base_url, api_headers):
    suffix = uuid.uuid4().hex[:8]
    vm_name = f"vm-crud-{suffix}"

    # 1) CREATE
    create_payload = {
        "name": vm_name,
        "zone_id": ZONE_ID,
        "instance_type_id": INSTANCE_TYPE_ID,
        "always_on": False,
        "dr": False,
        "username": "user1",
        "password": "securepass9#",
        "on_init_script": "",
    }

    create_resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine",
        headers=api_headers,
        json=create_payload,
    )
    assert create_resp.status_code in (200, 201)

    create_body = _json(create_resp)
    vm_id = _extract_id(create_body)
    assert vm_id, f"CREATE 응답에서 vm_id를 못 찾음: {create_body}"

    # 2) READ (상세 조회)
    read_resp = api_get(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert read_resp.status_code == 200

    read_body = _json(read_resp)
    # 응답에 필드가 있으면 강하게 검증
    if isinstance(read_body, dict):
        if "id" in read_body:
            assert read_body["id"] == vm_id
        if "name" in read_body:
            assert read_body["name"] == vm_name

    # 3) UPDATE (PATCH로 name 변경한다고 가정)
    new_name = f"{vm_name}-renamed"
    update_payload = {"name": new_name}

    update_resp = api_patch(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
        json=update_payload,
    )
    assert update_resp.status_code in (200, 204)

    # 업데이트 반영 재조회
    read2_resp = api_get(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert read2_resp.status_code == 200

    read2_body = _json(read2_resp)
    if isinstance(read2_body, dict) and "name" in read2_body:
        assert read2_body["name"] == new_name

    # 4) DELETE
    delete_resp = api_delete(
        api_base_url,
        f"/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert delete_resp.status_code in (200, 202, 204)

    # 삭제 검증(soft delete): GET이 200으로 남고 status=deleted, deleted timestamp가 찍힘
    r = requests.get(
        f"{api_base_url}/user/resource/compute/virtual_machine/{vm_id}",
        headers=api_headers,
    )
    assert r.status_code == 200

    body = r.json()
    status = (body.get("status") or "").lower()
    assert status == "deleted", f"삭제 상태 아님: status={status}, body={body}"
    assert body.get("deleted"), f"deleted 타임스탬프 없음: body={body}"

    
def test_vm_create_post_and_verify(api_base_url, api_headers):
    suffix = uuid.uuid4().hex[:8]
    nic_name = f"team4-nic-{suffix}"
    vm_name = f"team4-vm-{suffix}"

    # 1) NIC 생성
    nic_payload = {
        "name": nic_name,
        "zone_id": ZONE_ID,
        "attached_subnet_id": SUBNET_ID,
        "dr": False,
    }
    nic_resp = api_post(
        api_base_url,
        "/user/resource/network/network_interface",
        headers=api_headers,
        json=nic_payload,
    )
    nic_body = _json(nic_resp)
    nic_id = nic_body.get("id") or nic_body.get("network_interface_id")
    assert nic_id, f"NIC 생성 응답에서 id를 못 찾음: {nic_body}"

    # 2) VM 생성 (POST 검증 핵심)
    vm_payload = {
        "name": vm_name,
        "zone_id": ZONE_ID,
        "instance_type_id": INSTANCE_TYPE_ID,
        "always_on": False,
        "dr": False,
        "username": "user1",
        "password": "securepass9#",
        "on_init_script": "",
    }
    vm_resp = api_post(
        api_base_url,
        "/user/resource/compute/virtual_machine",
        headers=api_headers,
        json=vm_payload,
    )

    # (A) POST 응답 검증
    assert vm_resp.status_code in (200, 201), f"VM 생성 status 이상: {vm_resp.status_code}, {vm_resp.text}"
    vm_body = _json(vm_resp)

    vm_id = vm_body.get("id") or vm_body.get("virtual_machine_id")
    assert vm_id, f"VM 생성 응답에서 id를 못 찾음: {vm_body}"

    # # (B) 요청값 반영 1차 검증(응답에 필드가 있을 때만)
    # if "name" in vm_body:
    #     assert vm_body["name"] == vm_name
    # if "zone_id" in vm_body:
    #     assert vm_body["zone_id"] == ZONE_ID

    # # 3) GET으로 실제 생성 확인(비동기라 폴링)
    # def vm_is_ready():
    #     r = api_get(
    #         api_base_url,
    #         f"/user/resource/compute/virtual_machine/{vm_id}",
    #         headers=api_headers,
    #     )
    #     body = json_of(r)
    #     status = (body.get("status") or body.get("state") or "").lower()
    #     return status in ("running", "active", "available")  # 실제 값에 맞게 조정

    # wait_until(vm_is_ready, timeout=180, interval=3, desc="VM ready")

    # 4) NIC attach PATCH + 검증
    api_patch(
        api_base_url,
        f"/user/resource/network/network_interface/{nic_id}",
        headers=api_headers,
        json={"attached_machine_id": vm_id},
    )

    nic_get = api_get(
        api_base_url,
        f"/user/resource/network/network_interface/{nic_id}",
        headers=api_headers,
    )
    nic_get_body = _json(nic_get)
    if "attached_machine_id" in nic_get_body:
        assert nic_get_body["attached_machine_id"] == vm_id

    # 5) (옵션) 블록스토리지 attach 검증
    if BLOCK_STORAGE_ID:
        api_patch(
            api_base_url,
            f"/user/resource/storage/block_storage/{BLOCK_STORAGE_ID}",
            headers=api_headers,
            json={"attached_machine_id": vm_id},
        )
        bs_get = api_get(
            api_base_url,
            f"/user/resource/storage/block_storage/{BLOCK_STORAGE_ID}",
            headers=api_headers,
        )
        bs_body = _json(bs_get)
        if "attached_machine_id" in bs_body:
            assert bs_body["attached_machine_id"] == vm_id



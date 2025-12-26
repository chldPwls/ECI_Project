# compute_fixture.py
import uuid
import pytest

from src.api.api_method import api_get

ZONE_ID = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
INSTANCE_TYPE_ID = "abb0fa6a-dcdf-459d-9313-0f51e35e7632"


@pytest.fixture
def vm_post(resource_manager, api_base_url, api_headers):
    """
    resource_manager로 VM 생성 → 자동 정리(DELETE)는 resource_manager가 처리
    반환: {"vm_id":..., "vm_name":..., "vm": <응답json>}
    """
    suffix = uuid.uuid4().hex[:8]
    vm_name = f"vm-fixture-{suffix}"

    vm_post_resp_status, vm_post_resp_body = resource_manager(
        "/user/resource/compute/virtual_machine",
        json={
            "name": vm_name,
            "zone_id": ZONE_ID,
            "instance_type_id": INSTANCE_TYPE_ID,
            "always_on": False,
            "dr": False,
            "username": "user1",
            "password": "securepass9#",
            "on_init_script": "",
        },
    )

    # resource_manager가 res.json()을 그대로 돌려주니까 vm은 dict라고 가정
    vm_id = vm_post_resp_body.get("id") if isinstance(vm_post_resp_body, dict) else None
    assert vm_id, f"VM 생성 응답에서 id 못 찾음: {vm_post_resp_body}"

    # # (선택) 생성 확인 GET
    # r = api_get(api_base_url, f"/user/resource/compute/virtual_machine/{vm_id}", headers=api_headers)
    # assert r.status_code == 200

    return {"vm_post_resp_status": vm_post_resp_status, "vm_post_resp_body": vm_post_resp_body, "vm_id": vm_id}
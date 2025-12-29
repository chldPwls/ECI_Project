import pytest
import src.utils.object_utils as random

@pytest.fixture(scope="function")
def post_block_storage(resource_manager, return_name=False):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
        "size_gib": 30,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }

    status_code, body = resource_manager(
        "/user/resource/storage/block_storage",
        json=payload,
    )
    name = payload["name"] if return_name else None
    return body

def post_snapshot(create, return_name=False):
    payload = {
        "block_storage_id": "4df3452d-07e8-4bfe-a874-2df672212d61",
        "name": "테스트 스냅샷",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }

    status_code, body = create(
        "/user/resource/storage/block_storage/snapshot",
        json=payload,
    )
    name = payload["name"] if return_name else None
    return status_code, body["id"], name

def post_snapshot_scheduler(create, return_name=False):
    payload = {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name":random._random_suffix(),
        "block_storage_id":"4df3452d-07e8-4bfe-a874-2df672212d61",
        "cron_expression":"2 4 * * *",
        "max_snapshots":7,
        "tags":{}
    }

    status_code, body = create(
        "/user/resource/storage/block_storage/snapshot_scheduler",
        json=payload,
    )
    name = payload["name"] if return_name else None
    return status_code, body["id"], name

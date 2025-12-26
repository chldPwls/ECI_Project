# root/src/api/object_fixture.py
import pytest
import src.utils.object_utils as name_gen
from src.utils.object_utils import *

# OBJECT_PATH = "/user/resource/storage/object_storage"
# USER_PATH = "/user/resource/storage/object_storage/user"
# GRANT_PATH = "/user/resource/storage/object_storage/user_grant"



@pytest.fixture(scope="function")
def object_bucket(resource_manager):
    bucket_name = name_gen.generate_bucket_name()
    status, bucket = resource_manager(
        path = "/user/resource/storage/object_storage",
        json = {
            "name": bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {"description": "pytest bucket"}
        }
    )
    bucket["name"] = bucket_name
    return status, bucket

@pytest.fixture(scope="function")
def object_user(resource_manager, api_base_url, api_headers):
    status, user = resource_manager(
        path = "/user/resource/storage/object_storage/user",
        json = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": name_gen.generate_user_name(),
            "tags": {"team": "user-4team4"}
        }
    )
    activated = wait_for_user_activation(user['id'], api_base_url, api_headers)
    assert activated, "아직 유저 활성화 안됨"
    return status, user

@pytest.fixture(scope="function")
def user_grant(resource_manager, api_base_url, api_headers):
    bucket_name = name_gen.generate_bucket_name()
    _, bucket = resource_manager(
        path = "/user/resource/storage/object_storage",
        json = {
            "name": bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {"description": "pytest bucket"}
        }
    )

    _, user = resource_manager(
        path = "/user/resource/storage/object_storage/user",
        json = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": name_gen.generate_user_name(),
            "tags": {"team": "user-4team4"}
        }
    )
    activated = wait_for_user_activation(user["id"], api_base_url, api_headers)
    assert activated, "아직 유저 활성화 안됨"

    status, grant = resource_manager(
        path = "/user/resource/storage/object_storage/user_grant",
        json = {
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "object_storage_user_id": user["id"],
        "object_storage_id": bucket["id"],
        "permission": "read_only"
        }
    )
    grant = wait_for_grant_activation(grant["id"], api_base_url, api_headers)
    return status, grant

import src.utils.object_generate_names as random

def post_block_storage(create):
    payload = {
        "dr": False,
        "name": random._random_suffix(),
        "image_id": "9e6454a3-8e45-4f8c-89e7-2b156b239898",
        "size_gib": 30,
        "snapshot_id": None,
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
    }

    status_code, body = create(
        "/user/resource/storage/block_storage",
        json=payload,
    )
    return status_code, body["id"], payload["name"]
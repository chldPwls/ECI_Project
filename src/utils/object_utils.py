from datetime import datetime
import random
import string
import time
import requests
from src.api import api_method

def _random_suffix(length=4):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def generate_bucket_name(prefix="team4-bucket"):
    return f"{prefix}-{datetime.now():%Y%m%d}-{_random_suffix()}"

def generate_user_name(prefix="user4"):
    return f"{prefix}-{_random_suffix()}"


def wait_for_user_activation(user_id, api_base_url, api_headers, timeout=30, interval=2):
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        response = requests.get(
            f"{api_base_url}/user/resource/storage/object_storage/user/{user_id}",
            headers=api_headers
        )
        response.raise_for_status()
        user_data = response.json()
        
        if user_data.get("status") == "activated":
            return True
        
        time.sleep(interval)
    
    return False

def wait_for_grant_activation(grant_id, api_base_url, api_headers, timeout=30):
    start = time.time()
    while time.time() - start < timeout:
        status, grant = api_method.api_get(
            api_base_url, f"/user/resource/storage/object_storage/user_grant/{grant_id}",
            headers=api_headers
        )
        if grant["status"] == "activated":
            return grant
        time.sleep(1)
    raise TimeoutError(f"user_grant {grant_id} did not activate within {timeout} seconds")

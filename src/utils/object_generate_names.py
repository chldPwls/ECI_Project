from datetime import datetime
import random
import string

def _random_suffix(length=4):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

def generate_bucket_name(prefix="team4-bucket"):
    return f"{prefix}-{datetime.now():%Y%m%d}-{_random_suffix()}"

def generate_user_name(prefix="user4"):
    return f"{prefix}-{_random_suffix()}"

import pytest
from src.auth.get_token import get_valid_token

# @pytest.fixture(scope="function")
# def login_by_token(driver):
#     token = get_valid_token(driver)

#     driver.get("https://qatrack.elice.io/eci")
#     driver.execute_script(
#         "window.localStorage.setItem('accessToken', arguments[0]);",
#         token
#     )
#     driver.refresh()
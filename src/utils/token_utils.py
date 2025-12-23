import os
from selenium.webdriver.support.ui import WebDriverWait


def get_access_token(driver, timeout=40) -> str:
    """localStorage accessToken이 생길 때까지 기다렸다가 반환"""
    def _fetch(_):
        return driver.execute_script("return window.localStorage.getItem('accessToken');")

    token = WebDriverWait(driver, timeout).until(lambda d: _fetch(d))
    if not token:
        raise RuntimeError("accessToken이 비어있습니다.")
    return token


def save_token(token: str, file_path: str = "token.txt") -> str:
    """토큰을 파일로 저장하고 저장 경로를 반환"""
    abs_path = os.path.abspath(file_path)
    with open(abs_path, "w", encoding="utf-8") as f:
        f.write(token)
    return abs_path


def build_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
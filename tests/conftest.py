import os
import pytest
from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from src.pages.login_page import LoginPage
from src.utils.token_utils import get_access_token, save_token, build_headers

load_dotenv()


@pytest.fixture(scope="session")
def driver():
    """로그인 안 된 '그냥 브라우저'"""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1400,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # 도커/CI면 필요할 수 있음:
    # options.add_argument("--headless=new")

    drv = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    yield drv
    drv.quit()


@pytest.fixture(scope="session")
def driver_logged_in(driver):
    """로그인까지 완료된 브라우저 (UI 테스트용)"""
    user = os.getenv("ECI_ID")
    pwd = os.getenv("ECI_PASSWORD")
    if not user or not pwd:
        pytest.fail(".env에 ECI_ID / ECI_PASSWORD를 설정하세요.")

    LoginPage(driver).open().login(user, pwd)
    return driver


@pytest.fixture(scope="session")
def auth_headers(driver_logged_in):
    """API 테스트용 헤더 (토큰 뽑고 token.txt까지 저장)"""
    try:
        token = get_access_token(driver_logged_in)
    except Exception as e:
        pytest.fail(f"토큰 추출 실패: {e}")

    # 프로젝트 루트에 token.txt 저장하고 싶으면 경로 지정
    # (tests 폴더에 저장되는 게 싫으면 이렇게 루트로 올려쓰기)
    here = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(here, ".."))
    token_path = os.path.join(project_root, "token.txt")
    save_token(token, token_path)

    return build_headers(token)
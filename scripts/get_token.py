import jwt
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN_FILE = "token.txt"

def is_token_valid(token: str) -> bool:
    """토큰이 만료되지 않았는지 확인"""
    try:
        decoded = jwt.decode(token, options={"verify_signature": False})
        exp = decoded.get("exp")
        if not exp:
            return False
        return exp > time.time()
    except Exception:
        return False

def read_token():
    if not os.path.exists(TOKEN_FILE):
        return None

    with open(TOKEN_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()

def save_token(token: str):
    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(token)

def login_and_get_token():
    """Selenium으로 로그인해서 토큰 재발급"""
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    chrome_bin = os.getenv("CHROME_BIN")
    
    #환경변수 설정
    if chrome_bin:
        options.binary_location = chrome_bin

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://qatrack.elice.io/eci")

        user = os.getenv("your_id")
        pwd = os.getenv("your_password")

        wait.until(EC.presence_of_element_located((By.NAME, "loginId"))).send_keys(user)
        wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys(pwd)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()
        wait.until(EC.url_contains("home"))

        token = driver.execute_script(
            "return window.localStorage.getItem('accessToken');"
        )

        if not token:
            raise Exception("토큰 발급 실패")

        save_token(token)
        return token

    finally:
        driver.quit()


def get_valid_token():
    """유효한 토큰을 반환 (없거나 만료되면 재발급)"""
    token = read_token()

    if token and is_token_valid(token):
        print("✅ 기존 토큰 사용")
        return token

    print("🔄 토큰 만료 또는 없음 → 재발급")
    return login_and_get_token()

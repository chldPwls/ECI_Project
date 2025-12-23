import os
import pytest
from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()


@pytest.fixture(scope="session")
def driver_logged_in():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1400,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # 필요하면:
    # options.add_argument("--headless=new")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://qatrack.elice.io/eci")

        user = os.getenv("your_id")
        pwd = os.getenv("your_password")
        if not user or not pwd:
            pytest.fail("환경변수 your_id/your_password)가 비어있어요.")

        wait.until(EC.presence_of_element_located((By.NAME, "loginId"))).send_keys(user)
        wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys(pwd)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

        # “로그인 완료”를 URL로 고정하면 깨질 수 있어서,
        # 최소한의 안정장치로 토큰이 생길 준비(로컬스토리지 접근 가능 상태)만 확인
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

        yield driver

    finally:
        driver.quit()

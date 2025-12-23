# [Important] 토큰 로드(Fixture) 및 공통 설정 정의
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import os

load_dotenv()

@pytest.fixture(scope="session")
def access_token():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://qatrack.elice.io/eci")

        user = os.getenv("your_id")
        pwd = os.getenv("your_password")

        wait.until(EC.presence_of_element_located((By.NAME, "loginId")))
        wait.until(EC.presence_of_element_located((By.NAME, "password")))

        driver.find_element(By.NAME, "loginId").send_keys(user)
        driver.find_element(By.NAME, "password").send_keys(pwd)
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

       
        wait.until(EC.url_contains("home"))

   
        token = driver.execute_script(
        "return window.localStorage.getItem('accessToken');"
        )

        if not token:
            print("토큰 추출 실패.")
        return token        

    finally:
        driver.quit()
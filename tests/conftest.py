# [Important] 토큰 로드(Fixture) 및 공통 설정 정의
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
import os

load_dotenv()

@pytest.fixture(scope="session")
def login():
    options = webdriver.ChromeOptions()
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    wait = WebDriverWait(driver, 10)        

    try:
        driver.get("https://qatrack.elice.io/eci")

        user = os.getenv("your_id")
        pwd = os.getenv("your_password")

        wait.until(EC.presence_of_element_located((By.NAME, "loginId"))).send_keys(user)
        wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys(pwd)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()
        wait.until(EC.url_contains("home"))
        
        token = driver.execute_script("return window.localStorage.getItem('accessToken');")
        
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(BASE_DIR, "token.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(token)
            
        headers = {
        "Authorization": f"Bearer {token}",
        "Host": "portal.gov.elice.cloud",
        "Content-Type": "application/json"
        }
        
        return headers
        
       
    except Exception as e:
        print(f"로그인 중 오류 발생: {e}")
    finally:
        driver.quit()
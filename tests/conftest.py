# [Important] 토큰 로드(Fixture) 및 공통 설정 정의
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
import sys, os


PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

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
#
        wait.until(EC.url_contains("home"))
        yield driver      

    finally:
        driver.quit()
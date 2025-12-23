from selenium import webdriver
import os
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest

@pytest.fixture(scope="session")
def get_access_token():
    
    driver = webdriver.Chrome()
    options = webdriver.ChromeOptions()
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        token = driver.execute_script("return window.localStorage.getItem('accessToken');")
        
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(BASE_DIR, "token.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(token)

        return token

    except Exception as e:
        print(f"토큰 추출 중 오류 발생: {e}")
        return None
    


from selenium import webdriver
import os



TOKEN_FILE = os.path.join(os.path.dirname(__file__), "token.txt")

def get_access_token():
    driver = webdriver.Chrome()
    try:
        token = driver.execute_script("return window.localStorage.getItem('accessToken');")
        
        with open('token.txt', 'w') as file:
            file.write(token)

        return token

    except Exception as e:
        print(f"토큰 추출 중 오류 발생: {e}")
        return None
    
    finally:
        driver.quit()
       




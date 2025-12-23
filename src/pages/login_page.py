import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://qatrack.elice.io/eci"

    # 지금 네 코드 기준 locator
    ID_INPUT = (By.NAME, "loginId")
    PW_INPUT = (By.NAME, "password")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.URL)
        return self

    def login(self, user: str, pwd: str):
        self.wait.until(EC.presence_of_element_located(self.ID_INPUT)).send_keys(user)
        self.wait.until(EC.presence_of_element_located(self.PW_INPUT)).send_keys(pwd)
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN)).click()
        # 로그인 후 페이지 로딩 최소 대기
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        return self

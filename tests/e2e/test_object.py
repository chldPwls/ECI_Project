import pytest
import time
from src.utils.object_utils import *
from src.pages.base_page import BasePage
from src.pages.object_page import *
from src.utils.locator import OSLocator as OSL

def test_object_storage_menu_click(e2e_driver):
    page = BasePage(e2e_driver)
    page.wait_clickable(OSL.OS_MENU).click()
    assert page.wait_visibility_element(OSL.OS_DASHBOARD_TAB), "오브젝트 스토리지 메뉴 클릭 실패"

def test_dashboard_menu_click(e2e_driver):
    DashPage(e2e_driver).go_dashbord()
    page = BasePage(e2e_driver)
    assert page.wait_visibility_element(OSL.OS_DASH_TITLE_OVERVIEW), "대시보드 메뉴 클릭 실패"

def test_dashboard_fast(e2e_driver):
    DashPage(e2e_driver).go_dashbord()
    page = BasePage(e2e_driver)

#     page.wait_clickable(OSL.OS_DASH_BTN_CREATE).click()
#     assert page.wait_visibility_element(OSL.OS_BUCKET_CREATE_TITLE)
#     e2e_driver.back() # 또는 driver.navigate().back() [1, 2, 7, 9]
    
#     page.wait_clickable(OSL.OS_DASH_BTN_BUCKET_MANAGE).click()
#     assert page.wait_visibility_element(OSL.OS_BUCKET_TITLE)
#     e2e_driver.back()
    
#     page.wait_clickable(OSL.OS_DASH_BTN_USER_MANAGE).click()
#     assert page.wait_visibility_element(OSL.OS_USERS_TITLE) 
#     e2e_driver.back()
    
# def test_bucket_menu_click(e2e_driver):
#     page = BasePage(e2e_driver)

#     page.wait_clickable(OSL.OS_MENU).click()
#     page.wait_clickable(OSL.OS_BUCKET_TAB).click()

#     assert page.wait_visibility_element(OSL.OS_BUCKET_TITLE)

def test_bucket_create_cancel(e2e_driver):
    page = BucketPage(e2e_driver).create_wait_loaded()
    page.click_cancel()
    assert page.wait_visibility_element(OSL.OS_BUCKET_TITLE)

def test_bucket_create(e2e_driver):
    bucket_name = "e2e-" + generate_bucket_name()
    page = BucketPage(e2e_driver).create_wait_loaded()
    page.bucket_create_form(
        name=bucket_name,
        description="팀4 e2e 자동화 테스트 버킷",
    )
    page.click_submit()

#     detail = BucketPage(e2e_driver).detail_wait_loaded()
#     assert detail.get_title_bucket_name() == bucket_name, "생성한 버킷과 동일한 이름이 아님"

# 버킷 수정 동작 추가 예정
# def test_bucket_edit_cancel(e2e_driver):

def test_grant_create_cancel(e2e_driver):
    page = BucketPage(e2e_driver)
    page.click_add_permission()
    page.wait_clickable(OSL.DIALOG_BTN_CANCEL).click()

def test_grant_create(e2e_driver):
    page = BucketPage(e2e_driver)
    page.click_add_permission()
    page.select_first_user_in_dialog()
    page.wait_dialog_create_enabled()
    page.click_dialog_create()

    msg = page.wait_visibility_element(OSL.SNACKBAR_MESSAGE).text
    assert msg, "권한 생성 후 생성 안내 메시지 미제공"
    
def test_user_menu_click(e2e_driver):
    page = BasePage(e2e_driver)

#     page.wait_clickable(OSL.OS_MENU).click()
#     page.wait_clickable(OSL.OS_USER_TAB).click()
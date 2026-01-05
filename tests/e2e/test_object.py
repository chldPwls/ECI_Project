import pytest
import time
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

# def test_dashboard_fast(e2e_driver):
#     page = BasePage(e2e_driver)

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

# def test_bucket_create_back(e2e_driver):
#     page = BucketPage(e2e_driver).create_wait_loaded()
#     page.click_cancel()
#     assert page.wait_visibility_element(OSL.OS_BUCKET_TITLE)

# def test_bucket_create(e2e_driver):
#     bucket_name = "e2e-bucket-team4"
#     page = BucketPage(e2e_driver).create_wait_loaded()
#     page.bucket_create_form(
#         name=bucket_name,
#         description="팀4 e2e 자동화 테스트 버킷",
#     )
#     page.click_submit()

#     detail = BucketPage(e2e_driver).detail_wait_loaded()
#     assert detail.get_title_bucket_name() == bucket_name, "생성한 버킷과 동일한 이름이 아님"

# def test_bucket_permission_add_remove(e2e_driver):
#     bucket_name = "e2e-bucket-team4"   # 가능하면 timestamp 붙여서 충돌 방지 추천
#     target_user = "team4-user"         # 실제 화면에 존재하는 사용자 표시명으로 변경
#     role = "읽기/쓰기"                  # 실제 role 텍스트로 변경 (예: '관리자', '읽기 전용' 등)

#     # (1) 버킷 생성/상세 진입은 기존 로직 재사용
#     page = BucketPage(e2e_driver).create_wait_loaded()
#     # page.bucket_create_form(name=bucket_name, description="권한 테스트용")
#     # page.click_submit()
#     # page = BucketPage(e2e_driver).detail_wait_loaded()

#     # (2) 권한 추가
#     page.go_permissions_tab()\
#         .click_add_permission()\
#         .set_permission_user(target_user)\
#         .set_permission_role(role)\
#         .save_permission()\
#         .wait_permission_row(target_user)

#     assert page.permission_row_exists(target_user), "권한 추가 후 사용자 행이 보이지 않음"

#     # (3) 권한 삭제
#     page.delete_permission(target_user).wait_permission_row_gone(target_user)
#     assert not page.permission_row_exists(target_user), "권한 삭제 후 사용자 행이 남아있음"


# def test_user_menu_click(e2e_driver):
#     page = BasePage(e2e_driver)

#     page.wait_clickable(OSL.OS_MENU).click()
#     page.wait_clickable(OSL.OS_USER_TAB).click()
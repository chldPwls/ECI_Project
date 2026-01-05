from src.pages.base_page import BasePage
import time
from src.pages.block_storage_page import BlockStoragePage
from src.utils.locator import BlockStorageLocator as BSL

def test_block_storage_menu_click(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    
    assert page.wait_visibility_element(BSL.BS_BLOCKSTORAGE_TAB, timeout=60)
    assert page.wait_visibility_element(BSL.BS_SNAPSHOT_TAB, timeout=60)
    assert page.wait_visibility_element(BSL.BS_SCHEDULER_TAB, timeout=60)
    
def test_block_storage_list_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_block_storage_tab()
    
    assert page.check_block_storage_list_page_element()
    
def test_block_storage_create_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_block_storage_tab()
    page.click_block_storage_create()
    
    assert page.check_block_storage_create_element()
    
def test_block_storage_create(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_block_storage_tab()
    page.click_block_storage_create()
    
    assert page.check_block_storage_create_element()

#스냅샷
def test_snapshot_list_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_snapshot_tab()
    
    assert page.check_snapshot_list_page_element()
    
def test_snapshot_create_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_snapshot_tab()
    page.click_snapshot_create()
    
    assert page.check_snapshot_create_element()
    
#스케줄러
def test_scheduler_list_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_scheduler_tab()
    
    assert page.check_scheduler_list_page_element()
    
def test_scheduler_create_check(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    page.click_scheduler_tab()
    page.click_scheduler_create()
    
    assert page.check_scheduler_create_element()

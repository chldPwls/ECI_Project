from src.pages.base_page import BasePage
from src.pages.block_storage_page import BlockStoragePage
from src.utils.locator import InfraLocator as L

def test_infra_region_page_loaded(e2e_driver):
    page = BasePage(e2e_driver)

    page.wait_clickable(L.INF_MENU).click()
    page.wait_clickable(L.INF_REGION_TAB).click()
    print("야호")
    
def test_block_storage_menu_click(e2e_driver):
    page = BlockStoragePage(e2e_driver)
    page.click_block_storage_menu()
    # assert
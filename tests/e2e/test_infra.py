from src.pages.base_page import BasePage
from src.utils.locator import InfraLocator as L

def test_infra_region_page_loaded(e2e_driver):
    page = BasePage(e2e_driver)

    page.wait_clickable(L.INF_MENU).click()
    page.wait_clickable(L.INF_REGION_TAB).click()
    print("야호")
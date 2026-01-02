from src.pages.base_page import BasePage
from src.utils.locator import BlockStorageLocator as L
import logging
logger = logging.getLogger(__name__)

class BlockStoragePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    # 공통 예외 처리
    def handle_exception(self, e, action_desc):
        error_type = type(e).__name__          # 예: TimeoutException
        original_msg = str(e)                  # 원래 에러 메시지

        raise Exception(
            f"[FAIL] {action_desc} 실패 | "
            f"원인: {error_type} | "
            f"원본 메시지: {original_msg}"
        ) from e
        
    def click_block_storage_menu(self):
        try:
            self.wait_clickable(L.BS_MENU).click()
            return True
        except Exception as e:
            self.handle_exception(e, "블록스토리지 메뉴 조회")
       
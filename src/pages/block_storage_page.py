from src.pages.base_page import BasePage
from src.utils.locator import BlockStorageLocator as L
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import logging
logger = logging.getLogger(__name__)

class BlockStoragePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        
    # 공통 예외 처리
    def handle_exception(self, e, action_desc):
        error_type = type(e).__name__          # 예: TimeoutException
        original_msg = str(e)                  # 원래 에러 메시지
        self.driver.save_screenshot(f"fail_{action_desc}.png") # 화면 캡처 추가

        raise Exception(
            f"[FAIL] {action_desc} 실패 | "
            f"원인: {error_type} | "
            f"원본 메시지: {original_msg}"
        ) from e
        
    def click_block_storage_menu(self):
        self.wait_clickable(L.BS_MENU).click()
        logger.info("블록스토리지 메뉴 클릭 완료")
    
    def click_block_storage_tab(self):
        self.wait_clickable(L.BS_BLOCKSTORAGE_TAB).click()
        logger.info("블록스토리지 탭 클릭 완료")
            
    def check_block_storage_list_page_element(self):
        try:
            self.wait_visibility_element(L.BS_NAME_COLUMN)
            self.wait_visibility_element(L.BS_STATUS_COLUMN)
            self.wait_visibility_element(L.BS_SIZE_COLUMN)
            self.wait_visibility_element(L.BS_DR_COLUMN)
            self.wait_visibility_element(L.BS_CREATED_AT_COLUMN)
            self.wait_visibility_element(L.BS_CREATE_BUTTON)
            return True
        except Exception as e:
            self.handle_exception(e, "블록스토리지 목록 화면 요소 체크")
            return False
        
    def click_block_storage_create(self):
        self.wait_clickable(L.BS_CREATE_BUTTON).click()
        logger.info("블록스토리지 생성 클릭 완료")
        
    def check_block_storage_create_element(self):
        try:
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("이름"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("영역 ID"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("디스크 타입"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("크기 (GiB)"))
            self.wait_visibility_element(L.BS_DR_SWITCH)
            
            return True
        except Exception as e:
                self.handle_exception(e, "블록스토리지 생성 폼 요소 체크")
                return False
        
#스냅샷    
    def click_snapshot_tab(self):
        self.wait_clickable(L.BS_SNAPSHOT_TAB).click()
        logger.info("스냅샷 탭 클릭 완료")
        
    def check_snapshot_list_page_element(self):
        try:
            self.wait_visibility_element(L.BS_NAME_COLUMN)
            self.wait_visibility_element(L.BS_STATUS_COLUMN)
            self.wait_visibility_element(L.BS_SIZE_COLUMN)
            self.wait_visibility_element(L.BS_DR_COLUMN)
            self.wait_visibility_element(L.BS_CREATED_AT_COLUMN)
            self.wait_visibility_element(L.BS_SNAPSHOT_CREATE_BUTTON)
            return True
        except Exception as e:
            self.handle_exception(e, "스냅샷 목록 화면 요소 체크")
            return False
        
    def click_snapshot_create(self):
        self.wait_clickable(L.BS_SNAPSHOT_CREATE_BUTTON).click()
        logger.info("스냅샷 생성 클릭 완료")
        
    def check_snapshot_create_element(self):
        try:
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("이름"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("영역 ID"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("블록 스토리지"))
            return True
        except Exception as e:
            self.handle_exception(e, "스냅샷 생성 폼 요소 체크")
            return False
        
#스케줄러
    def click_scheduler_tab(self):
        self.wait_clickable(L.BS_SCHEDULER_TAB).click()
        logger.info("스케줄러 탭 클릭 완료")
        
    def check_scheduler_list_page_element(self):
        try:
            self.wait_presence(L.BS_NAME_COLUMN)
            self.wait_presence(L.BS_BS_COLUMN)
            self.wait_presence(L.BS_SCHEDULE_COLUMN)
            self.wait_presence(L.BS_STATUS_COLUMN)
            self.wait_presence(L.BS_MAX_SNAPSHOT_COLUMN)
            self.wait_presence(L.BS_LAST_AT_COLUMN)
            self.wait_presence(L.BS_NEXT_AT_COLUMN)
            self.wait_presence(L.BS_CREATED_AT_COLUMN)
            self.wait_presence(L.BS_SCHEDULER_CREATE_BUTTON)
            return True
        except Exception as e:
            self.handle_exception(e, "스케줄러 목록 화면 요소 체크")
            return False
        
    def click_scheduler_create(self):
        self.wait_clickable(L.BS_SCHEDULER_CREATE_BUTTON).click()
        logger.info("스케줄러 탭 클릭 완료")
        
    def check_scheduler_create_element(self):
        try:
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("이름"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("영역 ID"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("대상 블록 스토리지"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("Cron 표현식"))
            self.wait_visibility_element(L.ELEMENT_BY_LABEL("최대 스냅샷 수"))
            return True
        except Exception as e:
            self.handle_exception(e, "스케줄러 생성 폼 요소 체크")
            return False
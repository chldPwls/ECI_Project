from src.pages.base_page import BasePage
import time
from src.utils.locator import BlockStorageLocator as L
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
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
            
    def click_create_button(self):
        btn = self.wait_clickable(L.CREATE_BUTTON)
        btn.click()
        logger.info("생성버튼 클릭 완료")
            
    # def update_size_value(self, new_size):
    #     size_field = self.wait_visibility_element(L.SIZE_INPUT)
    #     # 2. OS에 맞는 Modifier Key 가져오기 (Command 또는 Control)
    #     select_key = self.select_all_key()
        
    #     # 3. 전체 선택 후 삭제 및 새 값 입력
    #     size_field.send_keys(select_key + "a")
    #     size_field.send_keys(Keys.BACK_SPACE)
    #     size_field.send_keys(str(new_size))
        
    #     self.driver.execute_script("arguments[0].blur();", size_field)
        
    #     logger.info(f"사이즈 {new_size} 입력 완료")
    
    def update_size_value(self, new_size):
        size_field = self.wait_visibility_element(L.SIZE_INPUT)
        
        # 1. 트리플 클릭으로 전체 선택
        actions = ActionChains(self.driver)
        actions.click(size_field).click(size_field).click(size_field).perform()
        
        # 2. 값 입력
        size_field.send_keys(Keys.BACKSPACE)
        size_field.send_keys(str(new_size))
        
        logger.info(f"사이즈 {new_size} 입력 완료")
        
    def update_name_value(self, name):
        size_field = self.wait_visibility_element(L.NAME_INPUT)
        
        # 1. 트리플 클릭으로 전체 선택
        actions = ActionChains(self.driver)
        actions.click(size_field).click(size_field).click(size_field).perform()
        
        # 2. 값 입력
        size_field.send_keys(Keys.BACKSPACE)
        size_field.send_keys(str(name))
        # 3. TAB 대신 다른 곳을 클릭하여 포커스 해제 (안전하게 에러 메시지 유도)
        # 인풋의 부모 div나 화면의 빈 공간을 클릭합니다.
        
    def update_cron_value(self):
        size_field = self.wait_visibility_element(L.CRON_INPUT)
        
        # 1. 트리플 클릭으로 전체 선택
        actions = ActionChains(self.driver)
        actions.click(size_field).click(size_field).click(size_field).perform()
        
        # 2. 값 입력
        size_field.send_keys(Keys.BACKSPACE)
        size_field.send_keys("2 24 * * * * * *")
        # 3. TAB 대신 다른 곳을 클릭하여 포커스 해제 (안전하게 에러 메시지 유도)
        # 인풋의 부모 div나 화면의 빈 공간을 클릭합니다.
        # self.driver.execute_script("arguments[0].blur();", size_field)
        
    def verify_size_error(self, expected_msg):
        # 에러 메시지가 뜰 때까지 딱 기다리고 텍스트 확인
        el = self.wait_visibility_element(L.HELPER_TEXT)
        assert expected_msg in el.text, f"메시지 불일치! 실제: {el.text}"
        
        
    def update_disk_type_value(self, new_size):
        size_field = self.wait_visibility_element(L.SIZE_INPUT)
        # 2. OS에 맞는 Modifier Key 가져오기 (Command 또는 Control)
        select_key = self.select_all_key()
        
        # 3. 전체 선택 후 삭제 및 새 값 입력
        size_field.send_keys(select_key + "a")
        size_field.send_keys(Keys.BACK_SPACE)
        size_field.send_keys(str(new_size))
        
    def get_name_input_value(self):
        element = self.wait_presence(L.NAME_INPUT)
        current_value = element.get_attribute("value")
        return current_value
    
    def select_disk_type_image(self):
            self.wait_script_click(L.DISK_TYPE_SELECT)
            self.wait_visibility_element(L.IMAGE_OPTION).click()
            
            logger.info("디스크 타입 변경 완료: data-value='image'")
            
    def select_disk_type_snapshot(self):
            self.wait_script_click(L.DISK_TYPE_SELECT)
            self.wait_visibility_element(L.SNAPSHOT_OPTION).click()
            logger.info("디스크 타입 변경 완료: data-value='snapshot'")
    
    def response_create_block_storage(self, expected_name):
        self.wait_url_contains("/block-storage")
        
        while True:
            # 현재 페이지에 생성한 블록스토리지와 동일한 이름이 있는지 확인
            rows = self.wait_all_presence(L.TABLE_ROWS)
            if any(expected_name in row.text for row in rows):
                return True
            
            # 다음 버튼
            next_btn = self.wait_presence(L.NEXT_PAGE_BUTTON)
            
            # 마지막 페이지면 종료, 아니면 클릭
            if next_btn.get_attribute("disabled") or "Mui-disabled" in next_btn.get_attribute("class"):
                break
            next_btn.click()
            time.sleep(1)
        return False
    
    def check_create_button_disabled(self):
        btn = self.wait_presence(L.CREATE_BUTTON)
        # disabled 속성이 존재하거나 is_enabled가 False인 경우 True 반환
        return btn.get_attribute("disabled") is not None or not btn.is_enabled()
    
    def verify_size_helper_text(self, expected_text):
        """
        SIZE_HELPER_TEXT(<p> 태그)의 텍스트가 기대하는 값과 일치하는지 확인합니다.
        """
        try:
            # 1. 요소가 나타날 때까지 명시적 대기
            el = self.wait_visibility_element(L.HELPER_TEXT)
            actual_text = el.text.strip()
            
            # 2. 로그 기록 (디버깅 용이)
            logger.info(f"유효성 메시지 확인 - 실제: '{actual_text}', 기대: '{expected_text}'")
            
            # 3. 일치 여부 반환 (또는 여기서 바로 assert)
            return expected_text in actual_text
        except Exception as e:
            self.handle_exception(e, "유효성 메세지 확인")
            return False
        
    def get_cron_error_text(self):
        el = self.wait_visibility_element(L.HELPER_TEXT)
        return el.text.strip()
        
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
    
    def select_first_block_storage(self):
        self.wait_clickable(L.BLOCK_STORAGE_OPEN_BTN).click()
        self.wait_clickable(L.FIRST_OPTION).click()
        self.wait_invisibility_element(L.FIRST_OPTION)
        logger.info("첫 번째 블록 스토리지 선택 완료")
            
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
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from src.pages.base_page import BasePage
from src.utils.locator import OSLocator as OSL

class DashPage(BasePage):
    def go_dashbord(self):
        # self.wait_clickable(OSL.OS_MENU).click()
        self.wait_clickable(OSL.OS_DASHBOARD_TAB).click()
        self.wait_visibility_element(OSL.OS_DASH_TITLE_OVERVIEW)
        return self
    
class BucketPage(BasePage):
    def create_wait_loaded(self):
        self.wait_clickable(OSL.OS_BUCKET_BTN_CREATE).click()
        self.wait_visibility_element(OSL.OS_BUCKET_CREATE_INPUT_NAME)
        return self

    def set_bucket_name(self, name: str):
        el = self.wait_visibility_element(OSL.OS_BUCKET_CREATE_INPUT_NAME)
        el.click()
        el.send_keys(name)
        return self

    def set_size_gib(self, size: int):
        el = self.wait_visibility_element(OSL.OS_BUCKET_CREATE_INPUT_SIZE_GIB)
        el.click()
        el.send_keys(str(size))
        return self

    def set_description(self, text: str):
        el = self.wait_visibility_element(OSL.OS_BUCKET_CREATE_TEXTAREA_DESC)
        el.click()
        el.send_keys(text)
        return self

    def click_submit(self):
        btn = self.wait_clickable(OSL.OS_BUCKET_CREATE_BTN_SUBMIT)
        btn.click()
        return self

    def click_cancel(self):
        btn = self.wait_clickable(OSL.OS_BUCKET_CREATE_BTN_CANCEL)
        btn.click()
        return self

    def bucket_is_submit_enabled(self) -> bool:
        btn = self.wait_presence(OSL.OS_BUCKET_CREATE_BTN_SUBMIT)
        return btn.is_enabled()

    def wait_submit_enabled(self, timeout: int = 20):
        # enabled 될 때까지 기다리기(비활성->활성 전환)
        self._get_wait_object(timeout).until(
            lambda d: d.find_element(*OSL.OS_BUCKET_CREATE_BTN_SUBMIT).is_enabled()
        )
        return self

    def bucket_create_form(self, name: str, description: str | None = None):
        self.set_bucket_name(name)
        # self.set_size_gib(size_gib)
        if description is not None:
            self.set_description(description)
        return self
    
    def detail_wait_loaded(self):
        self.wait_visibility_element(OSL.OS_BUCKET_DETAIL_BTN_EDIT)
        self.wait_visibility_element(OSL.OS_BUCKET_DETAIL_BTN_DELETE)
        return self

    def get_title_bucket_name(self):
        return self.wait_visibility_element(OSL.OS_BUCKET_DETAIL_TITLE).text.strip()
    
    def go_permissions_tab(self):
        self.wait_clickable(OSL.OS_BUCKET_DETAIL_TAB_PERMISSION).click()
        return self

    def click_add_permission(self):
        self.wait_clickable(OSL.OS_BUCKET_PERMISSION_BTN_ADD).click()
        self.wait_visibility_element(OSL.OS_BUCKET_PERMISSION_MODAL)
        return self

    def set_permission_user(self, username_or_id: str):
        """
        select[name=userId]가 있으면 Select로 선택,
        아니면 input 기반 자동완성일 수 있으니 send_keys 방식으로도 확장 가능
        """
        try:
            sel = self.wait_visibility_element(OSL.OS_BUCKET_PERMISSION_SELECT_USER)
            if sel.tag_name.lower() == "select":
                Select(sel).select_by_visible_text(username_or_id)  # 화면에 보이는 사용자명 기준
            else:
                sel.clear()
                sel.send_keys(username_or_id)
        except Exception:
            # 여기서 autocomplete 타입이면 locator를 input으로 바꾸고 아래 로직 추가하면 됨
            raise
        return self

    def set_permission_role(self, role_text: str):
        sel = self.wait_visibility_element(OSL.OS_BUCKET_PERMISSION_SELECT_ROLE)
        if sel.tag_name.lower() == "select":
            Select(sel).select_by_visible_text(role_text)
        else:
            sel.clear()
            sel.send_keys(role_text)
        return self

    def save_permission(self):
        self.wait_clickable(OSL.OS_BUCKET_PERMISSION_BTN_SAVE).click()
        return self

    def permission_row_exists(self, username: str) -> bool:
        try:
            self.driver.find_element(*OSL.OS_BUCKET_PERMISSION_ROW_BY_USER(username))
            return True
        except NoSuchElementException:
            return False

    def wait_permission_row(self, username: str, timeout: int = 10):
        self._get_wait_object(timeout).until(lambda d: self.permission_row_exists(username))
        return self

    def delete_permission(self, username: str):
        self.wait_clickable(OSL.OS_BUCKET_PERMISSION_DELETE_BTN_IN_ROW(username)).click()

        # 확인 모달이 뜨는 경우 처리(없으면 주석 처리)
        try:
            self.wait_clickable(OSL.OS_CONFIRM_BTN).click()
        except Exception:
            pass

        return self

    def wait_permission_row_gone(self, username: str, timeout: int = 10):
        self._get_wait_object(timeout).until(lambda d: not self.permission_row_exists(username))
        return self

class UserPage(BasePage):
    def user_wait_loaded(self):
        self.wait_visibility_element(OSL.OS_USERS_TITLE)
        return self

    def click_create_user(self):
        self.wait_clickable(OSL.BTN_CREATE_USER).click()

from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from src.pages.base_page import BasePage
from src.utils.locator import OSLocator as OSL

class DashPage(BasePage):
    def go_dashbord(self):
        self.wait_clickable(OSL.OS_MENU).click()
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

    def click_add_permission(self):
        self.wait_clickable(OSL.OS_BUCKET_PERMISSION_BTN_CREATE).click()
        self.wait_visibility_element(OSL.DIALOG_PERMISSION_TITLE)
        return self
    
    def select_first_user_in_dialog(self):
        self.wait_clickable(OSL.DIALOG_USER_DROPDOWN_BTN).click()

        self.wait_visibility_element(OSL.DIALOG_USER_LISTBOX)
        self.wait_clickable(OSL.DIALOG_USER_FIRST_OPTION).click()
        return self

    def wait_dialog_create_enabled(self, timeout: int = 10):
        self._get_wait_object(timeout).until(
            lambda d: d.find_element(*OSL.DIALOG_BTN_CREATE).is_enabled()
        )
        return self

    def click_dialog_create(self):
        self.wait_clickable(OSL.DIALOG_BTN_CREATE).click()
        return self

class UserPage(BasePage):
    def user_wait_loaded(self):
        self.wait_visibility_element(OSL.OS_USERS_TITLE)
        return self

    def click_create_user(self):
        self.wait_clickable(OSL.BTN_CREATE_USER).click()

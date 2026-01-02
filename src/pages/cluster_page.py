import uuid
from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException

from src.pages.base_page import BasePage
from src.utils.locator import ComputeLocator, ClusterLocator


def _rand(prefix="ui-cluster"):
    return f"{prefix}-{uuid.uuid4().hex[:6]}"


class ClusterPage(BasePage):
    def go_cluster_list(self):
        # 사이드바 > 컴퓨트 > 가상 클러스터
        self.wait_clickable(ComputeLocator.COMPUTE_MENU).click()
        self.wait_clickable(ComputeLocator.VIRTUAL_CLUSTER_TAB).click()

        # 목록 페이지 진입 확인
        self.wait_visibility_element(ClusterLocator.CLUSTER_LIST_TITLE)
        return self

    def open_create(self):
        self.wait_clickable(ClusterLocator.BTN_CREATE_CLUSTER).click()
        self.wait_visibility_element(ClusterLocator.INPUT_NAME)
        return self

    def create_cluster(self, name: str):
        self.open_create()
        self.wait_visibility_element(ClusterLocator.INPUT_NAME).send_keys(name)
        self.wait_clickable(ClusterLocator.BTN_SUBMIT_CREATE).click()

        # 생성 후 상세로 이동/렌더링 대기 (이름이 페이지 소스에 뜰 때까지)
        self.wait.until(lambda d: name in d.page_source)
        return self

    def rename_cluster(self, new_name: str):
        # 수정 버튼 클릭
        self.wait_clickable(ClusterLocator.BTN_EDIT).click()
        name_input = self.wait_visibility_element(ClusterLocator.INPUT_NAME)

        # 전체 선택 후 덮어쓰기 (mac/windows 대응은 BasePage.select_all_key())
        name_input.click()
        name_input.send_keys(self.select_all_key(), "a")
        name_input.send_keys(new_name)

        # 저장
        self.wait_clickable(ClusterLocator.BTN_SAVE).click()
        self.wait.until(lambda d: new_name in d.page_source)
        return self

    def delete_cluster(self):
        self.wait_clickable(ClusterLocator.BTN_DELETE).click()

        # 1) dialog 뜰 때까지
        dlg = self.wait_visibility_element(ClusterLocator.DELETE_DIALOG)

        # 2) checkbox 컨테이너 클릭 (stale/overlay 대비 재시도)
        for _ in range(3):
            try:
                cb = self.wait_clickable(ClusterLocator.DELETE_CONFIRM_CHECKBOX)
                self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", cb)
                try:
                    cb.click()
                except ElementClickInterceptedException:
                    self.driver.execute_script("arguments[0].click();", cb)
                break
            except StaleElementReferenceException:
                continue

        self.wait_clickable(ClusterLocator.DELETE_CONFIRM_BTN).click()
        self.wait_visibility_element(ClusterLocator.CLUSTER_LIST_TITLE)
        return self

    def assert_name_visible(self, name: str):
        assert name in self.driver.page_source, f"클러스터 이름({name})이 화면에서 확인되지 않음"
        return True

    def assert_not_in_list(self, name: str):
        # 목록에서 이름이 없어야 함 (단, pagination/검색이 있으면 그에 맞춰 개선 가능)
        assert name not in self.driver.page_source, f"삭제했는데 목록/페이지에 {name}이 남아있음"
        return True

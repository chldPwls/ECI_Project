from src.pages.base_page import BasePage
from src.utils.locator import NetworkLocator as L
import logging
logger = logging.getLogger(__name__)

class NetworkPage(BasePage):
    def __init__(self, driver, timeout=20):
        super().__init__(driver)
        
    def click_network_menu(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        logger.info("네트워크 메뉴 클릭 완료")
        
    def click_network_interface_tab(self, timeout=20):
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        logger.info("네트워크 인터페이스 탭 클릭 완료")
        
    def click_network_interface_create_btn(self, timeout=20):
        self.wait_clickable(L.NET_INTERFACE_CREATE_BTN).click()
        logger.info("네트워크 인터페이스 생성 버튼 클릭 완료")
        
    def click_network_interface_create_cancel(self, timeout=20):
        self.wait_clickable(L.NET_INTERFACE_CANCEL).click()
        logger.info("네트워크 인터페이스 생성 취소 버튼 클릭 완료")
        
    def click_network_virtual_network_tab(self, timeout=20):
        self.wait_clickable(L.NET_VIRTUAL_NETWORK_TAB).click()
        logger.info("가상 네트워크 탭 클릭 완료")
        
    def click_network_subnet_tab(self, timeout=20):
        self.wait_clickable(L.NET_SUBNET_TAB).click()
        logger.info("서브넷 탭 클릭 완료")
        
    def create_interface(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        self.wait_clickable(L.NET_INTERFACE_CREATE_BTN).click()
        self.wait_clickable(L.NET_INTERFACE_NAME).clear()
        self.wait_clickable(L.NET_INTERFACE_NAME).send_keys("team4_interface")
        self.wait_clickable(L.NET_INTERFACE_ATTACHED_SUBNET).click()
        self.wait_clickable(L.NET_ATTACHED_SUBNET).click()

        self.wait_clickable(L.NET_INTERFACE_CREATE).click()
        logger.info("인터페이스 생성 완료")
        
    def load_created_interface(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        self.wait_clickable(L.NET_INTERFACE_TEAM4).click()
        logger.info("생성된 인터페이스 로드 완료")
        
    def modify_interface_name(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        self.wait_clickable(L.NET_INTERFACE_TEAM4).click()
        self.wait_clickable(L.NET_INTERFACE_EDIT).click()
        self.wait_clickable(L.NET_INTERFACE_NAME).clear()
        self.wait_clickable(L.NET_INTERFACE_NAME).send_keys("team4_modify_interface")
        self.wait_clickable(L.NET_INTERFACE_SAVE).click()
        logger.info("인터페이스 수정 완료")
    
    def modify_cancel(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        self.wait_clickable(L.NET_INTERFACE_TEAM4_MODIFY).click()
        self.wait_clickable(L.NET_INTERFACE_EDIT).click()
        self.wait_clickable(L.NET_INTERFACE_CANCEL).click()
        logger.info("인터페이스 수정 취소 완료")

    def delete_interface(self, timeout=20):
        self.wait_clickable(L.NET_MENU).click()
        self.wait_clickable(L.NET_NETWORK_INTERFACE_TAB).click()
        self.wait_clickable(L.NET_INTERFACE_TEAM4_MODIFY).click()
        self.wait_clickable(L.NET_INTERFACE_DELETE).click()
        logger.info("인터페이스 삭제 완료")


       
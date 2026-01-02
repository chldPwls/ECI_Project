from selenium.webdriver.common.by import By

class InfraLocator:
    # Infra : sidebar
    INF_MENU = (By.XPATH, "//span[normalize-space()='인프라']/ancestor::*[@role='button'][1]")

    INF_REGION_TAB = (By.XPATH, "//span[normalize-space()='리전']/ancestor::*[@role='button'][1]")
    INF_ZONE_TAB = (By.XPATH, "//span[normalize-space()='영역']/ancestor::*[@role='button'][1]")
    INF_INSTANCE_TYPE_TAB = (By.XPATH, "//span[normalize-space()='인스턴스 유형']/ancestor::*[@role='button'][1]")
    INF_BLOCK_STORAGE_IMAGE_TAB = (By.XPATH, "//span[normalize-space()='블록 스토리지 이미지']/ancestor::*[@role='button'][1]")
    INF_NOTICE_TAB = (By.XPATH, "//span[normalize-space()='공지']/ancestor::*[@role='button'][1]")
    INF_RESOURCE_STATUS_TAB = (By.XPATH, "//span[normalize-space()='리소스 현황']/ancestor::*[@role='button'][1]")

class OSLocator:
    # OS : sidebar
    OS_MENU = (By.XPATH, "//span[normalize-space()='오브젝트 스토리지']/ancestor::*[@role='button'][1]")
    OS_DASHBOARD_TAB = (By.XPATH, "//span[normalize-space()='대시보드']/ancestor::*[@role='button'][1]")
    OS_BUCKET_TAB = (By.XPATH, "//span[normalize-space()='버킷']/ancestor::*[@role='button'][1]")
    OS_USER_TAB = (By.XPATH, "//span[normalize-space()='사용자']/ancestor::*[@role='button'][1]")

    # OS: Dashboard page
    OS_DASH_BREADCRUMB = (By.XPATH, "//nav//p[normalize-space()='대시보드']")
    OS_DASH_TITLE_OVERVIEW = (By.XPATH, "//h5[normalize-space()='오브젝트 스토리지 개요']")

    OS_DASH_BTN_CREATE = (By.XPATH, "//button[normalize-space()='생성']")
    OS_DASH_BTN_BUCKET_MANAGE = (By.XPATH, "//button[normalize-space()='버킷 관리']")
    OS_DASH_BTN_USER_MANAGE = (By.XPATH, "//button[normalize-space()='사용자 관리']")
    
class NetworkLocator:
    NET_MENU = (By.XPATH, "//span[normalize-space()='네트워크']/ancestor::*[@role='button'][1]")
    
    NET_VIRTUAL_NETWORK_TAB = (By.XPATH, "//span[normalize-space(.)='가상 네트워크']")
    NET_SUBNET_TAB = (By.XPATH, "//span[normalize-space(.)='서브넷']")
    NET_NETWORK_INTERFACE_TAB = (By.XPATH, "//span[normalize-space(.)='네트워크 인터페이스']")
    NET_PUBLIC_IP_TAB = (By.XPATH, "//span[normalize-space(.)='공인 IP']")
    
    NET_INTERFACE_NAME_TH = (By.XPATH, "//th[normalize-space(.)='이름']")
    NET_INTERFACE_STATUS_TH = (By.XPATH, "//th[normalize-space(.)='상태']")
    NET_INTERFACE_MAC_ADDRESS_TH = (By.XPATH, "//th[normalize-space(.)='MAC 주소']")
    NET_INTERFACE_IP_ADDRESS_TH = (By.XPATH, "//th[normalize-space(.)='IP 주소']")
    NET_INTERFACE_DR_TH = (By.XPATH, "//th[normalize-space(.)='재해 복구']")
    NET_INTERFACE_CREATED_AT_TH = (By.XPATH, "//th[normalize-space(.)='생성일']")
        
    NET_INTERFACE_CREATE_BTN = (By.XPATH, "//*[@data-testid='plusIcon']")
    
    NET_INTERFACE_CREATE = (By.XPATH, "//button[normalize-space()='생성']")
    NET_INTERFACE_CANCEL = (By.XPATH, "//button[normalize-space()='취소']")
    
    NET_INTERFACE_ATTACHED_SUBNET = (By.XPATH, "//div[@role='combobox' and @id='mui-component-select-attachedSubnetId']")
    NET_INTERFACE_NAME = (By.XPATH, "//input[@name='name']")
    
    NET_INTERFACE_team4 = (By.XPATH, "//td[normalize-space(.)='team4_interface']")
    
    NET_CHECK_TEAM4_interface = (By.XPATH, "//p[normalize-space(text())='team4_interface']")
    NET_CHECK_TEAM4_SUBNET = (By.XPATH, "//p[normalize-space(text())='team4_subnet']")

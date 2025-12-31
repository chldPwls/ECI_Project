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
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

class ComputeLocator:
    # sidebar
    COMPUTE_MENU = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='컴퓨트']]")
    VIRTUAL_CLUSTER_TAB = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='가상 클러스터']]")

class ClusterLocator:
    # list page
    CLUSTER_LIST_TITLE = (By.XPATH, "//h5[normalize-space()='가상 클러스터']")
    BTN_CREATE_CLUSTER = (By.XPATH, "//button[normalize-space()='가상 클러스터 생성']")

    # create/edit form
    INPUT_NAME = (By.CSS_SELECTOR, "input[name='name'][placeholder='클러스터 이름을 입력하세요']")
    BTN_SUBMIT_CREATE = (By.XPATH, "//button[@type='submit' and normalize-space()='생성']")
    BTN_SAVE = (By.XPATH, "//button[normalize-space()='저장']")

    # detail actions
    BTN_EDIT = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='수정']")
    BTN_DELETE = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='삭제']")

    # delete confirm dialog (대부분 공통)
    DELETE_DIALOG = (By.XPATH, "//div[@role='dialog' and .//p[contains(., '가상 클러스터를 영구적으로 삭제')]]")
    DELETE_CONFIRM_CHECKBOX = (By.XPATH, "//label[.//span[contains(normalize-space(.), '본인은 연결된 가상 머신이 분리되고 가상 클러스터가 삭제')]]")
    DELETE_CONFIRM_BTN = (By.XPATH, "//div[contains(@class,'MuiDialogActions-root')]//button[normalize-space(.)='삭제']")

class ComputeDashboardLocator:
    # sidebar (너가 기존에 쓰는 방식대로 유지)
    COMPUTE_MENU = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='컴퓨트']]")
    DASHBOARD_TAB = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='대시보드']]")

    # ✅ 기본 탭(GPU) 컨테이너
    GPU_AVG_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCard-root')][.//h6[normalize-space()='평균 GPU 사용률' or starts-with(normalize-space(),'평균 GPU 사용률')]]"
    )

    # ✅ CPU
    TAB_CPU = (By.XPATH, "//button[@role='tab' and normalize-space()='CPU']")
    CPU_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'CPU 사용률')]]"
    )

    # ✅ 메모리
    TAB_MEMORY = (By.XPATH, "//button[@role='tab' and normalize-space()='메모리']")
    MEMORY_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'메모리 사용률')]]"
    )

    # ✅ 네트워크
    TAB_NETWORK = (By.XPATH, "//button[@role='tab' and normalize-space()='네트워크']")
    NETWORK_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'트래픽 속도')]]"
    )

    # ✅ 스토리지
    TAB_STORAGE = (By.XPATH, "//button[@role='tab' and normalize-space()='스토리지']")
    STORAGE_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'처리량')]]"
    )
from selenium.webdriver.common.by import By

class InfraLocator:
    # Infra : sidebar
    INF_MENU = (By.CSS_SELECTOR, "[data-testid='serverIcon']")

    INF_REGION_TAB = (By.XPATH, "//span[normalize-space()='리전']/ancestor::*[@role='button'][1]")
    INF_ZONE_TAB = (By.XPATH, "//span[normalize-space()='영역']/ancestor::*[@role='button'][1]")
    INF_INSTANCE_TYPE_TAB = (By.XPATH, "//span[normalize-space()='인스턴스 유형']/ancestor::*[@role='button'][1]")
    INF_BLOCK_STORAGE_IMAGE_TAB = (By.XPATH, "//span[normalize-space()='블록 스토리지 이미지']/ancestor::*[@role='button'][1]")
    INF_NOTICE_TAB = (By.XPATH, "//span[normalize-space()='공지']/ancestor::*[@role='button'][1]")
    INF_RESOURCE_STATUS_TAB = (By.XPATH, "//span[normalize-space()='리소스 현황']/ancestor::*[@role='button'][1]")

# Object Storage Locator
class OSLocator:
    # 사이드 바
    OS_MENU = (By.CSS_SELECTOR, "[data-testid='box-archiveIcon']")
    OS_DASHBOARD_TAB = (By.XPATH, "//span[normalize-space()='대시보드']/ancestor::*[@role='button'][1]")
    OS_BUCKET_TAB = (By.XPATH, "//span[normalize-space()='버킷']/ancestor::*[@role='button'][1]")
    OS_USER_TAB = (By.XPATH, "//span[normalize-space()='사용자']/ancestor::*[@role='button'][1]")

    # 대시보드
    OS_DASH_TITLE_OVERVIEW = (By.XPATH, "//h5[normalize-space()='오브젝트 스토리지 개요']")

    OS_DASH_BTN_CREATE = (By.XPATH, "//button[normalize-space()='생성']")
    OS_DASH_BTN_BUCKET_MANAGE = (By.XPATH, "//button[normalize-space()='버킷 관리']")
    OS_DASH_BTN_USER_MANAGE = (By.XPATH, "//button[normalize-space()='사용자 관리']")
    
    # 리소스 현황
    LABEL_ACTIVE_BUCKET = (By.XPATH, "//*[normalize-space()='활성버킷']")
    LABEL_USER = (By.XPATH, "//*[normalize-space()='사용자']")
    LABEL_TOTAL_USAGE = (By.XPATH, "//*[normalize-space()='총 사용량']")
#####################################
    # 버킷
    OS_BUCKET_TITLE = (By.XPATH, "//h5[normalize-space()='버킷']")

    # "버킷 생성" 버튼
    OS_BUCKET_BTN_CREATE = (By.XPATH, "//button[normalize-space()='버킷 생성']")

#####################################
    # 버킷 생성 화면
    OS_BUCKET_CREATE_TITLE = (By.XPATH, "//h5[normalize-space()='버킷 생성']")

    # --- inputs (가장 안정적인 건 name 속성) ---
    OS_BUCKET_CREATE_INPUT_NAME = (By.CSS_SELECTOR, "input[name='name']")
    OS_BUCKET_CREATE_INPUT_SIZE_GIB = (By.CSS_SELECTOR, "input[name='sizeGib']")
    OS_BUCKET_CREATE_TEXTAREA_DESC = (By.CSS_SELECTOR, "textarea[name='description']")
    OS_BUCKET_CREATE_SELECT_ZONE = (By.CSS_SELECTOR, "select[name='zoneId']")

    # helper text (검증 메시지)
    OS_BUCKET_CREATE_HELP_NAME = (By.XPATH, "//p[normalize-space()='소문자, 숫자, 하이픈만 사용 가능합니다']")
    OS_BUCKET_CREATE_HELP_SIZE = (By.XPATH, "//p[normalize-space()='최소 10 GiB 이상 설정해야 합니다']")

    # buttons
    OS_BUCKET_CREATE_BTN_SUBMIT = (By.XPATH, "//button[@type='submit' and normalize-space()='버킷 생성하기']")
    OS_BUCKET_CREATE_BTN_CANCEL = (By.XPATH, "//button[@type='button' and normalize-space()='취소']")
#####################################
    OS_BUCKET_DETAIL_TITLE = (By.CSS_SELECTOR, "h5")  # 상세 상단 bucket-name
    OS_BUCKET_DETAIL_BTN_DELETE = (By.XPATH, "//button[normalize-space()='삭제']")
    OS_BUCKET_DETAIL_BTN_EDIT = (By.XPATH, "//button[normalize-space()='수정']")
    OS_BUCKET_PERMISSION_BTN_CREATE = (By.XPATH, "//button[normalize-space()='권한 생성']")

    BUCKET_EDIT_INPUT_NAME = (By.CSS_SELECTOR, "input[name='name']")
    BUCKET_EDIT_BTN_SAVE = (By.XPATH, "//button[@type='submit' and normalize-space()='저장']")
    BUCKET_EDIT_BTN_CANCEL = (By.XPATH, "//button[normalize-space()='취소']")

    # 상세 정보 값 / 복사 버튼
    BUCKET_EDIT_TEXT_ID = (By.XPATH, "//p[normalize-space()='ID']/following::p[1]")
    BUCKET_EDIT_BTN_COPY_ID = (By.XPATH, "//p[normalize-space()='ID']/following::button[@aria-label='복사'][1]")

    BUCKET_EDIT_TEXT_BUCKETNAME = (By.XPATH, "//p[normalize-space()='버킷 이름']/following::p[1]")
    BUCKET_EDIT_BTN_COPY_BUCKETNAME = (By.XPATH, "//p[normalize-space()='버킷 이름']/following::button[@aria-label='복사'][1]")

    # 화면 확인용
    OS_BUCKET_EDIT_TITLE = (By.XPATH, "//nav//p[normalize-space()='수정']")
    
    DIALOG_PERMISSION_TITLE = (By.XPATH, "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]")
    DIALOG_USER_DROPDOWN_BTN = (
        By.XPATH,
        "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]"
        "//button[contains(@class,'MuiAutocomplete-popupIndicator') or @title='Open' or @aria-label='Open']"
    )

    # Autocomplete listbox (Popper는 dialog 밖에 붙는 경우가 많아서 role=listbox 기반이 안전)
    DIALOG_USER_LISTBOX = (By.XPATH, "//ul[@role='listbox']")

    # listbox 첫 번째 option
    DIALOG_USER_FIRST_OPTION = (By.XPATH, "//ul[@role='listbox']//li[@role='option'][1]")

    # (선택) 옵션이 없을 때 메시지(있으면)
    DIALOG_USER_NO_OPTION = (By.XPATH, "//ul[@role='listbox']//li[normalize-space()='No options' or contains(., '없')]")
    DIALOG_BTN_CANCEL = (
        By.XPATH,
        "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]"
        "//button[normalize-space()='취소']"
    )

    DIALOG_BTN_CREATE = (
        By.XPATH,
        "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]"
        "//button[normalize-space()='생성']"
    )

    # 사용자 선택 Autocomplete input
    INPUT_USER_SEARCH = (
        By.XPATH,
        "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]"
        "//input[@placeholder='사용자 이름 또는 ID로 검색']"
    )

    # 권한 선택 Select (현재는 '읽기/쓰기' 텍스트를 가진 combobox div가 클릭 타겟)
    SELECT_PERMISSION = (
        By.XPATH,
        "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]"
        "//label[normalize-space()='권한 선택']/following::*[@role='combobox'][1]"
    )
    
    BTN_CREATE_PERMISSION = (
        By.XPATH,
        "//h6[normalize-space()='사용자 권한']"
        "/ancestor::*[self::div or self::section or self::article][1]"
        "//button[.//span[normalize-space()='권한 생성'] or normalize-space()='권한 생성']"
    )

    SNACKBAR_MESSAGE = (
        By.XPATH,
        "//div[contains(@class,'MuiSnackbar')]//div[@role='alert']"
        "//*[contains(@class,'MuiSnackbarContent-message') and normalize-space()]"
    )
    
    def BTN_VIEW_ACCESS_KEY_IN_ROW(user: str):
        return (
            By.XPATH,
            "//table[.//thead//th[normalize-space()='사용자']]"
            f"//tbody//tr[.//td[1]//p[normalize-space()='{user}']]"
            "//button[@aria-label='액세스 키 보기' or .//*[@data-testid='keyIcon']]"
        )

    def BTN_DELETE_PERMISSION_IN_ROW(user: str):
        return (
            By.XPATH,
            "//table[.//thead//th[normalize-space()='사용자']]"
            f"//tbody//tr[.//td[1]//p[normalize-space()='{user}']]"
            "//button[@aria-label='권한 삭제' or .//*[@data-testid='trashIcon']]"
        )

##############user#######################
    OS_USERS_TITLE = (By.XPATH, "//h5[normalize-space()='사용자']")

    # 사용자 생성 버튼
    BTN_CREATE_USER = (By.XPATH, "//button[.//span[normalize-space()='사용자 생성'] or normalize-space()='사용자 생성']")

    # 사용자 테이블(헤더에 '사용자 이름'이 있는 테이블)
    TABLE_USERS = (
        By.XPATH,
        "//table[.//thead//th[normalize-space()='사용자 이름']]"
    )

    # 테이블 헤더 컬럼들
    TH_USER_NAME = (By.XPATH, "//table[.//thead//th[normalize-space()='사용자 이름']]//thead//th[normalize-space()='사용자 이름']")
    TH_STATUS    = (By.XPATH, "//table[.//thead//th[normalize-space()='사용자 이름']]//thead//th[normalize-space()='상태']")
    TH_CREATED_AT= (By.XPATH, "//table[.//thead//th[normalize-space()='사용자 이름']]//thead//th[normalize-space()='생성일']")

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

class ComputeLocator:
    COMPUTE_MENU = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='컴퓨트']]")
    VIRTUAL_CLUSTER_TAB = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='가상 클러스터']]")

class ClusterLocator:
    CLUSTER_LIST_TITLE = (By.XPATH, "//h5[normalize-space()='가상 클러스터']")
    BTN_CREATE_CLUSTER = (By.XPATH, "//button[normalize-space()='가상 클러스터 생성']")

    INPUT_NAME = (By.CSS_SELECTOR, "input[name='name'][placeholder='클러스터 이름을 입력하세요']")
    BTN_SUBMIT_CREATE = (By.XPATH, "//button[@type='submit' and normalize-space()='생성']")
    BTN_SAVE = (By.XPATH, "//button[normalize-space()='저장']")

    BTN_EDIT = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='수정']")
    BTN_DELETE = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='삭제']")

    DELETE_DIALOG = (By.XPATH, "//div[@role='dialog' and .//p[contains(., '가상 클러스터를 영구적으로 삭제')]]")
    DELETE_CONFIRM_CHECKBOX = (By.XPATH, "//label[.//span[contains(normalize-space(.), '본인은 연결된 가상 머신이 분리되고 가상 클러스터가 삭제')]]")
    DELETE_CONFIRM_BTN = (By.XPATH, "//div[contains(@class,'MuiDialogActions-root')]//button[normalize-space(.)='삭제']")

class ComputeDashboardLocator:
    
    COMPUTE_MENU = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='컴퓨트']]")
    DASHBOARD_TAB = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='대시보드']]")

    GPU_AVG_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCard-root')][.//h6[normalize-space()='평균 GPU 사용률' or starts-with(normalize-space(),'평균 GPU 사용률')]]"
    )

    TAB_CPU = (By.XPATH, "//button[@role='tab' and normalize-space()='CPU']")
    CPU_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'CPU 사용률')]]"
    )

    TAB_MEMORY = (By.XPATH, "//button[@role='tab' and normalize-space()='메모리']")
    MEMORY_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'메모리 사용률')]]"
    )

    TAB_NETWORK = (By.XPATH, "//button[@role='tab' and normalize-space()='네트워크']")
    NETWORK_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'트래픽 속도')]]"
    )

    TAB_STORAGE = (By.XPATH, "//button[@role='tab' and normalize-space()='스토리지']")
    STORAGE_CONTAINER = (
        By.XPATH,
        "//div[contains(@class,'MuiCardContent-root')][.//h6[starts-with(normalize-space(),'처리량')]]"
    )

class ComputeVmLocator:
   
    COMPUTE_MENU = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='컴퓨트']]")
    VM_TAB = (By.XPATH, "//div[@role='button' and .//span[normalize-space()='가상머신']]")
    
class VmLocator:
    # ===== VM list / create entry =====
    BTN_CREATE_VM = (
        By.XPATH,
        "//button[@type='button' and contains(normalize-space(.),'가상머신 생성')]"
    )

    # ===== Create form (Basic) =====
    INPUT_VM_NAME = (By.CSS_SELECTOR, 'input[name="name"][placeholder="예: my-vm-instance"]')
    INPUT_USERNAME = (By.CSS_SELECTOR, 'input[name="username"][placeholder="예: elice, john, foo, bar"]')
    INPUT_PASSWORD = (By.CSS_SELECTOR, 'input[name="password"][type="password"]')
    INPUT_CONFIRM_PASSWORD = (By.CSS_SELECTOR, 'input[name="confirmPassword"][type="password"]')

    # ===== Tabs =====
    TAB_NETWORKING = (By.XPATH, "//button[@role='tab' and .//div[normalize-space()='네트워킹']]")
    TAB_STORAGE = (By.XPATH, "//button[@role='tab' and .//div[normalize-space()='스토리지']]")
    TAB_REVIEW_CREATE = (By.XPATH, "//button[@role='tab' and .//div[normalize-space()='검토 + 만들기']]")

    # ===== Networking =====
    INPUT_NIC_NAME = (By.CSS_SELECTOR, 'input[name="networkInterfaceName"]')
    SUBNET_INPUT = (
        By.XPATH,
        "//div[@role='tabpanel' and not(@hidden)]"
        "//label[.//span[starts-with(normalize-space(),'서브넷 선택')]]"
        "/following::input[@role='combobox'][1]"
    )
    SUBNET_OPEN = (
        By.XPATH,
        "//div[@role='tabpanel' and not(@hidden)]"
        "//label[.//span[starts-with(normalize-space(),'서브넷 선택')]]"
        "/following::button[contains(@class,'MuiAutocomplete-popupIndicator')][1]"
    )
    LISTBOX = (By.XPATH, "//ul[@role='listbox']")

    # ===== Storage =====
    BLOCK_STORAGE_INPUT = (
        By.XPATH,
        "//div[@role='tabpanel' and not(@hidden)]"
        "//span[starts-with(normalize-space(),'블록 스토리지 선택')]"
        "/ancestor::label[1]/following::input[@role='combobox'][1]"
    )
    BLOCK_STORAGE_OPEN = (
        By.XPATH,
        "//div[@role='tabpanel' and not(@hidden)]"
        "//span[starts-with(normalize-space(),'블록 스토리지 선택')]"
        "/ancestor::label[1]/following::button[contains(@class,'MuiAutocomplete-popupIndicator')][1]"
    )

    # ===== Create submit =====
    BTN_CREATE_SUBMIT = (By.XPATH, "//div[contains(@class,'MuiBox-root')]//button[@type='button' and normalize-space()='생성']")

    # ===== Detail / Edit =====
    BTN_EDIT = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='수정']")
    BTN_SAVE = (By.XPATH, "//button[@type='submit' and normalize-space()='저장']")

    INPUT_EDIT_NAME_FALLBACK = (By.CSS_SELECTOR, 'input[name="name"]')

    # ===== Delete =====
    BTN_DELETE = (By.XPATH, "//div[contains(@class,'MuiStack-root')]//button[normalize-space()='삭제']")
    CHK_DELETE_NIC = (By.XPATH, "//tr[.//td[normalize-space()='네트워크 인터페이스']]//input[@type='checkbox']")
    CHK_DELETE_CONSENT = (By.XPATH, "//label[.//span[contains(normalize-space(.),'본인은 이 가상 머신')]]//input[@type='checkbox']")
    BTN_DELETE_CONFIRM = (By.XPATH, "//div[contains(@class,'css-1f0wxn3')]//button[@type='button' and normalize-space()='삭제']")

    VM_DETAIL_NAME = (
    By.XPATH,
    "//div[contains(@class,'MuiBox-root')]//h5[contains(@class,'MuiTypography-h5')]"
    )

class BlockStorageLocator:
    BS_MENU = (By.CSS_SELECTOR, "[data-testid='databaseIcon']")
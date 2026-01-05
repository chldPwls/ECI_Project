from selenium.webdriver.common.by import By

class InfraLocator:
    # Infra : sidebar
    INF_MENU = (By.CSS_SELECTOR, "[data-testid='serverIcon']")
    INF_MENU_TAB = (By.XPATH, "//span[normalize-space()='인프라']/ancestor::*[@role='button'][1]")
    INF_REGION_TAB = (By.XPATH, "//span[normalize-space()='리전']/ancestor::*[@role='button'][1]")
    INF_ZONE_TAB = (By.XPATH, "//span[normalize-space()='영역']/ancestor::*[@role='button'][1]")
    INF_INSTANCE_TYPE_TAB = (By.XPATH, "//span[normalize-space()='인스턴스 유형']/ancestor::*[@role='button'][1]")
    INF_BLOCK_STORAGE_IMAGE_TAB = (By.XPATH, "//span[normalize-space()='블록 스토리지 이미지']/ancestor::*[@role='button'][1]")
    INF_NOTICE_TAB = (By.XPATH, "//span[normalize-space()='공지']/ancestor::*[@role='button'][1]")
    INF_RESOURCE_STATUS_TAB = (By.XPATH, "//span[normalize-space()='리소스 현황']/ancestor::*[@role='button'][1]")
    
    # 인프라 검증 요소
    INF_NAME_TH = (By.XPATH, "//th[normalize-space(.)='이름']")
    INF_ID_TH = (By.XPATH, "//th[normalize-space(.)='ID']")
    INF_REGION_TH = (By.XPATH, "//th[normalize-space(.)='리전']")
    INF_REGION_TH_ZONE = (By.XPATH, "//th[normalize-space(.)='영역']")
    INF_SUB_REGION_TH = (By.XPATH, "//th[normalize-space(.)='보조 영역']")
    INF_DESCRIPTION_TH = (By.XPATH, "//th[normalize-space(.)='설명']")
    INF_CPU_TH = (By.XPATH, "//th[normalize-space(.)='CPU']")
    INF_MEMORY_TH = (By.XPATH, "//th[normalize-space(.)='메모리']")
    INF_PRICE_TH = (By.XPATH, "//th[normalize-space(.)='가격']")
    INF_SIZE_TH = (By.XPATH, "//th[normalize-space(.)='크기']")
    INF_KEYWORD_TH = (By.XPATH, "//th[normalize-space(.)='키워드']")
    INF_CREATED_AT_TH = (By.XPATH, "//th[normalize-space(.)='생성일']")
    INF_UPDATED_AT_TH = (By.XPATH, "//th[normalize-space(.)='수정된 날짜']")
    INF_TITLE_TH = (By.XPATH, "//th[normalize-space(.)='제목']")
    INF_CHECK_TITLE = (By.XPATH, "//h5[contains(@class, 'MuiTypography-h5')]")
    INF_REFRESH_BTN = (By.XPATH, "//button[normalize-space(.)='새로고침']")
    INF_LAST_UPDATED_TEXT = (By.XPATH, "//p[contains(., '마지막 업데이트')]") 
    INF_NOTICE_SPECIFIC_PAGE = (By.XPATH, "//tbody/tr[1]/td[1]")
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
    
class NetworkLocator:
    # 네트워크 탭
    NET_MENU = (By.XPATH, "//span[normalize-space()='네트워크']/ancestor::*[@role='button'][1]")
    NET_VIRTUAL_NETWORK_TAB = (By.XPATH, "//span[normalize-space(.)='가상 네트워크']")
    NET_SUBNET_TAB = (By.XPATH, "//span[normalize-space(.)='서브넷']")
    NET_NETWORK_INTERFACE_TAB = (By.XPATH, "//span[normalize-space(.)='네트워크 인터페이스']")
    NET_PUBLIC_IP_TAB = (By.XPATH, "//span[normalize-space(.)='공인 IP']")
    # 네트워크 검증 요소
    NET_NAME_TH = (By.XPATH, "//th[normalize-space(.)='이름']")
    NET_STATUS_TH = (By.XPATH, "//th[normalize-space(.)='상태']")
    NET_PURPOSE_TH = (By.XPATH, "//th[normalize-space(.)='목적']")
    NET_GATEWAY_TH = (By.XPATH, "//th[normalize-space(.)='게이트웨이']")
    NET_MAC_ADDRESS_TH = (By.XPATH, "//th[normalize-space(.)='MAC 주소']")
    NET_IP_ADDRESS_TH = (By.XPATH, "//th[normalize-space(.)='IP 주소']")
    NET_DR_TH = (By.XPATH, "//th[normalize-space(.)='재해 복구']")
    NET_CREATED_AT_TH = (By.XPATH, "//th[normalize-space(.)='생성일']")
    NET_NET_CIDR_TH = (By.XPATH, "//th[normalize-space(.)='네트워크 CIDR']")
    NET_VXLAN_VNI_TH = (By.XPATH, "//th[normalize-space(.)='VXLAN VNI']")
    NET_PUBLIC_IP_TH = (By.XPATH, "//th[normalize-space(.)='IP']")
    NET_DDOS_PROTECTION_TH = (By.XPATH, "//th[normalize-space(.)='DDoS 방어']")
    
    # 여러 버튼들
    NET_CREATE_BTN = (By.XPATH, "//*[@data-testid='plusIcon']")
    NET_CREATE = (By.XPATH, "//button[normalize-space()='생성']")
    NET_CANCEL = (By.XPATH, "//button[normalize-space()='취소']")
    NET_EDIT = (By.XPATH, "//button[normalize-space()='수정']")
    NET_DELETE = (By.XPATH, "//button[normalize-space()='삭제']")
    _NET_DELETE = (By.XPATH, "//button[contains(@class,'MuiButton-containedError') and normalize-space()='삭제']")
    NET_SAVE = (By.XPATH, "//button[normalize-space()='저장']")
    NET_DONE = (By.XPATH, "//button[normalize-space()='완료']")
    # 네트워크 인터페이스 검증 요소
    NET_INTERFACE_ATTACHED_SUBNET = (By.XPATH, "//div[@role='combobox' and @id='mui-component-select-attachedSubnetId']")
    NET_SUBNET_ATTACHED_VIRTUAL_NETWORK = (By.XPATH, "//input[@role='combobox' and @aria-autocomplete='list']")
    NET_PUBLIC_IP_ATTACHED_INTERFACE = (By.XPATH, "//input[@role='combobox' and @aria-autocomplete='list']")
    NET_BTN_DELETE_CHIP = (By.XPATH, "//*[@data-testid='CloseIcon']")

    NET_ATTACHED_SUBNET = (By.XPATH, "//li[@role='option' and contains(text(), 'team4_subnet')]")
    NET_ATTACHED_VIRTUAL_NETWORK = (By.XPATH, "//li[@role='option' and contains(text(), 'E2E_team4')]")
    NET_ATTACHED_INTERFACE = (By.XPATH, "//li[@role='option' and contains(text(), 'team04-vm-nic')]")
    NET_INPUT_NAME = (By.XPATH, "//input[@name='name']")
    NET_INTERFACE_TEAM4 = (By.XPATH, "//td[normalize-space(.)='team4_interface']")
    NET_SUBNET_TEAM4 = (By.XPATH, "//td[normalize-space(.)='team_subnet_04']")
    NET_VIRTUAL_NETWORK_TEAM4 = (By.XPATH, "//td[normalize-space(.)='team_virtual_network_04']")
    NET_VIRTUAL_NETWORK_MODIFY_NAME = (By.XPATH, "//td[normalize-space(.)='team_virtual_network_modify_04']")
    NET_VIRTUAL_NETWORK_MODIFY = (By.XPATH, "//p[normalize-space(text())='team_virtual_network_modify_04']")
    
    NET_SUBNET_MODIFY_NAME = (By.XPATH, "//td[normalize-space(.)='team_subnet_modify_04']")
    NET_SUBNET_TEAM4_MODIFY = (By.XPATH, "//p[normalize-space(text())='team_subnet_modify_04']")
    
    NET_INTERFACE_MODIFY_NAME = (By.XPATH, "//td[normalize-space(.)='team4_modify_interface']")
    NET_INTERFACE_TEAM4_MODIFY = (By.XPATH, "//p[normalize-space(text())='team4_modify_interface']")
    
    NET_CHECK_TEAM4_INTERFACE = (By.XPATH, "//p[normalize-space(text())='team4_interface']")
    NET_CHECK_TEAM4_SUBNET = (By.XPATH, "//p[normalize-space(text())='team4_subnet']")
    NET_CHECK_CREATED_SUBNET = (By.XPATH, "//p[normalize-space(text())='team_subnet_04']")
    NET_CHECK_CREATED_VIRTUAL_NETWORK = (By.XPATH, "//p[normalize-space(text())='team_virtual_network_04']")

    NET_PUBLIC_IP_NAME = (By.XPATH, "//p[normalize-space(text())='61.107.202.236']")
    NET_PUBLIC_IP_NAME_TD = (By.XPATH, "//td[normalize-space(text())='61.107.202.236']")
    NET_PUBLIC_IP_INTERFACE = (By.XPATH, "//p[normalize-space(text())='team04-vm-nic']")
    
    # 방화벽 규칙 추가 모달
    NET_FIREWALL_LABEL_PROTOCOL = (By.XPATH, "//div[@role='dialog']//legend[contains(text(), '프로토콜')]")
    NET_FIREWALL_LABEL_SOURCE = (By.XPATH, "//div[@role='dialog']//label[contains(text(), '소스')]")
    NET_FIREWALL_LABEL_DESTINATION = (By.XPATH, "//div[@role='dialog']//label[contains(text(), '대상')]")
    NET_FIREWALL_LABEL_PORT = (By.XPATH, "//div[@role='dialog']//label[contains(text(), '포트')]")
    NET_FIREWALL_LABEL_ACTION = (By.XPATH, "//div[@role='dialog']//legend[contains(text(), '액션')]")
    NET_FIREWALL_LABEL_DESCRIPTION = (By.XPATH, "//div[@role='dialog']//label[contains(text(), '설명')]")
    NET_FIREWALL_RADIO_PROTOCOL_ALL = (By.XPATH, "//div[@role='dialog']//label[.//input[@name='proto' and @value='ALL']]") #프로토콜
    NET_FIREWALL_RADIO_PROTOCOL_TCP = (By.XPATH, "//div[@role='dialog']//label[.//input[@name='proto' and @value='TCP']]") #프로토콜
    NET_FIREWALL_RADIO_PROTOCOL_UDP = (By.XPATH, "//div[@role='dialog']//label[.//input[@name='proto' and @value='UDP']]") #프로토콜
    NET_FIREWALL_RADIO_PROTOCOL_ICMP = (By.XPATH, "//div[@role='dialog']//label[.//input[@name='proto' and @value='ICMP']]") #프로토콜
    NET_FIREWALL_RADIO_SOURCE = (By.XPATH, "//div[@role='dialog']//input[@name='source']") #소스
    NET_FIREWALL_RADIO_DESTINATION = (By.XPATH, "//div[@role='dialog']//input[@name='destination']") #대상
    NET_FIREWALL_RADIO_PORT_START = (By.XPATH, "//div[@role='dialog']//input[@name='port']") #포트
    NET_FIREWALL_RADIO_PORT_END = (By.XPATH, "//div[@role='dialog']//input[@name='portEnd']") #포트

    NET_FIREWALL_RADIO_ACTION_ACCEPT = (By.XPATH, "//div[@role='dialog']//input[@name='action' and @value='ACCEPT']") #액션
    NET_FIREWALL_RADIO_ACTION_DROP = (By.XPATH, "//div[@role='dialog']//input[@name='action' and @value='DROP']") #액션
    NET_FIREWALL_RADIO_DESCRIPTION = (By.XPATH, "//div[@role='dialog']//input[@name='description']") #설명
    NET_FIREWALL_BTN_ADD_RULE = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='규칙 추가']") # 모달 하단 버튼
    NET_FIREWALL_BTN_CANCEL = (By.XPATH, "//div[@role='dialog']//button[normalize-space()='취소']")
    NET_FIREWALL_ADD_BTN = (By.XPATH, "//button[normalize-space()='첫 번째 규칙 추가']") 
    NET_FIREWALL_ADD_BTN_2 = (By.XPATH, "//button[normalize-space()='규칙 추가']") 

    NET_FIREWALL_CHANGE_ORDER = (By.XPATH, "//button[normalize-space()='순서 변경']")
    NET_FIREWALL_DOWN_ORDER = (By.XPATH, "//button[@aria-label='아래로 이동']")
    NET_FIREWALL_UP_ORDER = (By.XPATH, "//button[@aria-label='위로 이동']")
    NET_FIREWALL_ROW_1_PROTOCOL = (By.XPATH, "//tbody/tr[1]/td[2]")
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
    
    DIALOG_PERMISSION_TITLE = (By.XPATH, "//div[@role='dialog' and .//h2[normalize-space()='권한 생성']]")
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

    # 사용자 선택 Autocomplete input (placeholder 기반이 가장 깔끔)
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

    # 권한 옵션(리스트박스는 Portal로 body 밑에 뜰 수 있어서 dialog 스코프 X)
    # "읽기/쓰기", "읽기 전용" 같은 옵션 텍스트로 클릭
    def OPTION_BY_TEXT(option_text: str):
        return (By.XPATH, f"//li[@role='option' and normalize-space()='{option_text}']")
    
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

    # --- Bucket Detail: Permissions ---
    OS_BUCKET_DETAIL_TAB_PERMISSION = (By.XPATH, "//span[normalize-space()='권한']/ancestor::*[@role='button'][1]")
    OS_BUCKET_PERMISSION_BTN_ADD = (By.XPATH, "//button[normalize-space()='권한 추가']")

    # 모달/패널 내 입력들 (name 속성 있으면 제일 안정적)
    OS_BUCKET_PERMISSION_MODAL = (By.XPATH, "//*[contains(@class,'MuiDialog-root') or @role='dialog']")
    OS_BUCKET_PERMISSION_SELECT_USER = (By.CSS_SELECTOR, "select[name='userId']")  # or input[name='userId']
    OS_BUCKET_PERMISSION_SELECT_ROLE = (By.CSS_SELECTOR, "select[name='role']")    # or input[name='role']
    OS_BUCKET_PERMISSION_BTN_SAVE = (By.XPATH, "//button[normalize-space()='저장' or normalize-space()='추가']")

    # 권한 테이블: 사용자명 포함한 row 찾기 (텍스트 기반이라 최소로만 사용)
    OS_BUCKET_PERMISSION_ROW_BY_USER = lambda username: (
        By.XPATH, f"//tr[.//*[normalize-space()='{username}']]"
    )
    OS_BUCKET_PERMISSION_DELETE_BTN_IN_ROW = lambda username: (
        By.XPATH, f"//tr[.//*[normalize-space()='{username}']]//button[normalize-space()='삭제' or @aria-label='delete']"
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

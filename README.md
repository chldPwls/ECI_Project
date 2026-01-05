# 🐞 Bug404 🐞

엘리스의 클라우드 인프라 서비스인 Elice Cloud Infrastructure(ECI)를 대상으로 "Google Cloud와 Jenkins CI 연동"을 통해

✅ **UI E2E 자동화(Selenium + Pytest, POM)**  
✅ **API 테스트 자동화(requests 기반 Pytest)**  
✅ **JMeter 성능 테스트 자동 실행**  
✅ **Allure Report 생성** 

까지 한 번에 수행하는 테스트 자동화 프로젝트입니다.


## 🎯 Target Under Test
<img src="./images/ecihome.png" width="800" />

- **Site**: ECI
- **UI URL**: `https://qatrack.elice.io/eci`
- **API Base URL**: `https://portal.gov.elice.cloud/api` (프로젝트 환경 기준)

## ✅ Key Features
### UI E2E (Selenium + Pytest)
- **Compute > 가상 클러스터**
  - 생성 → 수정 → 삭제(삭제 동의 체크 포함)
- **Compute > 가상머신(VM)**
  - 생성(기본정보 + 네트워킹(서브넷) + 스토리지(블록스토리지))
  - 수정(이름 변경 후 상세 화면 텍스트 반영 검증)
  - 삭제(네트워크 인터페이스 삭제 옵션 체크 + 동의 체크 + 삭제)
- **Compute > 대시보드**
  - 기본 GPU 탭(평균 GPU 사용률 카드) 노출 확인
  - CPU/메모리/네트워크/스토리지 탭 전환 및 그래프 컨테이너 노출 확인

### API Tests (Pytest + requests)
- 인증 토큰 확보(Bearer) 및 공통 헤더 구성
- VM CRUD 시나리오(생성/조회/수정/삭제)
- 테스트 종료 시 생성 리소스 teardown 정리 자동화(resource_manager fixture)

### Performance (JMeter)
- Jenkins에서 `.jmx` 플랜 자동 실행
- `.jtl` 결과 및 HTML Report 생성(구성에 따라)

### Reporting
- Allure 결과 생성 및 Jenkins에서 Report 확인 가능


## 🧱 Tech Stack
- Python / Pytest
- Selenium WebDriver (Chrome)
- requests (API)
- Jenkins (on Google Cloud VM)
- Apache JMeter
- Allure Report


## 📁 Project Structure (example)
```bash
.
├─ src/
│ ├─ pages/ # POM (ClusterPage, VmPage, ComputeDashboardPage ...)
│ ├─ api/ # api_method.py (api_get/post/patch/delete 등)
│ ├─ utils/
│ │ └─ locator.py # XPath/CSS locators
│ └─ ...
├─ tests/
│ ├─ e2e/ # UI E2E tests
│ └─ api/ # API tests
├─ reports/
│ ├─ allure-results/ # Allure raw results
│ └─ screenshots/ # (옵션) 실패 시 스크린샷
├─ jmeter/
│ ├─ plans/ # .jmx
│ └─ results/ # .jtl, html report
├─ conftest.py
├─ requirements.txt
└─ README.md
```

## ⚙️ Prerequisites
- Python 3.x
- Google Chrome / ChromeDriver (CI에서는 headless 사용 가능)
- (선택) Allure CLI
- (선택) JMeter (로컬 실행 시)

## 🔐 환경 변수 설정 (.env)
프로젝트 루트에 .env 파일을 생성하고 다음과 같이 설정합니다.
```bash
MAIN_EMAIL=...
MAIN_PASSWORD=...


SUB_EMAIL=...
SUB_PASSWORD=...
```

## 🚀 Run Locally
### 1) 설치
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```
### 2) 실행
```bash
```
## 🤖 Jenkins (on Google Cloud) CI Flow
Jenkins 파이프라인에서 아래 순서로 실행됩니다.

Checkout

Python dependencies install

API Tests 실행 (Pytest)

UI E2E 실행 (Pytest + Selenium)

Allure results 생성 및 Report 게시/아카이빙

JMeter 실행 및 결과 저장(HTML 리포트 포함)

Jenkins 환경 설정 팁

Jenkins Credentials에 ECI_ID, ECI_PASSWORD 등록

빌드 환경변수로 주입

Headless 실행 옵션/ChromeDriver 설치(또는 컨테이너) 확인

## ✅ Test Coverage 
UI E2E

Virtual Cluster: create → rename → delete

Virtual Machine: create → rename → delete (+ NIC delete option)

Compute Dashboard: GPU 기본 탭 + CPU/Memory/Network/Storage 컨테이너 표시

API

인증 토큰 확보 및 Authorization 헤더 구성

VM CRUD (POST/GET/PATCH/DELETE 및 삭제 상태 검증)

## 📊 Reports
Allure

Raw results: reports/allure-results/

(CI) Jenkins Allure 플러그인으로 빌드별 리포트 확인

JMeter

Results: jmeter/results/*.jtl

HTML Report: jmeter/results/html/ (구성에 따라 다름)

# 최세은 · 개발자 포트폴리오

문제를 정리하고, 필요한 시스템을 만듭니다.

**→ https://cseun.github.io**

AI 업무자동화 직무용 별도 버전: `https://cseun.github.io/ax/` (`ax/index.html`, `ax/style.css`).
이 페이지의 PDF는 `scripts/create_ax_portfolio.py`로 생성하며 `assets/choi-seeun-ax-portfolio.pdf`를 내려받습니다.
AX 버전에는 채용보드 개인 프로젝트를 소개하며, 공개용 화면 자료는 `assets/jobboard-*.png`에 보관합니다.

---

## 프로젝트

| | 프로젝트 | 담당 | 기술 |
| --- | --- | --- | --- |
| 01 | **AX MULTI-ROBOT LOGISTICS** — 팀 E1I6, 담당 파트 FMS AI | **디자인·프론트엔드:** Figma AI·Claude·ChatGPT를 활용한 관제 UI 설계 및 React 구현<br>**통신:** ROS 2·Zenoh 환경 파악 및 ROS 2 Gateway 구현<br>**AI·LLM:** 로컬 LLM 경로 생성·코드 기반 검증·반복 평가 및 시뮬레이션 주행 연동<br>**팀원 담당:** 로봇 측 ROS 2/MQTT 연동, A*·예외 처리 | React, Figma, ROS 2, MQTT |
| 02 | **Kick CAN** — CAN 기반 RC카의 계기판 노드 | Node 2 — CAN 수신 ID·형식·길이 검증, TFT·CLCD·PWM 헤드라이트·부저 출력 | STM32, CAN, SPI, I2C |
| 03 | **SafeKick** — 출발 전 안전 점검을 안내하는 앱 | UI/UX와 앱 서비스 흐름 설계, Claude·Figma AI·Codex를 활용한 프론트엔드 구현·통합 | React Native, Expo, SSE |
| 04 | **음주컷** — 음주 측정 데모와 시제품 제작 | 기획, STM32 상태 머신 설계·시작/측정 신호 처리·LED 상태 제어, 실측 기반 케이스·센서 거치대 모델링 및 STL 출력 | STM32, MQ-3, UART, Fusion 360 |
| 05 | **PLC MPS** — 2인 팀 · 수동 장비 제어와 HMI 화면 구성 | 팀 공통 M/D 레지스터·I/O 주소 범위와 HMI·PLC 쓰기 주체 정의, 수동·자동 동작, 장비 제어, HMI 화면 | MELSEC Q, GX Works2, GT Designer3 |

**기타 · 협업 환경 셋업과 알림 연동:** E1I6 프로젝트의 Jira 스프린트·백로그 운영 방식 설정, Slack에서 Jira 티켓 생성 및 작업 알림 연동, Confluence 문서와 Jira 이슈 연결, GitHub 작업 알림 연동 및 Slackbot 회의 리마인더 설정.

저장소: [Logistics_FMS](https://github.com/E1I6-Logistics/Logistics_FMS) · [Kick CAN Node 2](https://github.com/kick-can/Node_2) · [safe-kick-app](https://github.com/safe-kick/safe-kick-app) · [StmDemo](https://github.com/Umjoo-Cut/StmDemo)

## 경력

| 기간 | 소속 | 역할 |
| --- | --- | --- |
| 2025.04 – 2026.01 | 엑서테크 (프리랜서) | 검사장비 S/W 유지보수·현장 대응, BMS 검사장비 CS·테스트 보조와 C# S/W 유지보수, 미국 현장 파견 2회 (개발 1.5개월 / 비개발 3개월) |
| 2023.09 – 2025.03 | 에어텔닷컴 그룹 | 웹 백엔드 1년 7개월 — PHP / Laravel 기반 상품 · 주문 · 정산 데이터 처리 |
| 2017.12 – 2019.06 | 마케팅하이랜즈 | 비개발 — 베트남 다낭 현지 호텔 B2B 세일즈와 여행 운영 |

## 학력 · 교육

- 신구대학교 IT소프트웨어학과(3년제) 2025년 졸업 · 학부 성적 4.19 / 4.5
- 대한상공회의소 서울기술교육센터 AI융합 로봇 SW개발자 3기 수료 (2026.04.14 ~ 2026.11.09, 950시간)
  - 주요 교육: AI·Python·머신러닝·CNN·OpenCV (100시간) · C/C++·Linux·빌드 (100시간) · ROS·IoT·센서·모터·HMI (140시간) · Cortex-M4·임베디드 펌웨어 (120시간) · PLC·산업용 네트워크 (140시간)
  - ROS 2 Topic·QoS·Launch, Nav2 및 OpenCV 실습

## 기술

- **언어** C / C++ / C# (WinForms) / Python
- **웹 · 백엔드** PHP / Laravel / JavaScript / HTML, MySQL, PostgreSQL, Docker, REST API
- **로봇 · 관제** Linux, ROS 2·Nav2 (교육 실습), MQTT, FastAPI
- **임베디드 · 통신** STM32, CAN / UART / SPI / I2C / PWM
- **앱 · 프론트** React, React Native, Expo
- **협업 · 도구** Git, Jira, Confluence, Figma, Fusion 360

## 연락처

- cseeun98@gmail.com
- [github.com/cseun](https://github.com/cseun)
- [slowbreeze.tistory.com](https://slowbreeze.tistory.com)

---

### 이 저장소에 대하여

GitHub Pages로 서비스되는 정적 사이트입니다. 빌드 도구나 프레임워크 없이 HTML, CSS, JavaScript를 사용합니다.

HMI 엔지니어 지원용 별도 페이지는 `/HMI/`에 있습니다. 기본 포트폴리오는 유지하며, HMI 페이지의 PDF 두 개는 `scripts/create_hmi_pdfs.py`로 생성합니다. 현장 8D 보고서의 고객·설비 식별 정보와 원본은 공개하지 않고 기술 대응만 비식별화해 요약했습니다.

```
index.html      단일 페이지 본문
styles.css      스타일
presentation.js 발표자료 넘김
style-lab.html  디자인 설정 및 미리보기
theme-original.css 적용된 컬러와 카드 설정
.nojekyll       Jekyll 처리 건너뛰기
assets/         이미지와 시연 영상
```

### PDF 다운로드

상단 프로필의 PDF 다운로드 버튼은 `assets/choi-seeun-portfolio.pdf`를 제공합니다.
현재 포트폴리오 PDF는 `scripts/reference_portfolio.py`로 생성합니다(6페이지). FMS 성과·담당 요약과 V0~V3 시험 결과를 각각 한 쪽에 배치합니다.
경력기술서는 `scripts/create_application_pdfs.py`의 `career()` 함수로 생성합니다.
이력서는 `scripts/create_resume.py`로 생성합니다(1페이지).
제출용 요약 문구를 각 스크립트에서 관리하며,
`output/pdf/`에 결과를 저장하고 `assets/`의 포트폴리오 다운로드 파일을 함께 갱신합니다.
웹 본문과 제출용 요약 문구는 따로 관리하므로 내용 수정 시 양쪽을 함께 확인합니다.
기존 `scripts/export_portfolio_pdf.py`는 웹 본문 기반의 상세판 생성용입니다.

필요한 Python 패키지는 `reportlab`, `lxml`, `Pillow`, `pypdf`입니다.
Windows의 맑은 고딕 글꼴을 사용하며, 영상과 전체 발표자료는 클릭 가능한 링크로 연결합니다.

```powershell
python scripts/reference_portfolio.py
python scripts/create_resume.py
```

수정 후 `git push`하면 1~2분 내에 반영됩니다. 이미지를 교체할 때는 `assets/` 안의 파일을 같은 이름으로 덮어쓰면 되고, 가로형은 폭 1200~1400px, 세로형은 700~1000px 정도로 줄여서 올리는 편이 좋습니다.

### 관리자 방문 통계

사이트 하단 관리자 버튼에서 비밀번호로 방문 통계를 확인합니다. 댓글 기능은 제거했습니다. [서버 설정 안내](backend/README.md)를 참고하세요.

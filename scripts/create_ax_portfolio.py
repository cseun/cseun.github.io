"""Build the AX portfolio in the editorial layout of the robotics portfolio."""
from pathlib import Path
import shutil

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output/pdf/choi-seeun-ax-portfolio.pdf"
ASSET = ROOT / "assets" / OUTPUT.name
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

FONT_DIR = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Malgun", str(FONT_DIR / "malgun.ttf")))
pdfmetrics.registerFont(TTFont("Malgun-Bold", str(FONT_DIR / "malgunbd.ttf")))
pdfmetrics.registerFontFamily("Malgun", normal="Malgun", bold="Malgun-Bold")

W, H = A4
NAVY = colors.HexColor("#26354A")
BLUE = colors.HexColor("#526B91")
INK = colors.HexColor("#20242B")
MUTED = colors.HexColor("#667180")
LINE = colors.HexColor("#DCE2EA")
PALE = colors.HexColor("#F1F4F8")
WHITE = colors.white

c = canvas.Canvas(str(OUTPUT), pagesize=A4, pageCompression=1)
c.setTitle("최세은 | AI 업무자동화 포트폴리오")
c.setAuthor("최세은")


def text(value, x, top, width, size=9, leading=None, bold=False, color=INK):
    style = ParagraphStyle(
        "p", fontName="Malgun-Bold" if bold else "Malgun", fontSize=size,
        leading=leading or size * 1.5, textColor=color, wordWrap="CJK",
    )
    p = Paragraph(value, style)
    _, height = p.wrap(width, 1000)
    p.drawOn(c, x, top - height)
    return top - height


def rule(y, x=38, width=W - 76, color=LINE, weight=.7):
    c.setStrokeColor(color)
    c.setLineWidth(weight)
    c.line(x, y, x + width, y)


def image(path, x, top, width, height):
    c.drawImage(ImageReader(str(ROOT / path)), x, top - height, width, height,
                preserveAspectRatio=True, anchor="c", mask="auto")


def cropped_image(path, x, top, width, height, crop):
    """Show a source-image rectangle inside the PDF card without changing the file."""
    reader = ImageReader(str(ROOT / path))
    source_width, source_height = reader.getSize()
    left, upper, right, lower = crop
    scale = width / (right - left)
    bottom = top - height
    c.saveState()
    clipping = c.beginPath()
    clipping.rect(x, bottom, width, height)
    c.clipPath(clipping, stroke=0, fill=0)
    c.drawImage(reader, x - left * scale,
                bottom - (source_height - lower) * scale,
                source_width * scale, source_height * scale)
    c.restoreState()


def link(label, url, x, top, width):
    bottom = text(label, x, top, width, 8.5, bold=True, color=BLUE)
    c.linkURL(url, (x, bottom, x + width, top), relative=0)
    return bottom


def page(section, number):
    rule(H - 30, color=NAVY, weight=.8)
    text("최세은 / AX PORTFOLIO", 38, H - 37, 280, 7.4, bold=True, color=NAVY)
    text(section, W - 183, H - 37, 145, 7.4, color=MUTED)
    rule(32, color=NAVY, weight=.6)
    text("CHOI SEEUN  |  cseun.github.io/ax/", 38, 25, 350, 7, color=MUTED)
    text(f"{number:02d} / 06", W - 93, 25, 55, 7, color=MUTED)


def title(kicker, heading, desc=None):
    y = H - 84
    y = text(kicker, 38, y, W - 76, 8, bold=True, color=BLUE) - 8
    y = text(heading, 38, y, W - 76, 23, leading=31, bold=True, color=NAVY) - 7
    if desc:
        y = text(desc, 38, y, W - 76, 9, color=MUTED) - 13
    rule(y, color=BLUE)
    return y - 17


def paragraph_section(heading, body, y):
    y = text(heading, 38, y, W - 76, 12, bold=True, color=NAVY) - 9
    y = text(body, 38, y, W - 76, 9.2, leading=15) - 21
    rule(y)
    return y - 22


# Profile and experience: same two-column rhythm as the robotics PDF.
page("PROFILE / EXPERIENCE", 1)
c.setStrokeColor(BLUE)
c.setLineWidth(.6)
c.line(187, 70, 187, H - 70)
image("assets/profile.jpg", 49, 754, 124, 165)
side_y = 567
for heading, body in [
    ("연락처", "<b>이메일</b><br/>cseeun98@gmail.com<br/><br/><b>GitHub</b><br/>github.com/cseun"),
    ("학력", "<b>신구대학교</b><br/>IT소프트웨어학과 · 2025년 졸업<br/>학점 4.19 / 4.5"),
    ("전문 교육", "<b>AI융합 로봇 SW개발자 3기</b><br/>대한상공회의소 서울기술교육센터<br/>수료 · 950시간 · 2026.04–11"),
]:
    side_y = text(heading, 38, side_y, 135, 10, bold=True, color=BLUE) - 5
    rule(side_y, 38, 135)
    side_y = text(body, 38, side_y - 9, 135, 8.4, leading=13) - 23

x, width = 204, W - 242
text("AI WORK AUTOMATION PORTFOLIO", x, 754, width, 8, bold=True, color=BLUE)
text("최세은", x, 731, width, 32, leading=41, bold=True, color=NAVY)
text("AX 직무 지원자", x, 678, width, 12, bold=True, color=BLUE)
text("실무자의 작업 흐름을 이해하고 반복되는 확인과 데이터 처리를 소프트웨어로 개선합니다.", x, 648, width, 9, leading=15, bold=True)
rule(587, x, width, BLUE)
text("개발 경험", x, 570, width, 19, bold=True, color=NAVY)
text("웹 백엔드 개발과 제조 현장 대응", x, 540, width, 9, color=BLUE)

y = 508
for date, heading, body in [
    ("2023.09–2025.03", "에어텔닷컴 그룹 · 웹 백엔드", "PHP/Laravel 기반 REST API와 7개 커머스 채널의 상품·예약·정산 데이터 연동, 내부 ERP 유지보수를 담당했습니다. 실무자와 협의해 예약 상태 확인과 요금표 반영 흐름을 개선했습니다."),
    ("2025.04–2026.01", "엑서테크 · 검사장비 S/W", "BMS 검사장비 CS·테스트를 보조하고 C# S/W 유지보수를 수행했습니다. 미국 현장 이슈와 대응 방법을 증상별 공용 페이지로 정리하고 로그 수집 절차를 문서화했습니다."),
]:
    rule(y, x, width)
    text(date, x, y - 11, width, 8, bold=True, color=BLUE)
    text(heading, x, y - 30, width, 11, bold=True)
    y = text(body, x, y - 54, width, 8.8, leading=14) - 22
rule(y, x, width)
text("프로젝트", x, y - 17, width, 10, bold=True, color=NAVY)
text("예약·정산 업무 개선 / 채용보드 / 물류 로봇 LLM 경로 판단 / SafeKick", x, y - 39, width, 8.7, leading=14, color=MUTED)
c.showPage()

# Concrete backend and field-work stories, in full-width rows.
page("WORKFLOW AUTOMATION", 2)
y = title("02 / DEVELOPMENT EXPERIENCE", "예약·정산 업무 흐름 개선", "에어텔닷컴 그룹  |  PHP · Laravel · REST API · ERP")
y = text("예약 담당자가 여러 채널에서 상태를 확인하고 엑셀 요금표를 다시 입력하던 업무를 살폈습니다. 필요한 데이터를 사내에서 처리하고, 확인과 수정이 가능한 화면으로 연결했습니다.", 38, y, W - 76, 9.5, leading=16) - 28
y = paragraph_section("커머스 채널의 데이터 연동", "그립·티몬·위메프·프리즘·11번가·지마켓·카카오쇼핑의 상품·예약·정산 데이터를 REST API와 주기적 배치로 동기화했습니다. 11번가·지마켓 담당자와 API 규격을 직접 협의해 채널마다 다른 데이터 항목과 처리 방식을 맞췄습니다.", y)
y = paragraph_section("실무자가 쓰는 예약·요금 화면", "엑셀 요금표의 내용을 수작업으로 반영하던 흐름을 프로그램에서 처리하도록 바꿨습니다. 채널마다 접속해 확인하던 예약 상태를 한 화면에 모아, 실무자가 바로 확인하고 처리할 수 있게 했습니다.", y)
y = text("제조 현장에서의 장애 대응", 38, y + 1, W - 76, 17, bold=True, color=NAVY) - 9
y = text("엑서테크  |  BMS 검사장비 S/W 유지보수 및 미국 현장 대응", 38, y, W - 76, 8.5, color=BLUE) - 17
rule(y, color=BLUE)
y -= 17
y = text("현장에서 센서 통신 이상과 정전 뒤 MES 재연결 문제를 확인했습니다. 흩어진 기록을 증상별 원인, 확인 순서, 복구 절차로 정리해 공용 문서와 매뉴얼로 남겼습니다. 현장 인력이 직접 절차를 따라 해보고 막히는 부분을 보완했습니다.", 38, y, W - 76, 9.5, leading=16) - 20
link("온라인 AX 포트폴리오  ·  cseun.github.io/ax/", "https://cseun.github.io/ax/", 38, y, 400)
c.showPage()

# Personal product project: decisions, implementation, and a public example screen.
page("PRODUCT PROJECT / JOBBOARD", 3)
y = title("03 / PRODUCT PROJECT", "채용보드 · 공고 탐색부터 지원 준비까지", "개인 프로젝트  |  HTML/CSS/JavaScript · FastAPI · PostgreSQL")
y = text("채용 사이트마다 흩어진 공고와 회사 정보, 지원 준비 기록을 한 흐름에서 다루기 위해 만든 웹 서비스입니다. 공고를 찾은 뒤 내 기준으로 비교하고, 요건에 맞는 경험과 다음 행동을 정리하도록 설계했습니다.", 38, y, W - 76, 9.3, leading=15) - 17
image("assets/jobboard-jobs.png", 38, y, W - 76, 320)
y -= 329
y = text("공개용 예시 화면 · 공고 필터와 관심 상태", 38, y, W - 76, 8.2, color=MUTED) - 17
rule(y)
y -= 15
y = text("공고를 고르고 준비로 연결", 38, y, W - 76, 11.5, bold=True, color=NAVY) - 7
y = text("국내·해외 공고를 직무·경력·지역·회사 등의 조건으로 탐색하고 관심·보류·숨김 상태를 기록합니다. 공고별 필수·우대 요건과 내 경험을 연결해 부족한 부분과 준비할 일을 확인합니다.", 38, y, W - 76, 8.7, leading=14) - 14
y = text("공용 데이터와 개인 기록 분리", 38, y, W - 76, 11.5, bold=True, color=NAVY) - 7
y = text("공고·기업 정보는 공용으로 제공하고, 내 정보·서류·지원 기록은 계정별로 저장합니다. 초대 코드와 로그인으로 보드 접근을 제한합니다. 적합도와 AI 보조 결과는 참고 정보이며 공고 원문을 확인하도록 안내합니다.", 38, y, W - 76, 8.7, leading=14) - 15
link("프로젝트 코드  ·  github.com/cseun/jobboard-collector", "https://github.com/cseun/jobboard-collector", 38, y, 430)
c.showPage()

# LLM project: evidence, implementation scope, and outcome.
page("AI PROJECT / FMS", 4)
y = title("04 / AI PROJECT", "물류 로봇 FMS의 LLM 경로 판단", "7인 팀 프로젝트  |  개인 담당: 로봇 관제 UI·React 프론트엔드와 LLM 경로 판단 실험")
image("assets/fms-dashboard.png", 38, y, W - 76, 208)
y -= 217
y = text("다중 로봇 FMS 관제 화면 · WebSocket 시뮬레이션 위치·활성 경로 표시", 38, y, W - 76, 8.2, color=MUTED) - 16
rule(y)
y -= 18
y = text("없는 길을 만드는 모델 출력", 38, y, W - 76, 12, bold=True, color=NAVY) - 9
y = text("전체 경로를 한 번에 생성하자 지도에 없는 간선이 포함되거나 최단 경로를 벗어났습니다. 현재 위치의 인접 노드만 후보로 주고 다음 노드를 단계적으로 고르도록 바꿨습니다. 모델의 선택은 코드로 연결성과 재방문을 검사했습니다.", 38, y, W - 76, 9, leading=15) - 19
y = text("반복 시험과 적용", 38, y, W - 76, 12, bold=True, color=NAVY) - 9
y = text("7개 모델 × 입력 2종 × 출발·목적지 84쌍 × 5회, 총 5,880회 시험했습니다. Kev 0.8B + 인접 정보 조건은 420/420회 도착, 최단 비용 일치 220/420회(52.4%), 응답 시간 중앙값 0.409초였습니다. 도착 안정성과 응답 시간을 우선해 이 조건을 시뮬레이션 주행에 연결했습니다.", 38, y, W - 76, 9, leading=15) - 18
rule(y)
y -= 12
y = text("V3에서는 모델 8종·컨텍스트 8종을 비교했습니다. Kev 0.8B 기존 입력 57.1%(48/84) → 필수 정보·직선거리 72.6%(61/84), 도착 84/84, 중앙값 0.29초. Kev 4B는 최단 비용 일치 88.1%, 중앙값 0.61초로 비교 기준 유지. RAG는 검토했으나 구축하지 않았습니다. ROS 2/MQTT 연동과 A* 탐색·예외 처리는 팀원 담당입니다.", 38, y, W - 76, 8.4, leading=13, color=MUTED) - 17
link("프로젝트 상세  ·  cseun.github.io/#fms", "https://cseun.github.io/#fms", 38, y, 400)
c.showPage()

# A second project, shown as a project rather than a third keyword.
page("APP PROJECT / SAFEKICK", 5)
y = title("05 / APP PROJECT", "SafeKick 안전 점검 앱", "React Native · Expo · HTTP · SSE  |  개인 담당: 앱 화면 흐름과 프론트엔드")
image("assets/safekick-app-flow.png", 38, y, W - 76, 264)
y -= 273
y = text("면허 등록, 본인 인증, 안전 점검과 결과 확인 화면 흐름", 38, y, W - 76, 8.2, color=MUTED) - 18
rule(y)
y -= 18
y = text("화면과 상태 표시", 38, y, W - 76, 12, bold=True, color=NAVY) - 9
y = text("면허 등록·본인 인증·안전 점검·운행 모니터링 화면을 구현하고, HTTP 결과와 SSE 상태를 앱에 표시했습니다.", 38, y, W - 76, 9.2, leading=15) - 22
y = text("개발 과정의 AI 활용", 38, y, W - 76, 12, bold=True, color=NAVY) - 9
y = text("Claude로 화면 구성 프롬프트를 작성하고 Figma AI로 화면을 제작했습니다. 생성된 React 코드를 Codex에서 검토·구현하는 흐름으로 React Native 앱 작업을 진행했습니다. AI 도구를 개발에 활용한 경험이며, 앱에 AI 기능을 구현했다는 의미는 아닙니다.", 38, y, W - 76, 9.2, leading=15) - 23
rule(y)
y -= 14
y = text("AI융합 로봇 SW개발자 3기 수료. ROS 2·Nav2, OpenCV 등을 실습했으며 음주컷에서는 MQ-3 데이터시트를 AI로 분석해 알코올 농도에 따른 저항 변화와 예열 필요성을 파악하고, 시스템 초기 구동 시 사전 예열하도록 동작 흐름을 개선했습니다. STM32 상태 머신·LED 전환 및 Fusion 360 실측 기반 케이스·센서 거치대 STL 출력도 수행했습니다.", 38, y, W - 76, 8.6, leading=14, color=MUTED) - 18
link("SafeKick 상세  ·  cseun.github.io/#safekick", "https://cseun.github.io/#safekick", 38, y, 400)
c.showPage()

# Show the existing integration flow first, then the message portions of actual notifications.
page("TEAM WORKFLOW / COLLABORATION", 6)
y = title("06 / TEAM WORKFLOW", "팀 작업 환경과 알림 연동", "E1I6 물류 로봇 프로젝트  |  Jira · Confluence · Slack · GitHub")
y = text("7인 팀의 작업 상태, 관련 문서, 코드 변경과 회의 일정을 함께 확인할 수 있도록 Jira 스프린트·백로그 운영 방식을 설정하고 팀 채널을 연결했습니다.", 38, y, W - 76, 9.2, leading=15) - 17
image("assets/collaboration-flow.png", 38, y, 200, 224)
flow_text_y = y - 10
flow_text_y = text("협업 도구 연결 구성", 260, flow_text_y, 290, 12, bold=True, color=NAVY) - 15
flow_text_y = text("Jira에서 스프린트와 백로그를 운영하고, Slack에서 티켓을 생성해 작업 상태 알림을 확인했습니다.", 260, flow_text_y, 290, 9, leading=15) - 15
flow_text_y = text("Confluence 문서와 Jira 이슈를 연결하고, GitHub push·커밋 알림을 Slack 채널로 받았습니다.", 260, flow_text_y, 290, 9, leading=15) - 15
text("이슈·일정·코드 채널을 나눠 기록을 찾기 쉽게 구성하고 Slackbot 회의 리마인더도 설정했습니다.", 260, flow_text_y, 290, 9, leading=15)
y -= 238
y = text("실제 연동 알림 · 메시지 부분 발췌", 38, y, W - 76, 11, bold=True, color=NAVY) - 12
cropped_image("assets/collab-jira-slack.png", 38, y, W - 76, 105, (315, 85, 1350, 295))
y -= 112
y = text("Jira 작업 생성·상태 변경 알림", 38, y, W - 76, 8.1, color=MUTED) - 8
cropped_image("assets/collab-github-slack.png", 38, y, W - 76, 105, (315, 120, 1212, 302))
y -= 112
y = text("GitHub push·커밋 알림", 38, y, W - 76, 8.1, color=MUTED) - 15
rule(y)
y -= 14
link("협업 구성 화면  ·  cseun.github.io/#collaboration", "https://cseun.github.io/#collaboration", 38, y, 420)
c.save()
shutil.copy2(OUTPUT, ASSET)
print(OUTPUT)
print(ASSET)

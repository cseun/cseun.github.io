"""Create the two-page career statement in the source document's table style."""
from pathlib import Path
import shutil

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'pdf' / 'choi-seeun-career-statement.pdf'
ASSET = ROOT / 'assets' / 'choi-seeun-career.pdf'
W, H = A4
LEFT, RIGHT = 45, W - 45
INK = HexColor('#1C2430')
MUTED = HexColor('#4B5563')
RULE = HexColor('#202A35')
LIGHT = HexColor('#CBD1D8')

for name, filename in [('M', 'malgun.ttf'), ('MB', 'malgunbd.ttf')]:
    if name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(name, 'C:/Windows/Fonts/' + filename))
pdfmetrics.registerFontFamily('M', normal='M', bold='MB', italic='M', boldItalic='MB')


class Sheet:
    def __init__(self):
        OUT.parent.mkdir(parents=True, exist_ok=True)
        self.c = canvas.Canvas(str(OUT), pagesize=A4, pageCompression=1)
        self.c.setTitle('최세은 | 경력기술서')
        self.c.setAuthor('최세은')
        self.page = 0
        self.y = H - 39

    def text(self, value, x, y, width, size=8.55, bold=False, leading=None, color=INK):
        style = ParagraphStyle(
            'body', fontName='MB' if bold else 'M', fontSize=size,
            leading=leading or size * 1.48, textColor=color, wordWrap='CJK',
        )
        paragraph = Paragraph(value, style)
        _, height = paragraph.wrap(width, 1000)
        paragraph.drawOn(self.c, x, y - height)
        return height

    def line(self, y, dark=False):
        self.c.setStrokeColor(RULE if dark else LIGHT)
        self.c.setLineWidth(0.8 if dark else 0.45)
        self.c.line(LEFT, y, RIGHT, y)

    def footer(self):
        self.c.setFont('M', 7.5)
        self.c.setFillColor(MUTED)
        self.c.drawString(LEFT, 26, '최세은 · 경력기술서')
        self.c.drawRightString(RIGHT, 26, f'{self.page} / 2')

    def new_page(self):
        if self.page:
            self.footer()
            self.c.showPage()
        self.page += 1
        self.y = H - (39 if self.page == 1 else 38)

    def heading(self, label, gap=11):
        height = self.text(label, LEFT, self.y, RIGHT - LEFT, 10.3, True, 14)
        self.y -= height + 5
        self.line(self.y, True)
        self.y -= gap

    def paragraph(self, label, body):
        height = self.text(label, LEFT, self.y, RIGHT - LEFT, 8.9, True)
        self.y -= height + 3
        height = self.text(body, LEFT, self.y, RIGHT - LEFT, 8.55, leading=12.8)
        self.y -= height + 9

    def table_title(self, title, subtitle):
        h = self.text(f'<b>{title}</b>  <font color="#4B5563">{subtitle}</font>',
                      LEFT, self.y, RIGHT - LEFT, 8.9, leading=12.5)
        self.y -= h + 4
        self.line(self.y, True)
        self.y -= 2

    def row(self, label, body, label_width=106):
        x = LEFT + label_width
        label_h = self.text(label, LEFT, self.y - 3, label_width - 8, 8.25, True, 11.5)
        body_h = self.text(body, x, self.y - 3, RIGHT - x, 8.35, leading=12.2)
        self.y -= max(label_h, body_h) + 7
        self.line(self.y)
        self.y -= 2

    def two_columns(self, left_title, left_body, right_title, right_body):
        width = (RIGHT - LEFT - 16) / 2
        x2 = LEFT + width + 16
        hl = self.text(left_title, LEFT, self.y, width, 8.6, True)
        hr = self.text(right_title, x2, self.y, width, 8.6, True)
        self.y -= max(hl, hr) + 5
        l = self.text(left_body, LEFT, self.y, width, 8.2, leading=12)
        r = self.text(right_body, x2, self.y, width, 8.2, leading=12)
        self.y -= max(l, r) + 11

    def save(self):
        assert self.page == 2
        assert self.y > 48, f'Page 2 overflow: {self.y}'
        self.footer()
        self.c.save()
        shutil.copy2(OUT, ASSET)
        return OUT


def career():
    s = Sheet()
    s.new_page()
    h = s.text('경력기술서', LEFT, s.y, 300, 19, True, 23)
    s.text('최세은', RIGHT - 100, s.y + 2, 100, 9, True)
    s.y -= h + 2
    h = s.text('<b>총 경력 2년 1개월</b> (웹 백엔드 개발 1년 7개월 · 검사장비 기술 지원 6개월)',
               LEFT, s.y, 330, 8, leading=11.5)
    s.text('cseeun98@gmail.com · github.com/cseun', RIGHT - 205, s.y, 205, 7.7, color=MUTED)
    s.y -= h + 7
    s.line(s.y, True)
    s.y -= 8

    s.paragraph('자기PR', '웹 백엔드 개발에서 7개 커머스 채널과 사내 ERP의 예약·정산 데이터를 연동하고 엑셀 요금표 등록 업무를 자동화했습니다. 미국 제조 현장에서는 이차전지 검사장비의 C# 프로그램 셋업·테스트·코드 수정과 판정 로그 분석, 현지 대응 절차 문서화를 수행했습니다. AI·로봇 SW 프로젝트에서는 관제 UI와 LLM 경로 판단을 구현했습니다.')
    s.paragraph('이직사유', '에어텔닷컴 그룹: 경영 악화에 따른 권고사직  |  엑서테크: SW 개발 업무에 집중하기 위해 계약 종료')
    s.line(s.y, True)
    s.y -= 7
    s.two_columns('학력 및 교육', '· 신구대학교 IT소프트웨어학과 졸업 (2025.02, 4.19/4.5)<br/>· AI융합 로봇 SW개발자 3기 수료 (950시간, 2026.04–2026.11)', '자격 및 어학', '· TOEIC Speaking IM2 120점<br/>· 2종 보통 운전면허')

    s.heading('보유 기술', 4)
    s.row('실무', 'PHP · Laravel · REST API · MySQL · C#')
    s.row('프로젝트', 'Python · FastAPI · PostgreSQL · React · React Native · LLM API · Git')
    s.y -= 7

    s.heading('실무 경력', 4)
    s.table_title('엑서테크', '6개월 (2025.04–2025.07, 2025.12–2026.01) · 미국 현장 파견 2회')
    s.row('주요사업', '이차전지 가스 검사장비 개발 및 기술 지원')
    s.row('소속 / 직무', '프리랜서 / 검사장비 기술 지원')
    s.row('주요업무', '· 양산 전 검사장비의 C# 프로그램 셋업·테스트·코드 수정 지원<br/>· 센서값의 의미와 프로그램·펌웨어 버전, 과거 이력을 확인한 뒤 전원·보드·센서·케이블·통신 경로 순차 점검<br/>· 생산 대응 중 발생한 오류를 정리해 하나로 모으는 작업, CS 서포트')
    s.row('주요성과', '· 확인하지 못한 조건은 후속 시험 방법으로 정리<br/>· 계약 종료 시점까지 원인 확정을 못하여 점검 경로와 후속 시험 방법을 문서화하여 책임자와 후임자에게 인계')
    s.y -= 8

    s.table_title('에어텔닷컴 그룹', '1년 7개월 (2023.09–2025.03) · 개발자로 재합류')
    s.row('주요사업', '여행 상품 유통 및 예약·정산 플랫폼 운영')
    s.row('소속 / 직무', '서울 본사 / 웹 백엔드 개발 (정규직)')
    s.row('주요업무', '· 예약·판매 데이터 API와 채널별 정산 백오피스 개발<br/>· 11번가·G마켓 담당자와 API 규격·일정 조율, 여행 상품 연동 및 야간 배치 구축<br/>· 엑셀 요금표 파싱과 제휴사별 양식 다운로드 기능 개발<br/>· 제휴사별로 하던 정산을 하나의 제휴 정산 페이지로 통합')
    s.row('주요성과', '· 7개 커머스 채널과 사내 ERP의 예약·정산 데이터 연동<br/>· 요금표 등록의 반복 입력 업무 자동화<br/>· 제휴딜별로 어떤 예약이 얼마나 판매됐는지 지표를 한눈에 확인 가능')
    assert s.y > 48, f'Page 1 overflow: {s.y}'

    s.new_page()
    s.heading('AI 서비스 프로젝트', 5)
    s.table_title('AI·로봇 부트캠프 맞춤형 채용보드', '개인 프로젝트 (2026.11.09–25)')
    s.row('담당 역할', '서비스 기획, 프롬프트 설계, 풀스택 개발 (FastAPI · PostgreSQL · LLM API)')
    s.row('주요업무', '· 공고 목록·상세 자동 수집, 중복 및 제외 조건 적용, 신규·변경 공고 DB 반영<br/>· 기업 요구 역량과 희망 조건을 비교해 지원 우선순위 설계, 면접·지원 문안 검토에 LLM API 연동<br/>· 모호한 공고의 경량 모델 재판정과 상세 이미지 요건 추출·분류')
    s.row('주요성과', '· 자체 평가에서 상세 이미지 요건 추출 정확도 88% → 94% (+6%p)<br/>· 공용 공고와 사용자별 지원 준비 데이터를 분리하고 탐색부터 지원 준비까지 연결')
    s.y -= 12

    s.table_title('다중 물류 로봇 FMS 및 LLM 경로 판단', '7인 팀 프로젝트 (2026.09.04–11.09)')
    s.row('담당 역할', '관제 UI 설계·React 구현, ROS 2 Gateway 구현, LLM 모델 평가·경로 검증')
    s.row('주요업무', '· PC·Jetson 및 생성형·결정형 모델 비교 후 후보 노드 반복 선택 방식으로 경로 생성<br/>· 생성형 JSON Enum과 결정형 후보 선택으로 출력을 제한하고 코드로 연결성·재방문 검증<br/>· 입력 컨텍스트 8종을 비교해 필수 정보와 직선거리 조건 선정, 시뮬레이션 주행 연동')
    s.row('주요성과', '· Kev 0.8B 최종 정적 시험: 84/84 경로 도착(100%), 최단 거리 일치율 72.6%<br/>· 경로 생성 시간 중앙값 0.29초 (경로마다 5회 반복)')
    s.y -= 12

    s.table_title('모빌리티 안전 점검 앱·측정 장치 개발', 'SafeKick · 음주컷 (2026.05–09)')
    s.row('담당 역할', '서비스 흐름 및 UI 설계, React Native 앱 구현·통합, STM32 센서·상태 제어')
    s.row('주요업무 및 성과', '· SafeKick: 면허 등록·본인 인증·안전 점검·운행·반납 흐름을 설계하고 앱 화면과 상태 전환 구현, 예외 상황 테스트 케이스 작성<br/>· 음주컷: MQ-3 기준값 대비 변화량 측정, 사전 예열 흐름으로 초기 측정 대기 개선, 시작·측정 신호와 상태별 LED 표시 구현<br/>· Fusion 360 실측 기반 케이스·센서 거치대 모델링')
    return s.save()


if __name__ == '__main__':
    print(career())

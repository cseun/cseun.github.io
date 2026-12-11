"""Create HMI-focused portfolio and career PDFs without publishing internal reports."""
from pathlib import Path
import shutil

from PIL import Image as PILImage
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'output' / 'pdf'
OUT.mkdir(parents=True, exist_ok=True)
W, H = A4
L, R = 43, W - 43
INK = '#17242E'
MUTED = '#52636B'
TEAL = '#0D6B62'
LINE = '#D7E0E0'

for key, filename in [('M', 'malgun.ttf'), ('MB', 'malgunbd.ttf')]:
    if key not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(key, 'C:/Windows/Fonts/' + filename))
pdfmetrics.registerFontFamily('M', normal='M', bold='MB', italic='M', boldItalic='MB')


class Document:
    def __init__(self, filename, label):
        self.path = OUT / filename
        self.canvas = canvas.Canvas(str(self.path), pagesize=A4, pageCompression=1)
        self.canvas.setTitle(f'최세은 | HMI {label}')
        self.canvas.setAuthor('최세은')
        self.label = label
        self.page_no = 0
        self.y = 0

    def p(self, text, x=None, y=None, width=None, size=9, bold=False, color=INK, leading=None):
        x = L if x is None else x
        y = self.y if y is None else y
        width = R - x if width is None else width
        style = ParagraphStyle('body', fontName='MB' if bold else 'M', fontSize=size,
                               leading=leading or size * 1.52, textColor=HexColor(color), wordWrap='CJK')
        text = text.replace('습니다. ', '습니다.<br/>')
        paragraph = __import__('reportlab.platypus', fromlist=['Paragraph']).Paragraph(text, style)
        _, height = paragraph.wrap(width, 2000)
        paragraph.drawOn(self.canvas, x, y - height)
        return height

    def rule(self, y=None, dark=False):
        self.canvas.setStrokeColor(HexColor(INK if dark else LINE))
        self.canvas.setLineWidth(.75 if dark else .45)
        self.canvas.line(L, self.y if y is None else y, R, self.y if y is None else y)

    def footer(self):
        self.canvas.setFillColor(HexColor(MUTED))
        self.canvas.setFont('M', 7.5)
        self.canvas.drawString(L, 25, '최세은  ·  HMI 엔지니어')
        self.canvas.drawRightString(R, 25, f'{self.page_no} / 2')

    def page(self, title, eyebrow):
        if self.page_no:
            self.footer()
            self.canvas.showPage()
        self.page_no += 1
        self.y = H - 44
        self.y -= self.p(eyebrow, size=8, bold=True, color=TEAL) + 8
        self.y -= self.p(title, size=22, bold=True, leading=29) + 11
        self.rule(dark=True)
        self.y -= 16

    def section(self, title, description=None):
        self.y -= self.p(title, size=12, bold=True) + 5
        if description:
            self.y -= self.p(description, size=8.3, color=MUTED) + 7
        self.rule()
        self.y -= 8

    def paragraph(self, text, size=8.8, gap=11):
        self.y -= self.p(text, size=size, leading=size * 1.55) + gap

    def row(self, label, body, label_width=105):
        h1 = self.p(label, L, self.y, label_width - 8, 8.4, True, TEAL)
        h2 = self.p(body, L + label_width, self.y, R - L - label_width, 8.55, leading=12.8)
        self.y -= max(h1, h2) + 9
        self.rule()
        self.y -= 6

    def images(self, entries, height=156):
        gap = 12
        width = (R - L - gap) / len(entries)
        for index, (filename, caption) in enumerate(entries):
            x = L + index * (width + gap)
            path = ROOT / 'assets' / filename
            with PILImage.open(path) as image:
                iw, ih = image.size
            scale = min(width / iw, height / ih)
            draw_w, draw_h = iw * scale, ih * scale
            self.canvas.setFillColor(HexColor('#EDF2F0'))
            self.canvas.rect(x, self.y - height, width, height, fill=1, stroke=0)
            self.canvas.drawImage(str(path), x + (width - draw_w) / 2,
                                  self.y - height + (height - draw_h) / 2,
                                  draw_w, draw_h, preserveAspectRatio=True)
            self.p(caption, x, self.y - height - 5, width, 7.7, color=MUTED)
        self.y -= height + 33

    def block(self, name, sub, tagline, items):
        """Toss-style: left company/project summary, right projects with headline and bullets."""
        top = self.y
        lw = 140
        y = top - self.p(name, L, top, lw, 12, True, TEAL) - 3
        for line in sub:
            y -= self.p(line, L, y, lw, 7.9, color=MUTED, leading=11.4) + 1
        y -= 9
        y -= self.p(tagline, L, y, lw, 8.2, leading=12.6)
        rx = L + 158
        rw = R - rx
        ry = top
        for title, headline, bullets in items:
            if headline:
                c = self.canvas
                c.setFillColor(HexColor('#8A949B'))
                c.circle(rx + 4.6, ry - 6.2, 4.6, stroke=0, fill=1)
                c.setFillColor(HexColor('#FFFFFF'))
                p = c.beginPath()
                p.moveTo(rx + 3.2, ry - 3.4)
                p.lineTo(rx + 7.3, ry - 6.2)
                p.lineTo(rx + 3.2, ry - 9.0)
                p.close()
                c.drawPath(p, stroke=0, fill=1)
                ry -= self.p(headline, rx + 15, ry, rw - 15, 8.8, True) + 4
            for label, text in bullets:
                line = f'<font color="{MUTED}"><b>{label}</b></font>  {text}' if label else text
                self.p('•', rx + 3, ry, 8, 8.5)
                ry -= self.p(line, rx + 15, ry, rw - 15, 8.5, leading=12) + 2
            ry -= 6
        self.y = min(y, ry) - 1
        self.rule()
        self.y -= 8

    def save(self, asset_name):
        assert self.page_no == 2, self.page_no
        assert self.y >= 45, f'{self.label} page 2 overflow: {self.y}'
        self.footer()
        self.canvas.save()
        shutil.copy2(self.path, ROOT / 'assets' / asset_name)
        return self.path


def portfolio():
    d = Document('choi-seeun-hmi-portfolio.pdf', '포트폴리오')
    d.page('HMI 엔지니어 포트폴리오', 'CHOI SEEUN  /  PLC · HMI · FIELD TROUBLESHOOTING')
    d.paragraph('신호와 데이터로 동작과 운영을 연결합니다. PLC/HMI와 임베디드 센서 제어부터 현장 로그 분석, API·백오피스 데이터 연동까지 현장에서 바로 작동하는 시스템을 구현해 왔습니다.', 9.5, 16)
    d.section('01  PLC 기반 MPS 공정 제어 | 2인 팀', '금속·비금속 분리 적재·배출 · MELSEC Q / MPS · GX Works2 · GT Designer3')
    d.row('제작 환경', 'H/W: 미쓰비시 Q 시리즈 PLC · MPS 장비 · 서보 모터. S/W: GX Works2(PLC 로직 설계) · GT Designer3(HMI 화면 작화).')
    d.row('PLC 제어', '유도형 근접센서로 금속·비금속을 구분해 적재·배출하는 시퀀스와 비상정지·인터록·자가유지 로직을 구현했습니다.')
    d.row('HMI 구현', 'Main·Equipment·Manual·Servo 화면과 기본 자동·수동·램프·창고 비움 래더를 구성하고 M/D 주소를 확정했습니다.')
    d.row('공통 주소 기준', '작업 전에 M0~M599를 동작·HMI·내부·서보 영역으로, D0~D50+를 수량·시간·서보·설정·알람·창고 상태로 구분했습니다.')
    d.row('쓰기 영역 분리', 'HMI 버튼 입력 M200~M299는 HMI가, 상태 표시 M300~M399는 PLC가 쓰도록 정의했습니다. MPS X00~X1F/Y20~Y5F와 서보 X70~/Y70~도 분리했습니다.')
    d.row('공정 흐름', '전원 ON·서보 원점·운전 준비 → 공급·가공·분배 → 재질 판별. 누적 3개 이하 창고 적재 / 4개 이상 배출 경로, 3초간 소재 미감지 시 초기화 후 대기, 연속 감지 시 공급 단계로 복귀해 반복합니다.')
    d.images([('plc-equipment.jpg', 'Equipment · 동작 상태·수량'),
              ('plc-manual.jpg', 'Manual · 적재·배출 조작'),
              ('plc-servo.jpg', 'Servo · JOG·오류 표시')], height=120)
    d.row('태그 매핑 예시', 'HMI 조작 버튼 → M200~M299 · 서보 현재 위치·속도 → D20~D29 · 에러 번호 → D40~D49')
    d.row('시연 영상', '<link href="https://youtu.be/znzzlSNY5Mo" color="#0D6B62"><u>PLC·HMI 연동 시연 보기 (YouTube · 2분 2초)</u></link>')
    d.section('문제 분석 · 대응', 'PLC·HMI 기능 통합 과정에서 확인한 문제')
    d.row('코드 병합', '래더와 HMI의 주소 기준이 달라질 수 있어 공통 M/D 할당표를 확정하고 병합 시 신호 용도를 맞췄습니다.')
    d.row('서보·수치 문제', '전원 직후 서보 기동 실패에는 초기 타이머로 약 1초 지연을 적용했습니다. HMI 입력 숫자와 PLC 제어에 필요한 시간·속도 단위가 달라 D 레지스터 값을 스케일링했습니다.')
    assert d.y >= 45, f'Portfolio page 1 overflow: {d.y}'

    d.page('로그 분석부터 임시 제어까지, 단계별 현장 대응', 'FIELD CASE  /  SOURCE: ANONYMIZED INTERNAL 8D REPORT')
    d.paragraph('이차전지 가스 검사 중 센서가 출력할 수 없는 오류값이 수신되어 NG가 발생했습니다. 데이터시트·제조사 회신·원시 로그로 수신 상태를 확인하고 임시 처리 규칙을 적용한 뒤 후속 시험을 인계했습니다.', 9.3, 17)
    d.section('02  검사장비 센서 출력 이상 대응', '미국 제조 현장 · 엑서테크 검사장비 기술 지원 · 프리랜서')
    # TODO(확인필요): "약 10회 중 1회"의 단위(제품 10개 / 검사 10회 등)
    d.row('제조사 문의', '센서 제조사와 버전을 확인해 해당 데이터시트와 대조한 결과, 센서가 출력할 수 없는 값이었습니다. 제조사에 문의했고 통신 오류로 보인다는 회신을 받았습니다.')
    d.row('버전·이력', '프로그램·펌웨어 버전과 이전 유사 증상, 기존 점검 기록을 비교해 재발 양상을 확인했습니다.')
    d.row('경로별 점검', '전원·보드·센서·케이블·USB 허브와 통신 경로를 순서대로 점검하고 확인 범위와 결과를 기록했습니다.')
    d.row('원시 로그·빈도', 'HEX/ASCII 원시 로그를 대조해 오류값이 실제로 수신됨을 확인했습니다. 모니터링 결과 오류값은 약 10회 중 1회 꼴로 발생했고, 제품당 20회 검사 기준 1회, 많아도 2회 수준임을 파악해 책임자와 상부에 전달했습니다.')
    d.row('임시 처리 규칙', '제품당 검사 20회 중 첫 회차에 오류값이 발생하면 센서 기본값으로 대체하고, 중간 회차에 발생하면 바로 직전 값으로 대체합니다. 오류값이 5회 이상 발생하면 NG 처리하며, 각 회차마다 실제로 찍힌 값은 로그에 계속 기록합니다. 오류값이 아닌 수신값은 그대로 사용합니다.')
    d.row('후속 시험·인계', '설비 가동 중 확인하지 못한 조건은 후속 시험으로 남겼습니다. 점검 경로·시험 방법을 책임자와 후임자에게 인계했습니다.')
    d.section('03  연관 경험')
    d.row('CAN 기반 RC카', 'RC카의 STM32 계기판 노드에서 CAN으로 수신한 주행·차량 상태 데이터를 TFT 화면에 시각화하고, SPI 공유 버스 및 핀 구성을 체계화했습니다.')
    d.row('음주운전 방지기', 'STM32로 MQ-3 센서의 기준값 대비 변화량을 측정하고, 사전 예열부터 시작·측정 신호 제어 및 상태별 LED 출력 로직을 구현했습니다.')
    d.row('API·데이터 연동', '웹 백엔드 개발 1년 7개월 동안 7개 커머스 채널과 ERP의 예약·정산 데이터를 REST API·주기적 배치로 연동하고 MySQL 기반 백오피스를 개발했습니다. 제휴사별로 하던 정산을 하나의 제휴 정산 페이지로 통합하고, 제휴딜별 예약 판매 지표를 한눈에 볼 수 있게 했습니다.')
    d.section('학력·교육')
    d.row('학력', '신구대학교 IT소프트웨어학과 졸업 · 2025.02 · 4.19/4.5')
    d.row('교육', '대한상공회의소 서울기술교육센터 · AI융합 로봇 SW개발자 3기 수료 · 2026.04–11 · 950시간')
    d.paragraph('고객·설비 식별 정보와 8D 보고서 원본은 공개하지 않았습니다.', 8, 0)
    return d.save('choi-seeun-hmi-portfolio.pdf')


def career():
    d = Document('choi-seeun-hmi-career.pdf', '경력기술서')
    d.page('경력기술서', 'CHOI SEEUN  /  FIELD SOFTWARE · PLC · HMI')
    d.paragraph('<b>총 경력 2년 1개월</b>  ·  검사장비 기술 지원 6개월  ·  웹 백엔드 개발 1년 7개월<br/>cseeun98@gmail.com  ·  github.com/cseun  ·  cseun.github.io/HMI/', 9, 8)
    d.section('직무 요약')
    d.row('PLC · HMI', 'MELSEC Q 시리즈 PLC로 MPS 장비의 금속·비금속 재질 분리 적재·배출 로직을 구현했습니다.')
    d.row('미국 제조 현장', '이차전지 제조 현장에서 검사장비 C# 유지보수와 센서 오류값 원인 분석·대응, 이슈 체계화, CS 서포트를 수행했습니다.')
    d.row('여행사 ERP 백엔드', '7개 커머스 채널과 사내 ERP의 예약·정산 데이터를 연동하는 백엔드를 개발했습니다.')
    d.section('실무 경력')
    d.block('엑서테크', ['검사장비 기술 지원 · 프리랜서', '2025.04–2025.07', '2025.12–2026.01', '6개월 · 미국 현장 파견 2회'],
            '이차전지 가스 검사장비 C# 지원 및 현장 트러블슈팅, 장애 사례 체계화, CS 서포트를 담당했습니다.',
            [('검사장비 C# 지원', '양산 전 셋업 및 양산 중 현장 장비 대응', [
                ('', 'C# 프로그램 셋업·테스트·코드 수정 및 현장 유지보수 지원'),
                ('', '판정 로직과 로그를 대조해 오판정 원인 분석')]),
             ('센서 오류값 대응', '센서 오류값 원인 분석 및 임시 조치', [
                ('', '센서값이 유효 범위를 벗어나 NG 발생'),
                ('', '데이터시트·이력 확인 및 제조사 문의로 통신 오류 가능성 파악'),
                ('', '하드웨어부터 센서 통신까지 전 구간 점검·로그 분석으로 실제 수신 확인'),
                ('', '발생 빈도 모니터링 후 책임자·상부 공유, 임시 처리 로직 적용 및 후속 시험 방법 인계')]),
             ('현장 이슈 정리 및 CS 서포트', '현장 장애 사례 체계화 및 CS 서포트', [
                ('', '분산된 장애 사례를 증상별 점검·조치 절차로 체계화'),
                ('', '현장 CS 서포트 수행 및 인수인계용 대응 매뉴얼 작성')])])
    d.block('에어텔닷컴 그룹', ['웹 백엔드 개발 · 정규직', '2023.09–2025.03', '1년 7개월 · 개발자로 재합류'],
            '7개 커머스 채널과 사내 ERP의 예약·정산 데이터를 연동하고, 제휴 정산 페이지를 구축했습니다.',
            [('채널·ERP 데이터 연동', '7개 커머스 채널·사내 ERP 데이터 연동', [
                ('', 'PHP/Laravel 기반 예약·판매 데이터 API 및 채널별 정산 백오피스 개발'),
                ('', '7개 커머스 채널과 사내 ERP를 REST API·주기적 배치로 연동')]),
             ('제휴 정산 통합 및 판매 지표', '제휴 정산 페이지 통합 및 판매 지표 구현', [
                ('', '제휴사별 정산 업무를 하나의 제휴 정산 페이지로 통합'),
                ('', '제휴딜별 예약·판매 지표를 한눈에 확인하도록 구현')]),
             ('백오피스·요금표 자동화', '백오피스 구축 및 반복 입력 업무 감소', [
                ('', 'MySQL 기반 백오피스 구축 및 엑셀 요금표 파싱 기능 개발'),
                ('', '반복 입력 업무 감소')])])
    assert d.y >= 45, f'Career page 1 overflow: {d.y}'

    d.page('프로젝트 및 교육·기술 기반', 'PROJECT & EDUCATION')
    d.section('프로젝트')
    d.block('PLC 기반 MPS 공정 제어', ['공정 순서와 비상정지·복귀 동작 구성', '2026.05.31–06.05 · 팀 2명', 'MELSEC Q / MPS', 'GX Works2 / GT Designer3'],
            '유도형 근접센서 기반의 금속·비금속 분리 적재·배출 시퀀스와 비상정지 기능을 구현했습니다.',
            [('PLC·HMI 구현', '금속·비금속 분리 공정 PLC 제어 및 HMI 화면 구현', [
                ('', '유도형 근접센서로 금속·비금속을 구분해 창고에 적재·배출하는 투입·가공·분류·적재·배출 시퀀스 래더 구현'),
                ('', '비상정지·인터록 조건과 운전 상태를 유지하는 자가유지 로직 구현'),
                ('', '4개 제어 화면(Main·Equipment·Manual·Servo) 구성과 자동·수동·램프·창고 비움 래더 구현 및 제어 연결'),
                ('', '설비 동작·적재 및 수동 실린더 조작, Servo 티칭·JOG·에러 표시 구현')])])
    d.section('연관 프로젝트와 교육')
    d.row('물류 로봇 FMS', '경량 LLM 및 판단 모델을 비교·평가해 경로 판단 결과를 도출하고,<br/>ROS 2 Gateway로 로봇 주행 노드에 전달해 이동하도록 구현했습니다.')
    d.row('CAN 기반 RC카', 'RC카의 STM32 계기판 노드에서 CAN 수신 정보의 TFT 표시와 SPI 통신 핀 구성을 담당했습니다.')
    d.row('음주운전 방지기', 'STM32로 MQ-3 센서의 기준값 대비 변화량 측정, 시작·측정 신호와 상태별 LED 전환 및 사전 예열 흐름을 구현했습니다.')
    d.row('학력', '신구대학교 IT소프트웨어학과 졸업 (2025.02, 4.19/4.5)')
    d.row(f'교육<br/><font size="7.3" color="{MUTED}">대한상공회의소<br/>서울기술교육센터<br/>2026.04–2026.11</font>',
          'AI융합 로봇 SW개발자 3기 · 950시간<br/>과정 내용: AI·Python·OpenCV, C/C++·Linux, ROS·IoT·센서·모터·HMI, Cortex-M4 임베디드, PLC·산업용 네트워크')
    d.section('기술 기반')
    d.row('설비·현장', 'MELSEC Q · GX Works2 · GT Designer3 · C# 검사장비 · 센서·통신 로그')
    d.row('연관 경험', 'STM32 · CAN · SPI · PHP/Laravel · REST API · MySQL')
    return d.save('choi-seeun-hmi-career.pdf')


if __name__ == '__main__':
    print(portfolio())
    print(career())

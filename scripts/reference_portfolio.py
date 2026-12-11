"""Nine-page editorial portfolio built from the author's project records."""
from create_application_pdfs import *
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
import create_application_pdfs as base

COLORS = {'#17344D':'#26354A','#28659C':'#526B91','#8D505C':'#657695',
          '#647384':'#657184','#DDE5EC':'#DCE2EA','#F0F5F9':'#F1F4F8',
          '#F8EFF1':'#EEF0F6','#F3F6F8':'#F3F5F8'}
base.ACCENT='#657695'
base.NAVY='#26354A'
base.BLUE='#526B91'

class Editorial(Book):
    def text(self,text,x,y,w,size=10,color=NAVY,bold=False,leading=None):
        for old,new in COLORS.items(): text=text.replace(old,new)
        return super().text(text,x,y,w,size,COLORS.get(color,color),bold,leading)
    def rect(self,x,y,w,h,fill=PALE,stroke=None):
        fill=COLORS.get(fill,fill); stroke=COLORS.get(stroke,stroke)
        self.c.setFillColor(HexColor(fill)); self.c.setStrokeColor(HexColor(stroke or fill))
        self.c.rect(x,y-h,w,h,fill=1,stroke=bool(stroke))
    def line(self,y,x=38,w=W-76,color=LINE):
        self.c.setStrokeColor(HexColor(COLORS.get(color,color))); self.c.setLineWidth(.7); self.c.line(x,y,x+w,y)
    def image(self,file,x,y,w,h,caption=None):
        with Image.open(ROOT/'assets'/file) as im:
            iw,ih=im.size; scale=min(w/iw,h/ih); dw,dh=iw*scale,ih*scale
            im=im.convert('RGB'); im.thumbnail((1600,1200))
            data=BytesIO(); im.save(data,format='JPEG',quality=90,optimize=True); data.seek(0)
            self.c.drawImage(ImageReader(data),x+(w-dw)/2,y-h+(h-dh)/2,dw,dh)
        yy=y-h-5
        if caption: yy=self.text(caption,x,yy,w,8,MUTED)-9
        return yy
    def image_card(self,file,x,y,w,h,caption):
        self.rect(x,y,w,h,'#FFFFFF',LINE)
        self.image(file,x+4,y-4,w-8,h-25)
        self.text(caption,x+7,y-h+18,w-14,7.4,BLUE,True)
    def badges(self,items,x,y,w,size=7.5):
        xx=x
        for item in items:
            bw=pdfmetrics.stringWidth(item,'M',size)+14
            if xx+bw>x+w: xx=x; y-=23
            self.rect(xx,y,bw,18,'#F3F5F8',LINE)
            self.text(item,xx+7,y-3,bw-10,size,BLUE,True,leading=11)
            xx+=bw+5
        return y-26

    def qr(self,url,x,y,label,size=45):
        self.rect(x-3,y+3,size+8,size+18,'#FFFFFF')
        q=QrCodeWidget(url); a,b,c,d=q.getBounds(); scale=size/(c-a)
        drawing=Drawing(size,size,transform=[scale,0,0,scale,0,0]); drawing.add(q)
        renderPDF.draw(drawing,self.c,x,y-size)
        self.c.linkURL(url,(x,y-size,x+size,y),relative=0)
        self.text(label,x-3,y-size-3,size+12,6.5,MUTED)
    def title(self,kicker,title,desc=None):
        y=self.page(kicker)
        y=self.text(kicker,38,y,W-76,8,ACCENT,True)-8
        y=self.text(title,38,y,W-76,23,bold=True,leading=30)-8
        if desc:y=self.text(desc,38,y,W-76,9,MUTED)-14
        self.line(y,color=ACCENT)
        return y-14
    def band(self,title,body,x,y,w,h,fill=PALE):
        self.rect(x,y,w,h,fill)
        self.c.setStrokeColor(HexColor(COLORS[BLUE])); self.c.setLineWidth(1.5); self.c.line(x,y,x,y-h)
        yy=self.text(title,x+8,y-7,w-16,9,BLUE,True)-5
        self.text(body,x+8,yy,w-16,8.3,leading=12.5)

def portfolio():
    b=Editorial('choi-seeun-portfolio.pdf',9,'SYSTEM & WORKFLOW PORTFOLIO')
    b.page('PROFILE / SKILLS')
    x=204; w=W-x-38
    b.c.setStrokeColor(HexColor(COLORS[BLUE])); b.c.setLineWidth(.6); b.c.line(187,70,187,H-70)
    b.image('profile.jpg',53,754,119,158)
    y=568
    for title,body in [
        ('연락처','<b>이메일</b><br/>cseeun98@gmail.com<br/><br/><b>GitHub</b><br/>github.com/cseun'),
        ('학력','<b>신구대학교</b><br/>IT소프트웨어학과 · 3년제<br/>2025년 졸업<br/><b>학점 4.19 / 4.5</b>'),
        ('주요 경력','<b>에어텔닷컴 그룹</b><br/>웹 백엔드 · 1년 7개월<br/>2023.09 - 2025.03<br/><br/><b>엑서테크 프리랜서</b><br/>검사장비 S/W · 현장 대응<br/>2025.04 - 2026.01'),
        ('전문 교육','<b>AI융합 로봇 SW개발자 3기</b><br/>대한상공회의소<br/>서울기술교육센터 · 수료 (950시간)')]:
        y=b.text(title,38,y,135,10,BLUE,True)-5; b.line(y,38,135); y-=9
        y=b.text(body,38,y,135,8.5,leading=13)-21
    b.text('SYSTEM & WORKFLOW PORTFOLIO',x,756,w,8,ACCENT,True)
    b.text('최세은',x,733,w,33,bold=True,leading=42)
    b.text('개발자',x,684,w,12,BLUE,True)
    b.text('문제를 정리하고,<br/>필요한 시스템을 만듭니다.',x,656,w-12,9,bold=True)
    b.qr('https://github.com/cseun',W-89,736,'GitHub 저장소',43)
    b.text('주요 분야  FMS UI / AI 경로 판단 / 장치 제어',x,604,w,9,bold=True)
    b.line(584,x,w)
    b.text('01 / SKILLS & EXPERIENCE',x,570,w,8,ACCENT,True)
    b.text('기술 역량과 개발 경험',x,548,w,18,bold=True)
    b.text('화면·데이터·장치 상태를 연결한 구현 경험',x,516,w,9,BLUE)
    y=493
    skills=[
        ('프로그래밍 언어',['C','Python','PHP','JavaScript','C#']),
        ('웹·앱',['Laravel','React','React Native','Expo']),
        ('데이터·통신',['MySQL','REST API','WebSocket','SSE']),
        ('로봇·임베디드',['ROS 2','Zenoh','STM32','CAN','SPI']),
        ('PLC·설계',['GX Works2','GT Designer3','HMI','Fusion 360']),
        ('AI·협업 도구',['Figma AI','Git','Jira','Confluence','Slack'])]
    for label,items in skills:
        b.line(y,x,w)
        b.text(label,x,y-10,w,9,BLUE,True)
        b.badges(items,x,y-32,w)
        y-=67

    y=b.title('02 / PROJECTS','AI 융합 다중 로봇 물류','AX MULTI-ROBOT LOGISTICS  |  팀 E1I6 · 7명 · FMS AI 담당')
    y=b.badges(['Python','React','WebSocket','ROS 2','Zenoh','LLM'],38,y,W-76)
    y=b.text('프로젝트 목표',38,y,W-76,8,ACCENT,True)-5
    y=b.text('주문에 따라 여러 TurtleBot이 물품을 운반하도록 관제하고, 이동 중 상황 판단과 경로 생성을 AI로 확장하는 물류 자동화 시스템입니다.',38,y,W-76,9)-16
    half=(W-86)/2
    b.band('V3 정적 시험 · 도착률','<b>84/84회 · 100%</b><br/>최종 채택 모델 Kev 0.8B',38,y,half,62)
    b.band('V3 정적 시험 · 최단 거리 일치율','<b>61/84회 · 72.6%</b><br/>같은 V3의 기존 입력 57.1% → 최종 입력 72.6%',48+half,y,half,62,'#F8EFF1')
    y-=77
    b.band('개인 담당 · 관제 UI와 LLM 경로 판단',
           'AI 도구로 관제 화면을 설계하고 React·WebSocket으로 로봇 위치와 경로를 표시했습니다.<br/>ROS 2·Zenoh 환경을 파악해 Gateway를 구현하고, LLM의 다음 노드 선택·코드 검증·시뮬레이션 주행을 연결했습니다.',
           38,y,W-76,60)
    y-=72
    y=b.text('시스템 흐름',38,y,W-76,9,ACCENT,True)-5
    flow=[('01  작업 요청','주문·목적지'),('02  FMS 관제','로봇 위치·경로 표시'),('03  LLM 경로','다음 노드 선택·코드 검증'),('04  주행 연동','시뮬레이션 주행')]
    step_w=(W-106)/4
    for i,(title,detail) in enumerate(flow):
        xx=38+i*(step_w+10)
        b.rect(xx,y,step_w,41,'#F3F5F8',LINE)
        b.text(title,xx+7,y-5,step_w-14,8,BLUE,True)
        b.text(detail,xx+7,y-22,step_w-14,7.2,MUTED)
    y-=54
    y=b.text('관제 화면과 시뮬레이션',38,y,W-76,11,bold=True)-9
    b.image_card('fms-demo-system-overview.png',38,y,half,151,'로봇·FMS 연동 구성 · 팀 시연 자료')
    b.image_card('fms-dashboard-live.png',48+half,y,half,151,'React 기반 FMS 관제 화면')
    y-=164; b.line(y); y-=14
    y=b.text('검증 기준',38,y,W-76,9,ACCENT,True)-5
    y=b.text('목표 도착을 우선 확인하고, A* 경로와 AI 경로의 저장된 간선 가중치 합이 같으면 최단 거리 일치로 평가했습니다. 로봇 측 연동과 A*·예외 처리는 팀원 담당입니다.',38,y,W-76,8.6,leading=13)-14
    y=b.link('Figma 설계 보기','https://www.figma.com/make/z7YojOyW17K9Ld52J3RrW2/E1I6---AX-Multi-Robot-Logistics-FMS-Dashboard-Wireframe',y)
    b.link('핵심 기능 시연 영상','https://youtu.be/HqL8_q4xefw',y)

    y=b.title('02 / FMS AI','LLM 경로 판단 · 단계별 시험','장비 비교 → 모델 비교 → 다음 노드 선택 → 최종 입력 조건')
    b.band('V0 · 실행 장비',
           '공통 유효 모델 4종: qwen3:0.6b · llama3.2:3b · qwen3:4b · gemma3:4b<br/><b>정답 경로 일치</b> PC 40/100 (40%) · Jetson 35/100 (35%)<br/><b>경로 생성 응답</b> Jetson이 동일 모델 PC 대비 약 6~9배<br/>결론: 이후 시험 장비로 PC 선택',
           38,y,half,178)
    b.band('V1 · 모델 성능',
           '생성형 전체 경로 직접 생성과 결정형 최단 후보 선택을 별도로 시험했습니다.<br/><b>생성형 최고</b> gemma3 12B · 최단 거리 일치 15/25 (60%) · 1.28초<br/><b>결정형 최고</b> Kev 4B · 최단 후보 선택 215/250 (86%) · 약 0.63초<br/>생성형 PC 유효 경로 144/250 (57.6%); 지도 밖 간선 88/250회',
           48+half,y,half,178,'#F8EFF1')
    y-=190
    b.band('V2 · 선택 방식',
           '다음 노드 후보를 제한하고 코드로 연결성과 재방문을 검증했습니다.<br/>Kev 0.8B + 인접 정보: <b>도착 420/420 (100%)</b><br/>최단 거리 일치 220/420 (52.4%)<br/>경로 생성 시간 중앙값 0.409초',
           38,y,half,151,'#F8EFF1')
    b.band('V3 · 최종 입력 조건',
           'Kev 0.8B + 필수 정보·직선거리: <b>도착 84/84 (100%)</b><br/>최단 거리 일치 61/84 (72.6%)<br/>경로 생성 시간 중앙값 0.29초<br/>같은 V3의 기존 입력 57.1% → 최종 입력 72.6%',
           48+half,y,half,151)
    y-=169
    b.band('최종 모델 선택',
           'Kev 4B는 최단 거리 일치 74/84 (88.1%)로 높았지만 경로 생성 중앙값 0.61초·모델 크기 9.50GB였습니다. 두 모델의 도착률이 같아 속도와 크기를 고려해 Kev 0.8B(0.29초·1.84GB)를 채택했습니다.',
           38,y,W-76,66,'#F8EFF1')
    y-=80
    y=b.text('지표 해석',38,y,W-76,9,ACCENT,True)-5
    y=b.text('V0는 기준 경로와 노드 순서 일치, V1은 완성된 경로의 유효성·최단 거리와 후보 선택, V2·V3는 다음 노드를 반복 선택한 전체 경로의 도착과 최단 거리를 측정했습니다. 단계별 지도와 과제가 달라 하나의 개선율로 연결하지 않습니다.',38,y,W-76,8.5,leading=13)-13
    b.link('모델별 시험 조건과 상세 결과',SITE+'#fms-stage-results-title',y)

    y=b.title('02 / PROJECTS','AX · 문제 해결','경로 판단 실험에서 확인한 문제와 대응 결과')
    cases=[
        ('01 / FMS · AI','경로 선택과 검증',[
            ('문제','생성형 모델이 지도에 없는 간선을 포함한 경로를 출력했습니다.'),
            ('접근','단일 목적지·지도 좌표 조건에 맞춰 A* 경로의 간선 가중치 합을 최단 거리 비교 기준으로 정했습니다. 모델은 다음 노드를 반복 선택하고 코드는 연결성·재방문과 가중치 합을 검증했습니다.'),
            ('결과','V2: 결정형 Kev 0.8B + 인접 정보 조건 선정. 420/420회 도착(100%), 최단 거리 일치율 52.4%(220/420), 중앙값 0.409초. 시뮬레이션 주행에 연동했습니다.')]),
        ('02 / FMS · AI','입력 컨텍스트 최적화',[
            ('문제','이력·거리·방위 정보를 더 많이 제공해도 경로 품질이 향상되지 않고 입력 키 순서에 따라 결과가 달라졌습니다.'),
            ('접근','생성형 4종·결정형 4종 모델과 입력 컨텍스트 8종을 비교해 필수 정보와 직선거리 조건을 선정했습니다.'),
            ('결과','V3: Kev 0.8B의 최단 거리 일치가 기존 컨텍스트 57.1%(48/84)에서 필수 정보·직선거리 조건 72.6%(61/84)로 개선(+15.5%p). 도착 84/84, 경로 생성 중앙값 0.29초.')]),
        ('03 / 음주컷','MQ-3 초기 측정 지연 개선',[
            ('문제','MQ-3의 초기 측정값이 불안정하고 안정화까지 시간이 걸려 측정 지연이 발생했습니다.'),
            ('접근','제조사 데이터시트를 AI로 분석해 알코올 농도에 따른 이산화주석(SnO₂) 감지 소재의 저항 변화 원리와 예열 필요성을 파악했습니다.'),
            ('결과','시스템 초기 구동 단계에서 센서를 사전 예열하도록 동작 흐름을 개선해 측정 요청 후 대기 시간을 줄이고자 했습니다.')])]
    for k,t,rows in cases[:2]:
        b.text(k,38,y,W-76,8.5,ACCENT,True)
        yy=b.text(t,38,y-16,W-76,14,bold=True,leading=19)-9
        for label,body in rows:
            b.text(label,45,yy,52,9.5,ACCENT,True)
            yy=b.text(body,104,yy,W-142,9.5,leading=15)-9
        y=min(y-164,yy-5)
        b.line(y,color=ACCENT); y-=15

    projects=[
        ('kickcan-real-card.jpg','01 / EMBEDDED','CAN 기반 RC카 계기판','개인 담당 · Node 2 | STM32 · CAN · SPI','ICD 기반 수신 명령·데이터 타입·출력 대상 정의<br/>CAN 프레임 ID·형식·길이 검증 및 상태 갱신<br/>TFT 2대·CLCD·조명·부저 출력 매핑<br/>SPI 공유·개별 CS 제어, 핀맵·배선 구성','https://github.com/kick-can/Node_2'),
        ('safekick-app-flow.png','02 / APP & DEVICE','SafeKick 안전 앱','React Native · Expo · HTTP · SSE','가입·면허·QR·셀피 인증·안전 점검 화면 구현<br/>Claude·Figma AI·Codex로 코드 검토·통합 / HTTP·SSE 연동<br/>데모 장치 지원 및 제출 영상 기획·편집','https://github.com/safe-kick/safe-kick-app'),
        ('umjoo-case.jpg','03 / SENSOR & PROTOTYPE','음주 측정 데모와 시제품','개인 담당 · STM32 데모 · Fusion 360','MQ-3 데이터시트 AI 분석·초기 구동 시 사전 예열<br/>상태 머신 설계·시작/측정 신호·LED 전환<br/>Fusion 360 실측 케이스·센서 거치대 및 STL 출력<br/>얼굴 인식·실제 하드웨어 최종 통합은 팀원 담당','https://github.com/Umjoo-Cut/StmDemo')]
    details=[
        ('CAN으로 받은 차량 상태를 화면·조명·부저로 표시하는 계기판 노드입니다.', ['C','STM32','CAN','SPI','I2C','PWM'],
         '여러 출력 장치의 상태와 버스 연결 정리', 'CAN 수신 데이터의 형식과 출력 대상, 공유 SPI 장치의 선택 신호를 명확히 정의해야 했습니다.', 'ICD에 맞춰 ID·형식·길이를 검증하고, TFT별 CS와 핀맵을 정의해 화면·조명·부저로 상태를 매핑했습니다.'),
        ('가입부터 면허·본인 인증, 안전 점검과 운행 상태 확인을 연결한 앱입니다.', ['React Native','Expo','HTTP','SSE'],
         '인증·점검·운행 상태를 화면으로 연결', '여러 인증 단계와 서버에서 전달하는 운행 상태를 앱 흐름에 반영해야 했습니다.', '가입·면허·QR·셀피·점검 화면을 구현하고 HTTP 요청과 SSE 상태 수신을 화면 흐름에 연결했습니다.'),
        ('MQ-3 센서 측정 데모와 센서·버튼을 담는 실측 케이스를 제작했습니다.', ['C','STM32','MQ-3','Fusion 360'],
         'MQ-3 초기 측정 지연', '초기 측정값이 불안정하고 센서가 안정화될 때까지 대기 시간이 필요했습니다.', '데이터시트를 AI로 분석해 예열 필요성을 확인하고 초기 구동 단계에 사전 예열을 배치해 요청 후 대기 시간을 줄이고자 했습니다.')]
    for (file,k,t,tech,body,url),(desc,tags,issue,problem_text,response) in zip(projects,details):
        y=b.title(k,t,desc)
        y=b.badges(tags,38,y,W-76)
        b.text('담당 역할',38,y,W-76,11,bold=True)
        y-=24
        for i,role in enumerate([r for r in body.split('<br/>') if '팀원 담당' not in r]):
            b.text(f'{i+1:02d}',38,y,25,8,BLUE,True)
            y=b.text(role,72,y,W-110,9,leading=14)-9
        y-=6; b.line(y); y-=15
        b.image_card(file,38,y,W-76,205,'주요 구현 · '+t)
        y-=222
        y=b.text('문제 해결',38,y,W-76,11,bold=True)-9
        b.rect(38,y,W-76,108,'#F3F5F8',LINE)
        yy=b.text(issue,49,y-10,W-98,10,BLUE,True)-7
        b.text('문제',49,yy,42,8,ACCENT,True)
        yy=b.text(problem_text,94,yy,W-143,8.5,leading=13)-7
        b.text('대응',49,yy,42,8,ACCENT,True)
        b.text(response,94,yy,W-143,8.5,leading=13)
        b.link('프로젝트 상세 / 코드',url,y-119)

    y=b.title('02 / FACTORY AUTOMATION','PLC 기반 MPS 공정 제어','금속·비금속 분리 적재·배출  |  2인 팀')
    y=b.badges(['PLC Ladder','MELSEC Q','GX Works2','GT Designer3','HMI'],38,y,W-76)
    y=b.text('유도형 근접센서로 소재를 판별하고, 공급·가공·분배 후 누적 수량에 따라 창고 적재와 배출을 나누는 공정입니다.',38,y,W-76,9,leading=14)-12
    left=(W-86)*.48; right=W-86-left
    b.image_card('plc-mps-station.png',38,y,left,120,'MPS 공정 장치 · 투입·가공·적재·배출')
    b.image_card('plc-control-panel.png',48+left,y,right,120,'PLC 제어반 · CPU 및 입출력 모듈')
    y-=131
    b.text('PROCESS FLOW',38,y,W-76,8,ACCENT,True)
    y-=17
    process=[('01  공급·가공·분배','소재 순차 이송'),('02  재질 판별','금속·비금속'),('03  창고 적재','누적 3개 이하'),('04  배출 경로','누적 4개 이상')]
    pw=(W-106)/4
    for i,(title,detail) in enumerate(process):
        xx=38+i*(pw+10)
        b.rect(xx,y,pw,42,'#F3F5F8',LINE)
        b.text(title,xx+7,y-5,pw-14,7.8,BLUE,True)
        b.text(detail,xx+7,y-23,pw-14,7.2,MUTED)
    y-=54; b.line(y,color=ACCENT); y-=12
    y=b.text('담당 역할',38,y,W-76,10,bold=True)-6
    for label,body in [
        ('공정 시퀀스','공급 → 가공 → 분배 → 재질 판별 → 적재·배출. 누적 3개 이하는 창고 적재, 4개 이상은 배출 경로로 분기했습니다.'),
        ('안전·복귀','비상정지·인터록·자가유지와 서보 원점 복귀·위치 티칭·JOG 동작을 구성했습니다.'),
        ('HMI·신호','Main·Equipment·Manual·Servo 화면을 제작하고 M/D·I/O 주소 및 HMI·PLC 쓰기 영역을 정의했습니다.')]:
        b.text(label,38,y,92,8,BLUE,True)
        y=b.text(body,132,y,W-170,8,leading=12)-6
    y-=3; b.line(y,color=ACCENT); y-=12
    y=b.text('공정과 HMI 화면',38,y,W-76,10,bold=True)-8
    unit=(W-96)/3
    for i,(file,caption) in enumerate([
        ('plc-equipment.jpg','Equipment · 동작 상태·수량'),
        ('plc-manual.jpg','Manual · 적재·배출 조작'),
        ('plc-servo.jpg','Servo · 원점·티칭·JOG')]):
        xx=38+i*(unit+10)
        b.image_card(file,xx,y,unit,119,caption)
    y-=131; b.line(y,color=ACCENT); y-=12
    y=b.text('문제 분석 · 대응',38,y,W-76,10,bold=True)-8
    for label,body in [
        ('주소 병합','기능별 래더와 HMI를 합칠 때 M/D 주소표로 신호 용도를 맞췄습니다.'),
        ('서보 기동','전원 직후 기동 실패 조건을 확인해 초기 명령을 약 1초 지연했습니다.'),
        ('수치 입력','HMI 입력과 PLC 제어의 시간·속도 단위가 달라 D 레지스터 값을 스케일링했습니다.')]:
        b.text(label,38,y,82,8,ACCENT,True)
        y=b.text(body,122,y,W-160,8,leading=12)-5
    b.link('PLC·HMI 연동 시연 영상','https://youtu.be/znzzlSNY5Mo',y-4)

    y=b.title('03 / EXPERIENCE','주요 이력','웹 백엔드 개발 및 현장 장비 경험')
    for date,title,body,h in [
        ('2025.04 - 2026.01','엑서테크 | 프리랜서','BMS 검사장비 CS 및 테스트 보조와 C# S/W 유지보수<br/>미국 현장 파견 2회<br/>검사장비 테스트·유지보수 1.5개월 / 장비 셋업·CS 3개월',128),
        ('2023.09 - 2025.03','에어텔닷컴 그룹 | 웹 백엔드','PHP / Laravel 기반 상품·주문·정산 데이터 처리<br/>커머스 채널 상품 연동과 내부 ERP 유지보수<br/>재직 중 소속 변경: 마케팅하이랜즈 → 에어텔닷컴',128),
        ('2017.12 - 2019.06','마케팅하이랜즈 | 여행 OP · 비개발','베트남 다낭 현지 파견, 호텔 B2B 세일즈와 여행 운영<br/>예약·정산·고객 대응 및 호텔 협업',116)]:
        b.text(date,38,y,122,8,BLUE,True)
        b.text(title,174,y,W-212,12,bold=True)
        tags=['C#','검사장비','현장 로그'] if '엑서테크' in title else (['PHP','Laravel','MySQL','REST API'] if '웹 백엔드' in title else ['예약·정산','현지 운영'])
        b.badges(tags,174,y-24,W-212)
        b.text('• '+body.replace('<br/>','<br/>• '),174,y-50,W-212,8.5,leading=13)
        y-=h; b.line(y,color=BLUE); y-=17
    b.save()
    shutil.copy2(b.path,ROOT/'assets'/b.path.name)

if __name__=='__main__':portfolio()



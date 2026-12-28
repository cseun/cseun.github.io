// Run with Node.js, Playwright and Chrome on macOS.
const { chromium } = require('playwright');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const assets = path.resolve(__dirname, '../assets');
const base = 'https://cseun.github.io/DX/';
const link = (href,text)=>`<a href="${href}">${text} ↗</a>`;
const img = (file,alt)=>`<img src="${pathToFileURL(path.join(assets,file))}" alt="${alt}">`;
const contact = [link('mailto:cseeun98@gmail.com','cseeun98@gmail.com'),link('https://github.com/cseun','GitHub'),link(base,'웹 포트폴리오')].join('　');
const style = `@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#233954;font:10.5pt/1.55 Arial,"Apple SD Gothic Neo",sans-serif;word-break:keep-all;-webkit-print-color-adjust:exact}
article{width:210mm;height:296.8mm;position:relative;padding:13mm 15mm 18mm;break-after:page}article:last-child{break-after:auto}
header,footer{display:flex;justify-content:space-between;align-items:center;font:700 9pt Arial;letter-spacing:.5px}
header{border-bottom:2px solid #163654;padding-bottom:10px;margin-bottom:23px}
footer{position:absolute;bottom:10mm;left:15mm;right:15mm;border-top:1px solid #bdcddd;padding-top:10px;color:#506580}
h1,h2,h3,p,figure{margin:0}h1{font-size:23pt;line-height:1.26;letter-spacing:-1px;color:#102e50;margin:9px 0 12px}h2{font-size:14pt;border-bottom:1.5px solid #264868;padding-bottom:6px;margin:23px 0 4px}h3{font-size:12pt;margin-bottom:5px}small,.caption{font-size:9pt;color:#506580}b{color:#133d68}a{color:#1b5279;text-underline-offset:3px;font-size:9.5pt;font-weight:700}
.tag{font:bold 9pt Arial;letter-spacing:1px;color:#8a550a}.lead{font-size:12pt;line-height:1.55;font-weight:600}
.row{display:grid;grid-template-columns:29% 1fr;gap:14px;border-bottom:1px solid #d4dfe8;padding:12px 0}
.row:last-child{border:0}.row small{display:block;margin-top:3px}.row p{margin:0}
.flow,.pics,.cols{display:flex;gap:10px;margin:17px 0}.flow>div,.pics figure,.cols>div{flex:1;min-width:0}
.flow>div{background:#edf3f9;border-radius:6px;padding:13px;font-size:9.8pt}.flow b{display:block;margin-bottom:5px;font-size:10.5pt}.flow>div:last-child{background:#193957;color:white}.flow>div:last-child b{color:#ffdb95}
img{width:100%;display:block;object-fit:contain}figcaption{text-align:center;font-size:9pt;margin-top:6px;color:#405877}.box{background:#edf3f9;border-left:4px solid #bd852f;padding:15px 17px;margin:16px 0}
.intro{display:grid;grid-template-columns:145px 1fr;align-items:center;gap:28px;margin:25px 0}.intro h1{font-size:29pt}.intro img{border-radius:7px}
.links{margin-top:14px}.cols{align-items:center;gap:20px}.cols p+p{margin-top:10px}
.bar{display:grid;grid-template-columns:155px 1fr 77px;align-items:center;gap:12px;margin:10px 0;font-size:10pt}.bar i{background:#e6edf5}.bar em{display:block;height:11px;background:#33628c}
.career{font-size:10pt}.career .row{padding:9px 0;grid-template-columns:26% 1fr}.career h2{margin-top:17px}.career p+p{margin-top:6px}.career .box{margin:12px 0}.career h1{font-size:21pt}.career header{margin-bottom:16px}
.portfolio article:is(:first-child,:nth-child(5),:nth-child(7)) .row{padding:8px 0}
.portfolio article:first-child .intro{margin:12px 0}
.portfolio article:first-child .box{margin:8px 0}.portfolio article:first-child .row{padding:6px 0}
.portfolio article:nth-child(7) .cols{margin:12px 0}
.portfolio article:nth-child(7) .cols img{height:148px;margin-bottom:8px}
.career article:first-child .row{padding:15px 0}.career article:nth-child(2) .row{padding:6px 0}
.career article:nth-child(2) h2{margin-top:13px}
`;
const title=(tag,h,lead,meta='')=>`<div class="tag">${tag}</div><h1>${h}</h1><p class="lead">${lead}</p>${meta?'<p class="caption" style="margin-top:8px">'+meta+'</p>':''}`;
const row=(name,body,meta='')=>`<div class="row"><div><b>${name}</b>${meta?'<small>'+meta+'</small>':''}</div><div>${body.split('|').map(t=>'<p>'+t+'</p>').join('')}</div></div>`;
const flow=(...cells)=>'<div class="flow">'+cells.map(([a,b])=>'<div><b>'+a+'</b>'+b+'</div>').join('')+'</div>';
const box=(txt)=>'<div class="box">'+txt+'</div>';
const pics=(...cells)=>'<div class="pics">'+cells.map(([f,t])=>'<figure>'+img(f,t)+'<figcaption>'+t+'</figcaption></figure>').join('')+'</div>';
const links=(...cells)=>'<div class="links">'+cells.map(([url,t])=>link(url,t)).join('　')+'</div>';
const experience='ERP 백엔드 개발 1년 7개월　·　검사장비 기술 지원 6개월';
const travelOps=['에어텔닷컴 그룹', '다낭 지사에서 호텔 예약과 매입·정산 내역을 관리하고, 현지 업체 및 직원과 일정을 조율하며 고객 문의에 대응했습니다.', '2017.06–2019.06<br>2022.12–2023.08<br>여행 운영 · 총 2년 10개월'];
const edu='대한상공회의소 서울기술교육센터 · AI융합 로봇 SW개발자 3기 수료';
const school='신구대학교 IT소프트웨어학과 졸업 · 3년제 · 학점 4.19 / 4.5';
const tech=()=>row('백엔드 · 데이터','PHP · Laravel · CodeIgniter · Python · FastAPI<br>MariaDB · PostgreSQL · Eloquent ORM · SQLAlchemy · Redis')+row('연동 · 웹','REST API · XML · JSON · Excel 파싱 · Laravel Scheduler<br>JavaScript · jQuery · React · WebSocket')+row('장비 · 개발 환경','C# · C · STM32 · CAN · PLC · HMI　/　Docker · Composer · Git');
const erp='에어텔닷컴 그룹 · 2023.09–2025.03 · ERP 백엔드 개발·유지보수 1년 7개월';
const field='엑서테크 · 프리랜서 · 2025.04–07 / 2025.12–2026.01 · 미국 현장 파견 2회';
const ax='React · WebSocket · ROS 2 · Zenoh · Python · LLM';
const src='https://github.com/E1I6-Logistics/Logistics_FMS/commit/';
const portfolio=[
['PROFILE',`<div class="intro">${img('profile.jpg','최세은')}<div><div class="tag">제조 DX / ERP 개발 지원</div><h1>최세은</h1><p class="lead">여행사 ERP 백엔드를 개발하고<br>검사장비 소프트웨어를 유지보수했습니다.</p><p style="margin:12px 0">${experience}</p>${contact}</div></div>`+
box('호텔 예약과 정산을 담당한 뒤 같은 회사에서 ERP 개발자로 근무하며 제휴사 주문 연동과 입금 대조를 자동화했습니다. 미국 제조 현장에서는 센서 수신 이상을 추적하고 C# 검사 프로그램을 수정했습니다.')+
'<h2>경력과 교육</h2>'+row('로봇 SW 교육',edu,'2026.04–11 · 950시간')+row('엑서테크','미국 현장 파견 2회 · 이차전지 검사장비 기술 지원','2025.04–07 / 2025.12–2026.01')+row('에어텔닷컴 그룹','여행사 ERP 개발·유지보수 · 제휴사 API 연동 · 정산 자동화','2023.09–2025.03')+row(...travelOps)+row('학력',school,'2020.02–2025.02')+
'<h2>주요 기술</h2>'+tech()+links([base+'#erp','ERP 개발'],[base+'#field','검사장비'],[base+'#plc','PLC·HMI'],[base+'#fms','AX 물류 로봇'],[base+'#jobboard','채용보드'])],
['ERP / SETTLEMENT',title('01　/　ERP BACKEND','제휴사별 정산을 한 화면으로 통합','제휴사마다 다른 주문·정산 데이터를 공통 형식으로 변환하고, 입금 대조부터 주문별 차액 확인까지 한 화면에서 처리하도록 개발했습니다.',erp)+
flow(['01　자료 수집','API의 정산 예정액·확정일과 엑셀의 판매액·할인·수수료'],['02　정산 내역 변환','제휴사별 계산 기준을 적용하고 입금번호로 연결'],['03　입금 대조','입금별 합계를 비교하고 차액이 발생한 주문을 추적'])+
'<h2>누적 정산액 검증과 파일 단위 롤백</h2>'+row('문제','입금 한 건에 정산 파일을 여러 번 나눠 올릴 수 있었습니다. 개별 파일은 입금액보다 작아도 합계가 입금액을 넘을 수 있었습니다.')+row('저장 기준','파일 하나를 트랜잭션으로 묶고 커밋 직전에 기존 정산액과 신규 정산액을 합산했습니다.')+
box('<b>신규 정산액이 양수이고 누적액이 입금액을 초과하는 경우</b><br>예외를 발생시켜 이번 파일에서 저장한 상세 행을 롤백했습니다. 기존에 확정된 내역은 유지했습니다.')+
'<h2>주문과 입금 내역의 차액 추적</h2>'+
row('정산 누락','결제에 주문이 연결되지 않은 경우와 주문에 정산 상세가 없는 경우를 구분해 담당자가 누락 지점을 확인할 수 있게 했습니다.')+row('수수료 대조','주문번호와 정산 신청번호로 Eloquent 모델을 연결했습니다. 주문 수수료가 0원일 때 정산 상세의 실제 차감액을 사용하도록 계산식을 정의했습니다.')+row('부분 취소','신청번호별로 판매와 취소 금액을 합산했습니다. 전액 상계되면 저장하지 않고 부분 취소는 양쪽 행을 남겨 차액을 추적할 수 있게 했습니다.')+links([base+'#erp','ERP 정산 구조와 상세 구현'])],
['ERP / INTEGRATION',title('01　/　API & BATCH','주문 동기화와 정산 자동화','외부 API의 응답과 사내 주문 데이터를 연결하고, 일괄 처리 중 발생하는 누락과 중복을 관리했습니다.',erp)+
'<h2>외부 API 오류와 배치 중복 대응</h2>'+row('주문 역추적','판매 완료 목록에 오류가 발생해 정산 API에서 해당 날짜의 정산 예정 건을 추렸습니다. 주문번호와 상품 순번으로 ERP 주문을 찾고 이미 처리한 주문은 건너뛰었습니다.')+row('정산 배치','매일 새벽 2시에 정산 내역을 조회해 일별 예상액과 실제 입금액이 같을 때만 상품별로 나눠 등록했습니다. Laravel Scheduler의 withoutOverlapping()으로 같은 배치의 동시 실행을 막았습니다.')+
'<h2>Redis를 활용한 상품별 XML 재사용</h2>'+flow(['야간 배치','상품별 XML을 생성해 채널과 상품번호를 조합한 키로 저장'],['목록 요청','캐시에서 XML을 조회하고 누락된 상품만 새로 변환'],['응답 조립','기존 XML과 새로 변환한 XML을 합쳐 목록으로 반환'])+
row('변환 오류 처리','개별 상품의 변환이 실패하면 상품번호와 오류 메시지를 남기고 다음 상품을 처리했습니다.')+
row('수정 요청 처리','ERP에서 상품 수정을 요청하면 Redis에 표시했습니다. 배치가 요청을 확인한 경우에만 API를 호출하고 통신 예외가 발생하면 표시를 유지했습니다.')+
'<h2>구매 확정·반품 동기화의 조회 조건</h2>'+row('복합 인덱스','한 주문에 여러 상품이 있어 주문번호와 상품 순번으로 대상을 구분했습니다. 두 열에 복합 인덱스를 추가하고 조회 결과가 여러 건이면 중복을 기록한 뒤 갱신을 건너뛰었습니다.')],
['FIELD SUPPORT',title('02　/　C# & SENSOR LOGS','이차전지 검사장비의 센서 이상 추적','가스 검사 중 간헐적으로 NG가 발생해 원시 로그를 대조하고, 현장 책임자와 협의한 임시 판정 기준을 C# 프로그램에 반영했습니다.',field)+
'<h2>측정 범위를 벗어난 수신값 추적</h2>'+flow(['원시 로그 대조','HEX·ASCII 로그에서 프로그램이 65,535를 수신한 기록 확인'],['사양과 사례 비교','데이터시트의 측정 범위와 다른 사업장의 사례·버전 대조'],['제조사 문의 및 점검','통신 오류 가능성을 확인하고 비가동 시간에 전원·보드·배선 점검'])+
'<h2>원본 로그 보존과 판정값 분리</h2>'+row('수신 기록','제품 한 개를 20회 검사하는 동안 오류값이 보통 한 번, 많을 때는 두 번 들어왔습니다. 발생 빈도와 점검 결과를 현장 책임자에게 보고했습니다.')+row('임시 판정 로직','실제 수신값을 먼저 기록하고 판정에만 대체값을 적용했습니다. 첫 회차 오류에는 센서 기본값을, 이후 오류에는 직전 회차 값을 사용했습니다.')+box('<b>채널별 누적 오류가 5회에 이르면 대체를 중단하고 NG로 판정</b><br>원본 로그, 채널별 오류 이력, 현장 조치와 후속 점검 방법을 정리해 본사에 인계했습니다.')+
'<h2>일부 채널 수신 중단과 점검 절차 문서화</h2>'+row('통신 구간 확인','시리얼 모니터에서 일부 채널의 출력 중단을 확인하고 통신 구간 점검을 요청했습니다. 배선 재연결 후 통신이 복구됐고, 해당 배선이 인접 채널에도 영향을 줄 수 있는 I²C 데이터선임을 확인했습니다.')+row('유사 장애 대응','복구 후 다른 배선의 역할을 추가로 조사해 증상별 확인 순서를 정리했습니다. 유사 장애 때 이 기록으로 점검 우선순위를 정하고 공용 대응 문서에 남겼습니다.')+links([base+'#field','현장 점검과 판정 흐름도'])],
['PLC & HMI',title('03　/　MPS CONTROL','PLC 수동 제어와 HMI 조작 화면','작업자가 창고별 적재 상태를 확인하고 원하는 칸의 소재를 꺼낼 수 있도록 수동 운전 로직과 HMI 화면을 구현했습니다.','2026.05.31–06.05 · 교육 프로젝트　/　MELSEC Q · GX Works2 · GT Designer3')+
pics(['plc-equipment.jpg','공정 상태와 작업 수량'],['plc-manual.jpg','창고 선택과 수동 배출'],['plc-servo.jpg','서보 위치·속도와 알람'])+
'<h2>창고 6칸의 배출 동작을 하나의 시퀀스로 통합</h2>'+
row('반복 로직 분석','창고 칸마다 반복되는 래더에서 달라지는 값은 층과 좌우 위치였습니다. 칸별로 다른 값을 변수로 분리했습니다.')+
flow(['창고 칸 선택','HMI에서 배출할 칸을 선택하고 소재 유무 확인'],['위치 변환','소재가 있는 칸의 층과 좌우 위치를 변수에 저장'],['공통 배출','같은 배출 시퀀스에 선택한 위치를 전달해 이동'])+
'<h2>조작 명령과 설비 상태 분리</h2>'+row('PLC·HMI 신호 매핑','HMI 버튼 명령은 M200~M299, 상태 표시는 M300~M399에 배정했습니다. 작업 수량은 금속과 비금속을 구분해 D0와 D1에 저장했습니다.')+
row('터치 조작','적재 상태를 표시하는 Word Lamp 아래에 터치 스위치를 겹쳐 배치해 작업자가 화면에서 확인한 칸을 바로 선택할 수 있게 했습니다.')+
row('입력 단위 변환','HMI에서 입력한 가공 시간과 JOG 속도를 D 레지스터로 받아 PLC 제어에 사용하는 단위로 변환했습니다.')+
row('서보 기동','전원 인가 직후 기동 명령이 나가는 조건을 확인하고 초기 타이머로 서보 기동을 약 1초 늦췄습니다.')+links(['https://youtu.be/znzzlSNY5Mo','MPS 장비 시연'],[base+'#plc','제어반과 신호 주소표'])],
['AX MULTI-ROBOT LOGISTICS',title('04　/　ROBOT FMS','로봇 관제와 LLM 경로 탐색','관제 화면에 로봇별 이동 경로를 표시하고, LLM이 선택한 경로를 시뮬레이션과 실제 로봇의 주행 예약에 연결했습니다.','2026.09.04–11.09 · 교육 프로젝트　/　'+ax)+
'<div class="cols"><div>'+img('fms-dashboard-live.png','FMS 관제 지도')+'</div><div><h3>로봇별 위치와 활성 경로 표시</h3><p>React와 WebSocket으로 로봇 상태를 갱신했습니다. 늦게 도착한 이전 정보가 최신 위치를 덮어쓰지 않도록 로봇별 갱신 시각을 비교했습니다.</p>'+links([src+'948fc12','관제 화면 코드'],[src+'5c727bf','경로 표시'])+'</div></div>'+
row('주행 요청 연동','ROS 2·Zenoh 환경의 기존 Gateway에서 주행 요청 로직을 수정했습니다. 로봇이 대기 중인지, 경로의 시작점이 현재 점유 지점과 일치하는지 확인한 뒤 선택한 경로를 예약 로직에 전달했습니다.')+
'<h2>전체 경로 생성에서 다음 지점 선택으로</h2>'+row('경로 검증','LLM이 지도에 없는 구간을 선택해 현재 지점과 연결된 후보만 제시했습니다. 같은 방향의 구간 재사용을 막고 각 지점은 두 번까지 방문할 수 있게 했습니다.')+
row('비교 실험','시뮬레이터의 최단 경로 탐색을 다익스트라에서 A*로 변경했습니다. 모델 8종에 입력 조건 8가지를 적용해 목적지 도착 여부와 A* 기준 비용 일치 여부를 비교했습니다.')+
'<h3 style="margin-top:14px">Kev 0.8B · 정적 지도 84쌍 중 A*와 비용이 같은 경로</h3>'+
[['기본 정보 + 경로 이력',48],['기본 정보만 제공',59],['기본 정보 + 직선거리',61]].map(([k,n])=>`<div class="bar">${k}<i><em style="width:${n/84*100}%"></em></i><b>${n} / 84</b></div>`).join('')+
'<small>기본 정보는 지도 연결 구조, 현재 지점, 목적지, 이동 후보와 구간별 비용입니다.</small>'+
box('직선거리를 추가한 조건에서 Kev 4B와 0.8B 모두 84쌍에서 목적지에 도착했습니다. 4B는 최단 비용 일치가 13건 더 많았고, 시연에는 경로 생성 시간 중앙값이 더 짧은 0.8B를 선택했습니다(0.29초, 4B는 0.61초).')+
links([src+'0dbecce','주행 연동 코드'],[src+'cf2452a','A* 변경 코드'],[base+'#fms','실험 자료와 시뮬레이션 영상'])],
['DATA & DEVICES',title('05　/　PERSONAL PROJECT','채용보드 · 공고 통합과 일괄 수정','여러 사이트의 공고를 직무별로 비교하고 서류 준비부터 면접 결과까지 관리하는 채용보드를 기획하고 개발했습니다.','2026.11 시작　/　Python · FastAPI · PostgreSQL · SQLAlchemy · LLM API')+
'<div class="cols"><div>'+img('jobboard-jobs.png','채용보드 공개용 예시')+'</div><div><h3>일괄 변경 충돌과 전체 롤백</h3><p>DB 사본에서 공고를 수정하는 사이 서버 값이 바뀌면 일부 항목만 반영되는 문제가 있었습니다.</p><p>수정 전 값·목표값·현재 값을 대조해 충돌이 하나라도 있으면 변경 파일 전체를 롤백했습니다.</p></div></div>'+
row('복수 직무 분리','LLM으로 직무별 업무와 요건을 나누고 모집표와 직접 대조했습니다. 원본 키와 정규화한 직무명으로 직무별 키를 만들어 재등록 시 기존 행을 갱신했습니다.')+
row('원문 대조','LLM이 텍스트 공고에서 추출한 문구를 Python으로 원문과 대조했습니다. 저장된 텍스트를 다시 분석할 때는 검수값을 유지하고 빈 항목만 채웠습니다.')+
links(['https://github.com/cseun/jobboard-collector','채용보드 코드'],[base+'#jobboard','처리 흐름과 테스트'])+
'<h2>06　/　STM32 장비 데이터 수신과 상태 제어</h2>'+
'<div class="cols"><div>'+img('kickcan-real-card.jpg','RC카 TFT 계기판')+'<h3>RC카 계기판 · CAN</h3>수신한 속도와 배터리 잔량, 장애물 정보를 두 TFT 화면에 표시했습니다. 전진과 후진을 전환할 때 이전 방향의 경고와 거리를 초기화했습니다.</div><div>'+img('umjoo-demo.jpg','MQ-3 센서 측정')+'<h3>알코올 센서 시제품 · ADC</h3>첫 측정값과 이후 값의 차이를 계산했습니다. 압력 신호를 모사한 버튼을 놓으면 측정을 중단하고 감지 결과와 시도 횟수를 초기화했습니다.</div></div>'+
links(['https://github.com/kick-can/Node_2','계기판 코드'],['https://github.com/Umjoo-Cut/StmDemo','측정 제어 코드'])]
];
const career=[
['EXPERIENCE',title('제조 DX / ERP 개발　·　최세은','경력기술서',experience)+ '<div class="links">'+contact+'</div>'+
'<h2>에어텔닷컴 그룹　·　ERP 백엔드 개발·유지보수</h2><small>2023.09–2025.03　/　1년 7개월　/　PHP · Laravel · CodeIgniter · MariaDB · Redis</small>'+
row('사내 ERP','여행상품 예약·주문·정산 관리 기능 개발 및 유지보수')+
row('제휴사 연동','판매 채널별 API 연동 및 상품·주문 데이터 동기화')+
row('정산 자동화','제휴사별 정산 자료 통합, 입금 대조 배치 및 차액 조회 화면 개발')+
'<h2>엑서테크　·　이차전지 검사장비 기술 지원</h2><small>2025.04–2025.07 · 2025.12–2026.01　/　6개월　/　프리랜서 · 미국 현장 파견 2회</small>'+
row('센서 수신 이상 추적','가스 검사 중 수신한 65,535를 원시 로그와 데이터시트에서 대조했습니다. 제조사에 문의해 통신 오류 가능성을 확인하고 전원·보드·배선을 점검했습니다.')+
row('C# 오류 처리','현장 책임자와 협의한 임시 판정 기준을 반영했습니다. 실제 수신값과 채널별 오류 이력을 남기고 누적 오류가 5회에 이르면 대체를 중단해 NG로 판정했습니다.')+
row('장애 대응 문서화','채널 수신 중단이 복구된 뒤 다른 배선의 역할을 조사해 점검 순서를 정리했습니다. 유사 장애에 활용하고 공용 대응 문서에 남겼습니다.')+
'<h2>여행 운영　·　베트남 다낭 지사</h2>'+row(...travelOps)],
['PROJECTS & SKILLS',title('최세은　/　제조 DX · ERP 개발','프로젝트와 기술 역량','')+
'<h2>PLC·HMI 기반 MPS 공정 제어</h2><small>2026.05.31–06.05　/　MELSEC Q · GX Works2 · GT Designer3</small>'+
row('수동 운전 제어','창고 6칸의 소재 유무를 확인하고 층과 좌우 위치를 변수로 전달하는 공통 배출 시퀀스를 구현했습니다. 초기 타이머로 서보 기동을 약 1초 늦췄습니다.')+
row('HMI 화면 구현','창고 적재 상태와 작업 수량, 서보 위치와 알람을 표시했습니다. HMI 명령과 상태 표시를 M200번대와 M300번대로 분리하고 가공 시간과 속도 입력을 PLC 제어 단위로 변환했습니다.')+
'<h2>AX MULTI-ROBOT LOGISTICS</h2><small>2026.09.04–11.09　/　'+ax+'</small>'+
row('관제 화면','React와 WebSocket으로 로봇별 위치와 활성 경로를 표시했습니다. 수신 데이터의 갱신 시각을 비교해 최신 상태를 유지했습니다.')+
row('Gateway 주행 연동','기존 ROS 2·Zenoh 기반 Gateway의 주행 요청 로직을 수정했습니다. LLM이 선택한 경로를 시뮬레이션과 실제 로봇의 주행 예약에 연결했습니다.')+
row('LLM 경로 평가','연결된 후보에서 다음 지점을 선택하는 로직을 구현하고 A*를 기준으로 모델 8종을 비교했습니다. 정적 지도의 출발지·목적지 84쌍에서 Kev 0.8B에 직선거리를 추가하자 최단 비용 일치가 59건에서 61건으로 늘었습니다.')+
'<h2>개인 프로젝트와 장비 제어 실습</h2>'+
row('채용보드','변경 파일의 항목별 충돌을 검사하고 SQLAlchemy 트랜잭션으로 전체 롤백을 구현했습니다. LLM으로 분리한 직무별 요건을 모집표와 대조하고 원본 공고와 연결했습니다.','개인 개발 · 2026.11 시작')+row('STM32','CAN으로 수신한 주행 정보를 TFT 계기판에 표시하고, 알코올 센서 시제품에서 측정 중단과 재시도를 처리하는 상태 머신을 구현했습니다.')+
'<h2>기술 및 교육</h2>'+tech()+row('학력 · 교육',school+'<br>'+edu+' · 950시간','2020.02–2025.02<br>2026.04–11 수료')]
];
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
 for(const [key,doc] of Object.entries({portfolio,career})){
  const page=await browser.newPage();
  const label=key==='career'?'경력기술서':'포트폴리오';
  await page.goto(pathToFileURL(path.join(__dirname,'../DX/style.css')).href); await page.setContent(`<!doctype html><html lang="ko"><meta charset="utf-8"><title>최세은 · 제조 DX / ERP ${label}</title><style>${style}</style><body class="${key}">${doc.map(([name,body],i)=>`<article><header><span>최세은　/　DX · ERP</span><span>${name}</span></header><main>${body}</main><footer><span>최세은　·　${label}</span><span>${i+1}　/　${doc.length}</span></footer></article>`).join('')}</body></html>`);
  await page.evaluate(()=>Promise.all([...document.images].map(x=>x.decode())));
  const gaps=await page.evaluate(()=>[...document.querySelectorAll('article')].map(e=>Math.floor(e.querySelector('footer').getBoundingClientRect().top-e.querySelector('main').getBoundingClientRect().bottom)));
  console.log(key,gaps);
  if(gaps.some(n=>n<10))throw Error('Page overflow: '+key);
  await page.pdf({path:path.join(assets,'choi-seeun-dx-'+key+'.pdf'),printBackground:true,preferCSSPageSize:true});
 }
 }finally{await browser.close()}
})();

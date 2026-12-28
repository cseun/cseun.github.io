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
.portfolio article:is(:first-child,:nth-child(2),:nth-child(4),:nth-child(6)) .row{padding:8px 0}
.portfolio article:nth-child(2) h2{margin-top:16px}.portfolio article:nth-child(2) .row{padding:17px 0}.portfolio article:nth-child(2) .flow>div{padding:17px}.portfolio article:first-child .intro{margin:12px 0}
.portfolio article:first-child .box{margin:8px 0}.portfolio article:first-child .row{padding:6px 0}
.portfolio article:nth-child(6) .cols{margin:12px 0}
.portfolio article:nth-child(6) .cols img{height:148px;margin-bottom:8px}
.career article:first-child .row{padding:16px 0}.career article:nth-child(2) .row{padding:10px 0}
.career article:nth-child(2) h2{margin-top:13px}
`;
const title=(tag,h,lead,meta='')=>`<div class="tag">${tag}</div><h1>${h}</h1><p class="lead">${lead}</p>${meta?'<p class="caption" style="margin-top:8px">'+meta+'</p>':''}`;
const row=(name,body,meta='')=>`<div class="row"><div><b>${name}</b>${meta?'<small>'+meta+'</small>':''}</div><div>${body.split('|').map(t=>'<p>'+t+'</p>').join('')}</div></div>`;
const flow=(...cells)=>'<div class="flow">'+cells.map(([a,b])=>'<div><b>'+a+'</b>'+b+'</div>').join('')+'</div>';
const box=(txt)=>'<div class="box">'+txt+'</div>';
const pics=(...cells)=>'<div class="pics">'+cells.map(([f,t])=>'<figure>'+img(f,t)+'<figcaption>'+t+'</figcaption></figure>').join('')+'</div>';
const links=(...cells)=>'<div class="links">'+cells.map(([url,t])=>link(url,t)).join('　')+'</div>';
const experience='ERP 백엔드 개발 1년 7개월　·　검사장비 기술 지원 6개월';
const travelOps=['에어텔닷컴 그룹', '다낭 지사에서 호텔 예약과 매입·정산 내역을 관리하고, 현지 업체와 일정을 조율했습니다.', '2017.06–2019.06<br>2022.12–2023.08<br>여행 운영 · 총 2년 10개월'];
const edu='대한상공회의소 서울기술교육센터 · AI융합 로봇 SW개발자 수료';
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
['ERP / INTEGRATION & SETTLEMENT',title('01　/　ERP BACKEND','여행사 ERP 개발과 외부 시스템 연동','예약·상품·주문·정산 관리 기능을 개발하고 유지보수했습니다. 판매 채널마다 다른 데이터 형식과 정산 기준을 통합해 입금액을 자동 대조하고 차액을 주문별로 확인할 수 있게 했습니다.',erp)+
flow(['01　주문·정산 자료 수집','제휴사 API와 엑셀에서 주문 상태, 판매액, 할인액, 수수료 수집'],['02　정산 기준 통합','제휴사별 계산 기준을 적용하고 입금번호로 정산 내역 연결'],['03　입금 대조','예정액과 실입금액을 비교하고 차액이 발생한 주문 확인'])+
'<h2>판매 채널 연동과 업무 자동화</h2>'+
row('외부 API 연동','상품·예약 정보를 제휴사별 요청 형식에 맞게 변환하고 주문 상태를 ERP와 동기화했습니다. API 응답과 ERP 저장값을 대조해 주문이 연결되지 않은 지점을 찾았습니다.')+
row('정산 대조 자동화','매일 제휴사별 정산 예정액과 실제 입금액을 대조해 합계가 일치하면 상품별로 나눠 등록했습니다. Laravel Scheduler로 같은 배치의 중복 실행을 막았습니다.')+
row('배치와 Redis 캐싱','목록 요청마다 전체 상품을 XML로 변환하는 작업이 반복됐습니다. 야간 배치로 상품별 XML을 미리 생성해 Redis에 저장하고, 요청 시 캐시에 없는 상품만 변환했습니다.')+
'<h2>정산 데이터 검증과 차액 추적</h2>'+
row('파일 단위 트랜잭션','입금 한 건에 정산 파일을 나눠 등록할 때 누적 정산액을 검증했습니다. 검증에 실패하면 해당 파일의 변경만 취소하고 앞서 확정한 내역을 유지했습니다.')+
row('정산 예외 관리','주문 미연결과 정산 상세 누락을 구분하고, 부분 취소나 수수료 차이로 정산액이 달라지면 원본 주문과 정산 내역을 대조할 수 있게 했습니다.')+
links([base+'#erp','ERP 정산 구조와 상세 구현'])],
['FIELD SUPPORT',title('02　/　C# & SENSOR LOGS','이차전지 검사장비의 센서 이상 추적','가스 검사 중 간헐적으로 NG가 발생해 원시 로그를 대조하고, 현장 책임자와 협의한 임시 판정 기준을 C# 프로그램에 반영했습니다.',field)+
'<h2>측정 범위를 벗어난 수신값 추적</h2>'+flow(['원시 로그 대조','HEX·ASCII 로그에서 측정 범위를 벗어난 값의 수신 시점 확인'],['사양과 사례 비교','데이터시트의 측정 범위와 다른 사업장의 사례·버전 대조'],['제조사 문의 및 점검','통신 오류 가능성을 확인하고 비가동 시간에 전원·보드·배선 점검'])+
'<h2>원본 로그 보존과 판정값 분리</h2>'+row('현장 협의','반복 검사 중 나타난 오류의 빈도와 통신 구간 점검 결과를 현장 책임자에게 보고하고, 일시적인 오류와 반복 오류를 구분할 임시 기준을 협의했습니다.')+box('<b>실제 수신값과 채널별 오류 이력을 보존했습니다.</b><br>매 회차의 수신값을 먼저 기록한 뒤 검사 판정에만 임시 기준을 적용했습니다. 반복 오류가 기준에 이르면 값 대체를 중단하고 NG로 판정했습니다.')+row('본사 인계','원본 로그에 현장 조치와 시험 결과를 연결하고 후속 점검 방법을 정리해 본사에 전달했습니다.')+
'<h2>일부 채널 수신 중단과 점검 절차 문서화</h2>'+row('통신 구간 확인','시리얼 모니터에서 일부 채널의 출력 중단을 확인하고 통신 구간 점검을 요청했습니다. 배선 재연결 후 통신이 복구됐고, 해당 배선이 인접 채널에도 영향을 줄 수 있는 I²C 데이터선임을 확인했습니다.')+row('유사 장애 대응','복구 후 다른 배선의 역할을 추가로 조사해 증상별 확인 순서를 정리했습니다. 유사 장애 때 이 기록으로 점검 우선순위를 정하고 공용 대응 문서에 남겼습니다.')+links([base+'#field','현장 점검과 판정 흐름도'])],
['PLC & HMI',title('03　/　MPS CONTROL','PLC 수동 제어와 HMI 조작 화면','작업자가 창고별 적재 상태를 확인하고 원하는 칸의 소재를 꺼낼 수 있도록 수동 운전 로직과 HMI 화면을 구현했습니다.','2026.05.31–06.05 · 교육 프로젝트　/　MELSEC Q · GX Works2 · GT Designer3')+
pics(['plc-equipment.jpg','공정 상태와 작업 수량'],['plc-manual.jpg','창고 선택과 수동 배출'],['plc-servo.jpg','서보 위치·속도와 알람'])+
'<h2>창고 6칸의 배출 동작을 하나의 시퀀스로 통합</h2>'+
row('반복 로직 분석','창고 칸마다 반복되는 래더에서 달라지는 값은 층과 좌우 위치였습니다. 칸별로 다른 값을 변수로 분리했습니다.')+
flow(['창고 칸 선택','HMI에서 배출할 칸을 선택하고 소재 유무 확인'],['위치 변환','소재가 있는 칸의 층과 좌우 위치를 변수에 저장'],['공통 배출','같은 배출 시퀀스에 선택한 위치를 전달해 이동'])+
'<h2>조작 명령과 설비 상태 분리</h2>'+row('PLC·HMI 신호 매핑','HMI 조작 명령과 PLC 상태 표시를 서로 다른 주소 영역에 배정했습니다. 작업자는 공정 화면에서 소재별 작업 수량과 창고 적재 상태를 확인할 수 있습니다.')+
row('창고 선택','적재 상태 표시와 터치 영역을 겹쳐 배치해 작업자가 화면에서 소재를 확인한 칸을 바로 선택할 수 있게 했습니다.')+
row('입력 단위 변환','HMI에서 입력한 가공 시간과 JOG 속도를 D 레지스터로 받아 PLC 제어에 사용하는 단위로 변환했습니다.')+
row('서보 기동','전원 인가 직후 기동 명령이 나가는 조건을 확인하고 초기 타이머를 적용해 서보 기동 명령을 지연시켰습니다.')+links(['https://youtu.be/znzzlSNY5Mo','MPS 장비 시연'],[base+'#plc','제어반과 신호 주소표'])],
['AX MULTI-ROBOT LOGISTICS',title('04　/　ROBOT FMS','로봇 관제와 LLM 경로 탐색','관제 화면에 로봇별 이동 경로를 표시하고, LLM이 선택한 경로를 시뮬레이션과 실제 로봇의 주행 예약에 연결했습니다.','2026.09.04–11.09 · 교육 프로젝트　/　'+ax)+
'<div class="cols"><div>'+img('fms-dashboard-live.png','FMS 관제 지도')+'</div><div><h3>로봇별 위치와 활성 경로 표시</h3><p>React와 WebSocket으로 로봇 상태를 갱신했습니다. 늦게 도착한 이전 정보가 최신 위치를 덮어쓰지 않도록 로봇별 갱신 시각을 비교했습니다.</p>'+links([src+'948fc12','관제 화면 코드'],[src+'5c727bf','경로 표시'])+'</div></div>'+
row('주행 요청 검증','기존 ROS 2·Zenoh 기반 Gateway의 주행 요청을 수정했습니다. 로봇이 대기 중이고 출발점이 현재 점유 지점과 일치할 때 경로를 예약 로직에 전달했습니다.')+
'<h2>전체 경로 생성에서 다음 지점 선택으로</h2>'+row('경로 검증','LLM이 지도에 없는 구간을 선택해 현재 지점과 연결된 후보만 제시했습니다. 같은 방향의 구간 재사용을 막고 각 지점은 두 번까지 방문할 수 있게 했습니다.')+
row('비교 실험','시뮬레이터의 최단 경로 탐색을 다익스트라에서 A*로 변경했습니다. 모델 8종에 입력 조건 8가지를 적용해 목적지 도착 여부와 A* 기준 비용 일치 여부를 비교했습니다.')+
'<h3 style="margin-top:14px">Kev 0.8B · 정적 지도 84쌍 중 A*와 비용이 같은 경로</h3>'+
[['기본 정보 + 경로 이력',48],['기본 정보만 제공',59],['기본 정보 + 직선거리',61]].map(([k,n])=>`<div class="bar">${k}<i><em style="width:${n/84*100}%"></em></i><b>${n} / 84</b></div>`).join('')+
'<small>기본 정보는 지도 연결 구조, 현재 지점, 목적지, 이동 후보와 구간별 비용입니다.</small>'+
box('정적 지도에서 세 조건 모두 목적지에 도착했습니다. 경로 이력을 빼자 최단 비용 일치가 48건에서 59건으로 늘었고, 후보별 직선거리를 추가하자 61건으로 늘었습니다.')+
links([src+'0dbecce','주행 연동 코드'],[src+'cf2452a','A* 변경 코드'],[base+'#fms','실험 자료와 시뮬레이션 영상'])],
['DATA & DEVICES',title('05　/　PERSONAL PROJECT','채용보드 · 공고 통합과 일괄 수정','여러 사이트의 공고를 직무별로 비교하고 서류 준비부터 면접 결과까지 관리하는 채용보드를 기획하고 개발했습니다.','2026.11 시작　/　Python · FastAPI · PostgreSQL · SQLAlchemy · LLM API')+
'<div class="cols"><div>'+img('jobboard-jobs.png','채용보드 공개용 예시')+'</div><div><h3>일괄 변경 충돌과 전체 롤백</h3><p>DB 사본에서 공고를 수정하는 사이 서버 값이 바뀌면 일부 항목만 반영되는 문제가 있었습니다.</p><p>수정 전 값·목표값·현재 값을 대조해 충돌이 하나라도 있으면 변경 파일 전체를 롤백했습니다.</p></div></div>'+
row('직무 분리와 검수','텍스트와 이미지 공고에서 LLM으로 업무와 요건을 추출했습니다. 여러 직무는 모집표와 직접 대조한 뒤 직무별로 저장하고 원본 공고와 연결했습니다.')+
row('사용자별 데이터 관리','공고와 기업 정보는 공유하고, 개인 프로필과 지원 기록은 사용자별로 분리해 본인만 조회·수정할 수 있도록 접근 권한을 설정했습니다.')+
links(['https://github.com/cseun/jobboard-collector','채용보드 코드'],[base+'#jobboard','처리 흐름과 테스트'])+
'<h2>06　/　STM32 장비 데이터 수신과 상태 제어</h2>'+
'<div class="cols"><div>'+img('kickcan-real-card.jpg','RC카 TFT 계기판')+'<h3>RC카 계기판 · CAN</h3>수신한 속도와 배터리 잔량, 장애물 정보를 두 TFT 화면에 표시했습니다. 전진과 후진을 전환할 때 이전 방향의 경고와 거리를 초기화했습니다.</div><div>'+img('umjoo-demo.jpg','MQ-3 센서 측정')+'<h3>알코올 센서 시제품 · ADC</h3>첫 측정값과 이후 값의 차이를 계산했습니다. 압력 신호를 모사한 버튼을 놓으면 측정을 중단하고 감지 결과와 시도 횟수를 초기화했습니다.</div></div>'+
links(['https://github.com/kick-can/Node_2','계기판 코드'],['https://github.com/Umjoo-Cut/StmDemo','측정 제어 코드'])]
];
const career=[
['EXPERIENCE',title('제조 DX / ERP 개발　·　최세은','경력기술서',experience)+ '<div class="links">'+contact+'</div>'+
'<h2>에어텔닷컴 그룹　·　ERP 백엔드 개발·유지보수</h2><small>2023.09–2025.03　/　1년 7개월　/　PHP · Laravel · CodeIgniter · MariaDB · Redis</small>'+
row('사내 ERP','PHP·Laravel 기반 예약·상품·주문·정산 관리 기능 개발 및 유지보수')+
row('제휴사 연동','판매 채널별 API 연동 및 상품·주문 데이터 동기화')+
row('정산 자동화','제휴사별 정산 자료 통합, 입금 대조 배치 및 차액 조회 화면 개발')+row('배치·캐싱','야간 배치를 통한 상품 XML 사전 생성 및 Redis 캐싱')+row('데이터 정합성','정산 파일별 트랜잭션 적용 및 누적 정산액 검증')+
'<h2>엑서테크　·　이차전지 검사장비 기술 지원</h2><small>2025.04–2025.07 · 2025.12–2026.01　/　6개월　/　프리랜서 · 미국 현장 파견 2회</small>'+
row('미국 현장 지원','검사장비 설치·시험 지원 및 시리얼 통신 로그를 활용한 센서 이상 추적')+
row('C# 프로그램 개선','원본 수신값과 판정값 분리, 채널별 오류 기록 및 임시 판정 기준 반영')+
row('장애 대응 문서화','배선별 이상 증상과 복구 절차 정리, 유사 장애 대응 및 본사 인계')+
'<h2>여행 운영　·　베트남 다낭 지사</h2>'+row(travelOps[0],'호텔 예약·매입·정산 내역 대조 및 현지 업체 일정 조율',travelOps[2])],
['PROJECTS & SKILLS',title('최세은　/　제조 DX · ERP 개발','프로젝트와 기술 역량','')+
'<h2>PLC·HMI 기반 MPS 공정 제어</h2><small>2026.05.31–06.05　/　MELSEC Q · GX Works2 · GT Designer3</small>'+
row('수동 운전 제어','창고별 적재 상태와 위치를 이용한 공통 배출 시퀀스 및 개별 장비 제어 로직 구현')+
row('HMI 화면 구현','PLC 조작 명령과 상태 신호 매핑, 창고 선택·작업 수량·서보 상태 화면 개발')+
'<h2>AX MULTI-ROBOT LOGISTICS</h2><small>2026.09.04–11.09　/　'+ax+'</small>'+
row('관제 화면','React·WebSocket 기반 로봇별 위치와 활성 경로 표시, 갱신 시각에 따른 상태 동기화')+
row('Gateway 연동','기존 ROS 2 기반 Gateway 주행 요청 로직 수정 및 LLM 경로의 시뮬레이션·실제 주행 예약 연동')+
row('LLM 경로 평가','인접 지점 기반 경로 선택 로직 구현 및 A* 기준 모델별 도착률·경로 비용 비교')+
'<h2>개인 프로젝트와 장비 제어 실습</h2>'+
row('채용보드','공고 수집·지원 관리 서비스 기획 및 개발, LLM 기반 직무별 요건 추출|공고·기업 정보 공유 및 개인 프로필·지원 기록의 사용자별 접근 권한 관리|일괄 수정 시 충돌 검증 및 트랜잭션 처리','개인 개발 · 2026.11 시작')+row('STM32','CAN 수신 데이터 기반 계기판 표시 및 센서 측정·중단·재시도 상태 제어')+
'<h2>기술 및 교육</h2>'+tech()+row('학력 · 교육',school+'<br>'+edu+' · 950시간','2020.02–2025.02<br>2026.04–11 수료')]
];
(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true});
 try{
 for(const [key,doc] of Object.entries(process.argv.includes("--portfolio") ? {portfolio} : {portfolio,career})){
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

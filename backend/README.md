# 관리자 페이지

운영 서버: https://portfolio-community.cseeun98.workers.dev

GitHub Pages에서 화면을 제공하고 Cloudflare Worker + D1에서 방문을 집계합니다.
댓글 화면과 댓글 API는 제거했습니다. 기존 방문 기록은 유지합니다.

- 사이트 하단 관리자 버튼 → 비밀번호 입력 → 취업 준비 일정·방문 통계 탭.
- 로그인 후 `admin/` 상세 관리자 페이지로 이동할 수 있습니다. 페이지에는 FMS V0~V3 시험 지표와 기존 일정·방문 통계·증명서 링크를 모았습니다. 일정과 통계는 기존 Worker 인증 API로 불러오며, 시험 지표는 공개 발표자료에 기반한 정적 요약입니다.
- 학력 증명서 링크도 관리자 로그인 후 탭에 표시합니다. PDF 원본은 아직 GitHub Pages의 공개 `assets` 경로에 있으므로 링크 표시만 제한되며 파일 접근 자체는 제한되지 않습니다.
- ADMIN_PASSWORD와 IP_SALT는 서버 secret으로 저장합니다. ALLOWED_ORIGIN은 https://cseun.github.io 입니다.
- 세션 토큰은 브라우저 메모리에만 유지되고 서버 D1에서 30분 후 만료됩니다. 관리자 창을 닫으면 로그아웃합니다.
- 취업 준비 일정은 `PLAN_JSON` Worker secret에 저장합니다. 공개 GitHub Pages 파일에는 일정 본문을 넣지 않습니다. `/admin/plan`은 유효한 관리자 세션에서만 응답합니다.
- 조회 수는 페이지를 열 때 1회, 방문 수는 한국 시간 기준 같은 브라우저의 하루 중복을 제외한 추정치입니다.
- 누적 조회, 오늘 조회·방문, 최근 30일 일별 조회·방문을 확인합니다.
- 관리자 창 자체는 추가 집계하지 않습니다. 관리자가 포트폴리오를 열면 일반 조회에 포함됩니다.
- IP 원문 대신 salt를 사용한 해시로 요청을 제한합니다. 매일 만료 세션·제한 정보를 정리합니다.

서버 수정 배포: 이 폴더에서 `npx wrangler deploy`.
일정 갱신: 저장소 상위의 `output/취업준비_실행일정_20261102.md`를 수정한 뒤 `python build_plan_secret.py`를 실행하고, 생성된 `S:\Sangong\portfolio\tmp\admin_plan.json`을 `PLAN_JSON` Worker secret으로 등록한 뒤 Worker를 배포합니다. 생성 파일은 공개 저장소에 추가하지 않습니다.
신규 DB 초기화: `npx wrangler d1 execute portfolio-community --remote --file=schema.sql`.
검증: `node --test worker.test.mjs`.

로컬 관리자 화면 미리보기: `python dev_server.py` 실행 후 `http://127.0.0.1:8765/`를 엽니다. 로컬 전용 비밀번호는 `preview`이며 실제 관리자 비밀번호를 입력하지 않습니다. 로컬 서버는 저장소 상위의 일정 Markdown에서 임시 JSON을 생성해 보여줍니다. `file://`로 HTML을 직접 열면 운영 API가 다른 출처의 요청을 차단해 `Failed to fetch`가 발생할 수 있습니다.

(() => {
  const base = (window.PORTFOLIO_API_URL || '').replace(/\/$/, '');
  const $ = id => document.getElementById(id);
  if (['localhost', '127.0.0.1'].includes(location.hostname)) {
    $('admin-login').querySelector('label').textContent = '로컬 미리보기 비밀번호: preview';
  }
  let token = '';
  async function api(path, options = {}) {
    if (!base) throw new Error('통계 기능을 준비 중입니다. 잠시 후 다시 시도해주세요.');
    const response = await fetch(base + path, { ...options, headers: { 'Content-Type': 'application/json', ...options.headers }, signal: AbortSignal.timeout(12000) });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || '요청을 처리하지 못했습니다. 다시 시도해주세요.');
    return data;
  }
  let planLoaded = false, statsLoaded = false;
  function logout() {
    token = ''; planLoaded = false; statsLoaded = false;
    $('admin-password').value = '';
    $('admin-plan').replaceChildren(); $('admin-stats').replaceChildren();
    $('admin-plan').hidden = true; $('admin-stats').hidden = true; $('admin-documents').hidden = true;
    $('admin-tabs').hidden = true; $('admin-logout').hidden = true;
    $('admin-login').hidden = false; $('admin-status').textContent = '';
  }
  function inline(parent, value) {
    const pattern = /\[([^\]]+)\]\((https?:\/\/[^)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`/g;
    let start = 0, match;
    while ((match = pattern.exec(value))) {
      parent.append(document.createTextNode(value.slice(start, match.index)));
      if (match[1]) {
        const link = document.createElement('a');
        link.href = match[2]; link.target = '_blank'; link.rel = 'noopener noreferrer'; link.textContent = match[1];
        parent.append(link);
      } else {
        const element = document.createElement(match[3] ? 'strong' : 'code');
        element.textContent = match[3] || match[4]; parent.append(element);
      }
      start = pattern.lastIndex;
    }
    parent.append(document.createTextNode(value.slice(start)));
  }
  function renderPlan(data) {
    if (!data || !Array.isArray(data.blocks)) throw new Error('일정 형식을 읽을 수 없습니다.');
    const fragment = document.createDocumentFragment();
    const title = document.createElement('h3'); title.textContent = data.title || '취업 준비 일정'; fragment.append(title);
    for (const block of data.blocks) {
      if (block.type === 'heading') {
        const heading = document.createElement(block.level === 3 ? 'h5' : 'h4');
        inline(heading, block.text); fragment.append(heading);
      } else if (block.type === 'paragraph') {
        const paragraph = document.createElement('p'); inline(paragraph, block.text); fragment.append(paragraph);
      } else if (block.type === 'list' && Array.isArray(block.items)) {
        const list = document.createElement(block.ordered ? 'ol' : 'ul');
        for (const item of block.items) { const li = document.createElement('li'); inline(li, item); list.append(li); }
        fragment.append(list);
      } else if (block.type === 'table' && Array.isArray(block.headers) && Array.isArray(block.rows)) {
        const wrap = document.createElement('div'); wrap.className = 'admin-plan-table';
        const table = document.createElement('table'); const head = table.createTHead().insertRow();
        for (const label of block.headers) { const th = document.createElement('th'); th.scope = 'col'; inline(th, label); head.append(th); }
        const body = table.createTBody();
        for (const values of block.rows) { const row = body.insertRow(); for (const value of values) inline(row.insertCell(), value); }
        wrap.append(table); fragment.append(wrap);
      }
    }
    $('admin-plan').replaceChildren(fragment);
  }
  function renderStats(stats) {
    const description = document.createElement('p');
    description.textContent = `누적 조회 ${stats.total}회 · 오늘 조회 ${stats.today}회 · 오늘 방문 ${stats.visitors}회`;
    const note = document.createElement('p'); note.className = 'analytics-note';
    note.textContent = '한국 시간 기준 · 방문 수는 같은 브라우저의 하루 중복 방문을 제외한 추정치입니다. 브라우저 저장소 차단·기기 변경·봇 등에 따라 실제 인원과 다를 수 있습니다. 관리자 화면 조회는 집계하지 않습니다. 최근 30일을 표시합니다.';
    const table = document.createElement('table'); const head = table.createTHead().insertRow();
    ['날짜', '조회 수', '방문 수'].forEach(text => { const th = document.createElement('th'); th.scope = 'col'; th.textContent = text; head.append(th); });
    const body = table.createTBody();
    stats.days.forEach(day => { const row = body.insertRow(); [day.day, day.views, day.visitors].forEach(value => { row.insertCell().textContent = value; }); });
    $('admin-stats').replaceChildren(description, note, table);
  }
  async function activate(section) {
    const session = token;
    $('admin-plan').hidden = section !== 'plan'; $('admin-stats').hidden = section !== 'stats'; $('admin-documents').hidden = section !== 'documents';
    $('admin-tab-plan').setAttribute('aria-pressed', section === 'plan');
    $('admin-tab-stats').setAttribute('aria-pressed', section === 'stats');
    $('admin-tab-documents').setAttribute('aria-pressed', section === 'documents');
    const panel = $('admin-' + section);
    if (section === 'documents') return;
    if ((section === 'plan' && planLoaded) || (section === 'stats' && statsLoaded)) return;
    panel.textContent = '불러오는 중…';
    try {
      const data = await api('/admin/' + section, { headers: { Authorization: 'Bearer ' + session } });
      if (token !== session || !session) return;
      if (section === 'plan') { renderPlan(data); planLoaded = true; }
      else { renderStats(data); statsLoaded = true; }
    } catch (error) { if (token === session && session) panel.textContent = error.message; }
  }
  $('admin-open').onclick = () => { logout(); $('admin-dialog').showModal(); };
  $('admin-close').onclick = () => $('admin-dialog').close();
  $('admin-dialog').addEventListener('close', logout);
  $('admin-logout').onclick = logout;
  $('admin-tab-plan').onclick = () => activate('plan');
  $('admin-tab-stats').onclick = () => activate('stats');
  $('admin-tab-documents').onclick = () => activate('documents');
  $('admin-login').onsubmit = async event => {
    event.preventDefault(); const button = event.target.querySelector('button'); button.disabled = true;
    try {
      const login = await api('/admin/login', { method: 'POST', body: JSON.stringify({ password: $('admin-password').value }) });
      token = login.token; $('admin-password').value = '';
      $('admin-login').hidden = true; $('admin-tabs').hidden = false; $('admin-logout').hidden = false;
      $('admin-status').textContent = '';
      await activate('plan');
    } catch (e) { logout(); $('admin-status').textContent = e.message; }
    finally { button.disabled = false; }
  };
  if (!base) return;
  // A daily random browser identifier is used only to estimate same-day visits.
  const day = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  let visitor;
  try { const saved = JSON.parse(localStorage.getItem('portfolio-visitor') || 'null'); visitor = saved?.day === day ? saved.id : crypto.randomUUID(); localStorage.setItem('portfolio-visitor', JSON.stringify({ day, id: visitor })); } catch { visitor = crypto.randomUUID(); }
  api('/visit', { method: 'POST', body: JSON.stringify({ visitor }) }).catch(() => {});
})();

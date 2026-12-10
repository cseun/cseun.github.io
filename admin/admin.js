(() => {
  const base = (window.PORTFOLIO_API_URL || '').replace(/\/$/, '');
  const $ = id => document.getElementById(id);
  let token = '';
  let planLoaded = false;
  let statsLoaded = false;
  if (['localhost', '127.0.0.1'].includes(location.hostname)) $('admin-login').querySelector('label').textContent = '로컬 미리보기 비밀번호: preview';

  async function api(path, options = {}) {
    if (!base) throw new Error('관리자 API 주소를 확인할 수 없습니다.');
    const response = await fetch(base + path, {
      ...options,
      headers: { 'Content-Type': 'application/json', ...options.headers },
      signal: AbortSignal.timeout(12000)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || '요청을 처리하지 못했습니다.');
    return data;
  }

  function inline(parent, value) {
    const pattern = /\[([^\]]+)\]\((https?:\/\/[^)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`/g;
    let start = 0, match;
    while ((match = pattern.exec(value))) {
      parent.append(document.createTextNode(value.slice(start, match.index)));
      if (match[1]) {
        const link = document.createElement('a'); link.href = match[2]; link.target = '_blank'; link.rel = 'noopener noreferrer'; link.textContent = match[1]; parent.append(link);
      } else {
        const node = document.createElement(match[3] ? 'strong' : 'code'); node.textContent = match[3] || match[4]; parent.append(node);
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
        const heading = document.createElement(block.level === 3 ? 'h5' : 'h4'); inline(heading, block.text); fragment.append(heading);
      } else if (block.type === 'paragraph') {
        const paragraph = document.createElement('p'); inline(paragraph, block.text); fragment.append(paragraph);
      } else if (block.type === 'list' && Array.isArray(block.items)) {
        const list = document.createElement(block.ordered ? 'ol' : 'ul');
        for (const item of block.items) { const li = document.createElement('li'); inline(li, item); list.append(li); }
        fragment.append(list);
      } else if (block.type === 'table' && Array.isArray(block.headers) && Array.isArray(block.rows)) {
        const wrap = document.createElement('div'); wrap.className = 'table-scroll';
        const table = document.createElement('table'); const header = table.createTHead().insertRow();
        for (const label of block.headers) { const th = document.createElement('th'); th.scope = 'col'; inline(th, label); header.append(th); }
        const body = table.createTBody();
        for (const row of block.rows) { const tr = body.insertRow(); for (const value of row) inline(tr.insertCell(), value); }
        wrap.append(table); fragment.append(wrap);
      }
    }
    $('plan-content').classList.add('admin-plan'); $('plan-content').replaceChildren(fragment);
  }

  function renderStats(stats) {
    const fragment = document.createDocumentFragment();
    const summary = document.createElement('p'); summary.textContent = `누적 조회 ${stats.total}회 · 오늘 조회 ${stats.today}회 · 오늘 방문 ${stats.visitors}회`; fragment.append(summary);
    const table = document.createElement('table'); const header = table.createTHead().insertRow();
    for (const label of ['날짜', '조회 수', '방문 수']) { const th = document.createElement('th'); th.scope = 'col'; th.textContent = label; header.append(th); }
    const body = table.createTBody();
    for (const day of stats.days) { const row = body.insertRow(); for (const value of [day.day, day.views, day.visitors]) row.insertCell().textContent = value; }
    fragment.append(table); $('stats-content').classList.add('admin-stats'); $('stats-content').replaceChildren(fragment);
  }

  async function showPanel(name) {
    for (const panel of ['benchmarks', 'plan', 'stats', 'documents']) $(panel).hidden = panel !== name;
    document.querySelectorAll('[data-panel]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.panel === name)));
    if ((name !== 'plan' || planLoaded) && (name !== 'stats' || statsLoaded)) return;
    const session = token;
    const target = $(name + '-content'); target.textContent = '불러오는 중…';
    try {
      const data = await api('/admin/' + name, { headers: { Authorization: 'Bearer ' + session } });
      if (session !== token || !session) return;
      if (name === 'plan') { renderPlan(data); planLoaded = true; }
      else { renderStats(data); statsLoaded = true; }
    } catch (error) { if (session === token) target.textContent = error.message; }
  }

  function logout() {
    token = ''; planLoaded = false; statsLoaded = false;
    $('workspace').hidden = true; $('login-section').hidden = false;
    $('admin-password').value = ''; $('plan-content').textContent = '탭을 열면 불러옵니다.'; $('stats-content').textContent = '탭을 열면 불러옵니다.';
    $('login-status').textContent = '';
  }

  $('admin-login').addEventListener('submit', async event => {
    event.preventDefault();
    const button = event.currentTarget.querySelector('button'); button.disabled = true;
    try {
      const data = await api('/admin/login', { method: 'POST', body: JSON.stringify({ password: $('admin-password').value }) });
      token = data.token; $('admin-password').value = ''; $('login-section').hidden = true; $('workspace').hidden = false;
      await showPanel('benchmarks');
    } catch (error) { $('login-status').textContent = error.message; }
    finally { button.disabled = false; }
  });
  document.querySelectorAll('[data-panel]').forEach(button => button.addEventListener('click', () => showPanel(button.dataset.panel)));
  $('logout').addEventListener('click', logout);
})();

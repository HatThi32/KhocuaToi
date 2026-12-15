/* ====== Công cụ lớp học: đồng hồ đếm ngược, chia nhóm, bảng thi đua ====== */

const jget = k => { try { return JSON.parse(store.get(k)); } catch { return null; } };
const jset = (k, v) => store.set(k, JSON.stringify(v));

/* Mở một sân khấu toàn màn hình (cùng phong cách với vòng quay gọi tên) */
function stageOpen(kicker, title, body) {
  closeModal();
  const bg = document.createElement('div');
  bg.id = 'modal'; bg.className = 'wstage';
  bg.innerHTML = `<canvas class="wconfetti"></canvas><button class="wclose" title="Đóng (Esc)" aria-label="Đóng">×</button>
    <div class="tbody"><div class="thead"><div class="wkicker">${kicker}</div><h2 class="wtitle">${title}</h2></div>${body}</div>`;
  document.body.appendChild(bg);
  const cleanups = [];
  const keyFns = [];
  const keys = e => {
    if (e.key === 'Escape') return close();
    if (/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    keyFns.forEach(f => f(e));
  };
  function close() { cleanups.forEach(f => { try { f(); } catch { } }); document.removeEventListener('keydown', keys); closeModal(); }
  document.addEventListener('keydown', keys);
  bg.querySelector('.wclose').onclick = close;
  return { bg, close, onClose: f => cleanups.push(f), onKey: f => keyFns.push(f), q: s => bg.querySelector(s) };
}

/* Pháo giấy dùng chung */
function stageConfetti(conf, count = 160) {
  const x = conf.getContext('2d'), d = window.devicePixelRatio || 1, cols = ['#f7d774', '#ffffff', '#e63946', '#2a9df4', '#2ec4b6', '#ff9f1c'];
  conf.width = innerWidth * d; conf.height = innerHeight * d;
  const ps = Array.from({ length: count }, () => ({
    x: conf.width * (0.2 + Math.random() * 0.6), y: conf.height * 0.4, vx: (Math.random() - 0.5) * 24 * d, vy: (-Math.random() * 20 - 8) * d,
    s: (6 + Math.random() * 8) * d, r: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4, c: cols[Math.floor(Math.random() * cols.length)], round: Math.random() < 0.3,
  }));
  const t0 = performance.now();
  const step = ts => {
    x.clearRect(0, 0, conf.width, conf.height);
    const k = (ts - t0) / 2600;
    if (k > 1 || !conf.isConnected) return;
    for (const p of ps) {
      p.vy += 0.55 * d; p.vx *= 0.99; p.x += p.vx; p.y += p.vy; p.r += p.vr;
      x.save(); x.globalAlpha = 1 - k * k; x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c;
      if (p.round) { x.beginPath(); x.arc(0, 0, p.s / 2, 0, Math.PI * 2); x.fill(); } else x.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2);
      x.restore();
    }
    requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

/* Danh sách lớp: từ máy chủ (danh sách đã tải lên) hoặc tự nhập */
async function loadClassLists() { try { return await T('/api/classes'); } catch { return {}; } }
function classSelectHTML(classes, id = 'tC') {
  const cls = Object.keys(classes);
  return `<select id="${id}">${cls.map(c => `<option value="${esc(c)}" ${store.get('pickClass') === c ? 'selected' : ''}>${esc(c)} · ${classes[c].length} học sinh</option>`).join('')}<option value="__" ${cls.length ? '' : 'selected'}>Tự nhập danh sách…</option></select>`;
}

/* ---------- 1. Đồng hồ đếm ngược ---------- */
function timerTool(defaultSec) {
  const S = stageOpen('Công cụ lớp học', 'Đồng hồ đếm ngược', `
    <div class="tbar" id="tPre">${[30, 60, 120, 180, 300, 600].map(s => `<button class="wghost" data-s="${s}">${s < 60 ? s + ' giây' : s / 60 + ' phút'}</button>`).join('')}
      <span class="row" style="gap:6px"><input type="number" id="tMin" min="0" max="99" value="1" title="Phút"><label>phút</label><input type="number" id="tSec" min="0" max="59" value="0" title="Giây"><label>giây</label><button class="wghost" id="tSet">Đặt</button></span></div>
    <div class="tclock" id="tClock"><svg viewBox="0 0 100 100"><circle class="trk" cx="50" cy="50" r="45"/><circle class="arc" id="tArc" cx="50" cy="50" r="45" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="0"/></svg>
      <div class="tnum"><span id="tNum">1:00</span><div class="tsub" id="tSub">Sẵn sàng</div></div></div>
    <div class="tbar"><button class="wgo" id="tGo">Bắt đầu</button><button class="wghost" id="tReset">Đặt lại</button><button class="wghost" id="tAdd">+30 giây</button></div>
    <div class="thint">Phím Cách: bắt đầu / tạm dừng · R: đặt lại · Esc: đóng</div>`);
  let total = (defaultSec || +store.get('timerSec') || 60) * 1000, left = total, running = false, last = 0, lastSec = -1, done = false, iv = 0;
  const fmtT = ms => { const s = Math.ceil(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const paint = () => {
    S.q('#tNum').textContent = fmtT(left);
    S.q('#tArc').setAttribute('stroke-dashoffset', String(1000 * (1 - left / total)));
    S.q('#tClock').classList.toggle('warn', left <= 10000 && left > 0);
    S.q('#tClock').classList.toggle('done', done);
    S.q('#tGo').textContent = running ? 'Tạm dừng' : (left < total && left > 0 ? 'Tiếp tục' : 'Bắt đầu');
    S.q('#tSub').textContent = done ? 'Hết giờ' : running ? 'Đang đếm' : left < total ? 'Tạm dừng' : 'Sẵn sàng';
  };
  const ring = () => { [0, 0.5, 1].forEach(t => { SFX.tone(880, t, 0.35, 'square', 0.18); SFX.tone(1320, t + 0.18, 0.3, 'square', 0.14); }); };
  const tick = () => {
    if (!running) return;
    const now = performance.now(); left = Math.max(0, left - (now - last)); last = now;
    const sec = Math.ceil(left / 1000);
    if (sec !== lastSec) { lastSec = sec; if (sec <= 5 && sec > 0) SFX.tone(1000, 0, 0.08, 'sine', 0.25); }
    if (left <= 0) { running = false; done = true; ring(); }
    paint();
  };
  const set = sec => { running = false; done = false; total = left = Math.max(1, sec) * 1000; store.set('timerSec', sec); S.q('#tMin').value = Math.floor(sec / 60); S.q('#tSec').value = sec % 60; paint(); };
  const toggle = () => {
    if (done || left <= 0) { left = total; done = false; }
    running = !running; last = performance.now(); SFX.click(); paint();
  };
  iv = setInterval(tick, 100);
  S.onClose(() => clearInterval(iv));
  S.q('#tPre').querySelectorAll('[data-s]').forEach(b => b.onclick = () => set(+b.dataset.s));
  S.q('#tSet').onclick = () => set((+S.q('#tMin').value || 0) * 60 + (+S.q('#tSec').value || 0));
  S.q('#tGo').onclick = toggle;
  S.q('#tReset').onclick = () => { running = false; done = false; left = total; paint(); };
  S.q('#tAdd').onclick = () => { left += 30000; total = Math.max(total, left); done = false; paint(); };
  S.onKey(e => {
    if (e.key === ' ') { e.preventDefault(); toggle(); }
    else if (e.key === 'r' || e.key === 'R') S.q('#tReset').click();
  });
  set(total / 1000);
}

/* ---------- 2. Chia nhóm ngẫu nhiên ---------- */
async function groupTool() {
  const classes = await loadClassLists();
  const S = stageOpen('Công cụ lớp học', 'Chia nhóm ngẫu nhiên', `
    <div class="tbar">${classSelectHTML(classes)}
      <select id="tMode"><option value="g">Chia thành</option><option value="s">Mỗi nhóm có</option></select>
      <input type="number" id="tN" min="1" max="40" value="${store.get('groupN') || 4}"><label id="tUnit">nhóm</label>
      <label class="wcheck"><input type="checkbox" id="tLead" ${store.get('groupLead') === 'false' ? '' : 'checked'}><span>Chọn nhóm trưởng</span></label>
      <button class="wgo" id="tGo">Chia nhóm</button></div>
    <div id="tBox" style="display:none;width:min(640px,100%)"><textarea id="tList" rows="6" placeholder="Mỗi dòng một tên">${esc(store.get('pickList') || '')}</textarea></div>
    <div class="tgroups" id="tOut"></div>
    <div class="tbar" id="tAfter" style="display:none"><button class="wghost" id="tToScore">Đưa các nhóm sang Bảng thi đua</button></div>`);
  const showBox = () => { S.q('#tBox').style.display = S.q('#tC').value === '__' ? 'block' : 'none'; };
  S.q('#tC').onchange = showBox; showBox();
  S.q('#tMode').onchange = () => S.q('#tUnit').textContent = S.q('#tMode').value === 'g' ? 'nhóm' : 'bạn';
  const shuffle = a => { const r = new Uint32Array(a.length); crypto.getRandomValues(r); for (let i = a.length - 1; i > 0; i--) { const j = r[i] % (i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let groups = [];
  S.q('#tGo').onclick = async () => {
    const custom = S.q('#tC').value === '__';
    const list = [...new Set((custom ? S.q('#tList').value.split('\n') : classes[S.q('#tC').value] || []).map(s => s.trim()).filter(Boolean))];
    if (custom) store.set('pickList', S.q('#tList').value); else store.set('pickClass', S.q('#tC').value);
    if (list.length < 2) return toast('Cần ít nhất 2 học sinh', true);
    const n = Math.max(1, +S.q('#tN').value || 1); store.set('groupN', n); store.set('groupLead', S.q('#tLead').checked);
    const k = Math.min(list.length, S.q('#tMode').value === 'g' ? n : Math.ceil(list.length / n));
    const sh = shuffle(list.slice());
    groups = Array.from({ length: k }, () => []);
    sh.forEach((name, i) => groups[i % k].push(name));
    const out = S.q('#tOut'); out.innerHTML = '';
    S.q('#tGo').disabled = true;
    for (let i = 0; i < 10; i++) { SFX.peg(0.4); await sleep(45 + i * 10); }
    out.innerHTML = groups.map((g, i) => `<div class="tgroup" style="--gc:${WHEEL_COLORS[i % WHEEL_COLORS.length]};animation-delay:${i * 0.08}s"><h3>Nhóm ${i + 1} <small style="font-size:14px;opacity:.6">· ${g.length} bạn</small></h3>
      <ol>${g.map((m, j) => `<li class="${j === 0 && S.q('#tLead').checked ? 'tlead' : ''}">${esc(m)}</li>`).join('')}</ol></div>`).join('');
    SFX.win(); stageConfetti(S.q('.wconfetti'), 120);
    S.q('#tGo').disabled = false; S.q('#tGo').textContent = 'Chia lại';
    S.q('#tAfter').style.display = 'flex';
  };
  S.q('#tToScore').onclick = () => {
    jset('scoreboard', { teams: groups.map((g, i) => ({ name: 'Nhóm ' + (i + 1), score: 0 })) });
    scoreTool();
  };
}

/* ---------- 3. Bảng thi đua giữa các nhóm ---------- */
function scoreTool() {
  let data = jget('scoreboard');
  if (!data || !Array.isArray(data.teams) || !data.teams.length) data = { teams: [1, 2, 3, 4].map(i => ({ name: 'Nhóm ' + i, score: 0 })) };
  const S = stageOpen('Công cụ lớp học', 'Bảng thi đua', `
    <div class="tbar"><label>Số đội</label><input type="number" id="tN" min="2" max="8" value="${data.teams.length}"><button class="wghost" id="tSetN">Đổi</button>
      <button class="wghost" id="tZero">Về 0 điểm</button></div>
    <div class="tteams" id="tTeams"></div>
    <div class="thint">Bấm vào tên đội để đổi tên · Phím 1–8: cộng 1 điểm cho đội tương ứng · Shift + phím số: trừ 1 điểm</div>`);
  const save = () => jset('scoreboard', data);
  const render = () => {
    const max = Math.max(...data.teams.map(t => t.score));
    S.q('#tTeams').innerHTML = data.teams.map((t, i) => `<div class="tteam ${max > 0 && t.score === max ? 'lead' : ''}" style="--gc:${WHEEL_COLORS[i % WHEEL_COLORS.length]}">
      <input class="tname" data-i="${i}" value="${esc(t.name)}" maxlength="24">
      <div class="tscore" id="tS${i}">${t.score}</div>
      <div class="tbtns"><button data-i="${i}" data-d="-1">−1</button><button class="plus" data-i="${i}" data-d="1">+1</button><button class="plus" data-i="${i}" data-d="2">+2</button><button class="plus" data-i="${i}" data-d="5">+5</button></div></div>`).join('');
    S.q('#tTeams').querySelectorAll('[data-d]').forEach(b => b.onclick = () => add(+b.dataset.i, +b.dataset.d));
    S.q('#tTeams').querySelectorAll('.tname').forEach(inp => inp.onchange = () => { data.teams[+inp.dataset.i].name = inp.value.trim() || 'Đội ' + (+inp.dataset.i + 1); save(); });
  };
  const add = (i, d) => {
    const t = data.teams[i]; if (!t) return;
    const before = Math.max(...data.teams.map(x => x.score)), wasLead = t.score === before && before > 0;
    t.score = Math.max(0, t.score + d); save(); render();
    const el = S.q('#tS' + i); el.classList.add('bump');
    if (d < 0) SFX.tone(300, 0, 0.18, 'triangle', 0.2, 200);
    else if (d >= 5) { SFX.ok(); SFX.applause(1.6, 0.35); }
    else SFX.ok();
    const now = Math.max(...data.teams.map(x => x.score));
    if (d > 0 && t.score === now && !wasLead && data.teams.filter(x => x.score === now).length === 1) { SFX.yeah(0.45); stageConfetti(S.q('.wconfetti'), 90); }
  };
  S.q('#tSetN').onclick = () => {
    const n = Math.min(8, Math.max(2, +S.q('#tN').value || 2));
    while (data.teams.length < n) data.teams.push({ name: 'Nhóm ' + (data.teams.length + 1), score: 0 });
    data.teams.length = n; save(); render();
  };
  S.q('#tZero').onclick = async () => {
    data.teams.forEach(t => t.score = 0); save(); render();
  };
  S.onKey(e => {
    const n = parseInt(e.code?.replace(/^(Digit|Numpad)/, ''), 10);
    if (n >= 1 && n <= data.teams.length) { e.preventDefault(); add(n - 1, e.shiftKey ? -1 : 1); }
  });
  render();
}

/* Menu “Công cụ” trên thanh trình chiếu */
function toolsMenu(btn) {
  const old = document.querySelector('.toolmenu'); if (old) { old.remove(); return; }
  const m = document.createElement('div'); m.className = 'toolmenu';
  m.innerHTML = `<button data-t="pick">Gọi tên ngẫu nhiên</button><button data-t="timer">Đồng hồ đếm ngược</button><button data-t="group">Chia nhóm ngẫu nhiên</button><button data-t="score">Bảng thi đua</button>`;
  const r = btn.getBoundingClientRect();
  m.style.top = (r.bottom + 6) + 'px'; m.style.right = Math.max(8, innerWidth - r.right) + 'px';
  document.body.appendChild(m);
  const off = e => { if (!m.contains(e.target) && e.target !== btn) { m.remove(); document.removeEventListener('mousedown', off); } };
  setTimeout(() => document.addEventListener('mousedown', off));
  m.querySelectorAll('[data-t]').forEach(b => b.onclick = () => { m.remove(); document.removeEventListener('mousedown', off); openTool(b.dataset.t); });
}
function openTool(t) { ({ pick: randomPicker, timer: () => timerTool(), group: groupTool, score: scoreTool, live: liveRoomDialog })[t]?.(); }

/* Trang “Công cụ lớp học” của giáo viên */
addRoute(/^\/teacher\/tools$/, async () => {
  if (!needTeacher()) return;
  app().innerHTML = teacherShell('tools', `<h1>Công cụ lớp học</h1>
    <p class="muted">Các công cụ mở toàn màn hình, dùng được cả khi đang trình chiếu (nút <b>Công cụ</b> trên thanh điều khiển). Không cần Internet.</p>
    <div class="toolcards">
      <button class="toolcard" data-t="live"><b>Phòng học trực tiếp</b><span>Học sinh nhập mã 6 số, trả lời câu hỏi trên điện thoại; có thống kê và bảng xếp hạng.</span></button>
      <button class="toolcard" data-t="pick"><b>Gọi tên</b><span>Bánh xe quay may mắn, reo hò và vỗ tay khi có người được gọi.</span></button>
      <button class="toolcard" data-t="timer"><b>Đồng hồ</b><span>Đếm ngược cho hoạt động nhóm, làm bài nhanh; báo chuông khi hết giờ.</span></button>
      <button class="toolcard" data-t="group"><b>Chia nhóm</b><span>Chia lớp thành nhóm ngẫu nhiên theo số nhóm hoặc số bạn mỗi nhóm.</span></button>
      <button class="toolcard" data-t="score"><b>Bảng thi đua</b><span>Cộng điểm cho các đội trong giờ học, tự đánh dấu đội dẫn đầu.</span></button>
    </div>`);
  $$('.toolcard').forEach(b => b.onclick = () => openTool(b.dataset.t));
});

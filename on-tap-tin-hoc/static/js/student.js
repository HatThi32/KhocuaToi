/* ====== Học sinh: đăng nhập, luyện tập ở nhà, làm bài kiểm tra ====== */
function studentShell(inner, me) {
  return `<div class="topbar"><div class="in"><a class="brand" href="#/student/home"><img src="/img/logo.svg" alt="">Ôn tập Tin học</a><span class="grow"></span>
    ${me ? `<span class="small">👤 <b>${esc(me.name)}</b> · ${esc(me.class_name)}</span><button class="sm" onclick="studentLogout()">Đăng xuất</button>` : ''}</div></div>
    <div class="wrap narrow">${inner}</div>`;
}

/* Máy dùng chung: đăng xuất thì xoá cả lựa chọn luyện tập của em trước */
function studentLogout() {
  ['sToken', 'pGrade', 'pTopic', 'pOpts'].forEach(k => store.set(k, null));
  try { sessionStorage.removeItem('practice'); } catch { }
  PRACTICE = null;
  go('#/');
}

/* ---------- Đăng nhập / đăng kí ---------- */
addRoute(/^\/student\/?$/, async () => {
  if (store.get('sToken')) return go('#/student/home');
  let mode = 'login';
  const draw = () => {
    app().innerHTML = studentShell(`<div class="card" style="max-width:440px;margin:30px auto">
      <div class="row" style="margin-bottom:14px"><button class="${mode === 'login' ? 'pri' : ''}" data-m="login">Đăng nhập</button><button class="${mode === 'reg' ? 'pri' : ''}" data-m="reg">Tạo tài khoản mới</button></div>
      <form id="sf">
        <div class="field"><label class="f">Họ và tên</label><input name="name" autocomplete="name" placeholder="Nguyễn Văn An"></div>
        <div class="field"><label class="f">Lớp</label><input name="cls" placeholder="VD: 10A1, 11B2, 12C3" style="text-transform:uppercase"></div>
        <div class="field"><label class="f">Mã PIN (4-6 chữ số)</label><input name="pin" type="password" inputmode="numeric" maxlength="6" autocomplete="${mode === 'reg' ? 'new-password' : 'current-password'}"></div>
        ${mode === 'reg' ? '<p class="small muted">Hãy nhớ mã PIN. Nếu quên, nhờ thầy cô đặt lại.</p>' : ''}
        <button class="pri" style="width:100%;justify-content:center">${mode === 'login' ? 'Đăng nhập' : 'Tạo tài khoản'}</button></form>
      <p class="center small"><a href="#/">← Trang chủ</a></p></div>`);
    $$('[data-m]').forEach(b => b.onclick = () => { mode = b.dataset.m; draw(); });
    $('#sf').onsubmit = async e => {
      e.preventDefault();
      const f = e.target;
      try {
        const r = await api(mode === 'login' ? '/api/student/login' : '/api/student/register', { method: 'POST', body: { name: f.name.value, class_name: f.cls.value, pin: f.pin.value } });
        ['pGrade', 'pTopic', 'pOpts'].forEach(k => store.set(k, null));
        store.set('sToken', r.token);
        store.set('sName', r.student.name);
        const back = sessionStorage.getItem('afterLogin');
        sessionStorage.removeItem('afterLogin');
        go(back || '#/student/home');
      } catch (err) { fail(err); }
    };
  };
  draw();
});

/* ---------- Trang chủ học sinh ---------- */
/* Học sinh chọn: Khối lớp → Chủ đề → Bài (hoặc ôn cả chủ đề / ôn thi theo kì) */
const pctTxt = x => x == null ? '' : Math.round(x * 100) + '%';
const scoreColor = a => a >= .8 ? 'var(--ok)' : a >= .5 ? 'var(--warn)' : 'var(--bad)';
function progressBar(avg, done) {
  return done ? `<div class="bar"><i style="width:${(avg || 0) * 100}%;background:${scoreColor(avg)}"></i></div>` : '<div class="bar"></div>';
}
addRoute(/^\/student\/home$/, async () => {
  if (!store.get('sToken')) return go('#/student');
  let grade = +store.get('pGrade') || null;
  let openTopic = +store.get('pTopic') || null;
  let h;
  try { h = await S('/api/practice/home' + (grade ? '?grade=' + grade : '')); }
  catch (e) { if (e.status === 401) { store.set('sToken', null); return go('#/student'); } throw e; }
  const me = h.student;
  grade = h.grade;
  const exams = await S('/api/student/exams').catch(() => []);
  const when = v => new Date(v * 1000).toLocaleString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit' });
  const examRow = x => {
    const now = Date.now() / 1000;
    const notYet = x.status === 'new' && x.open_at && now < x.open_at;
    const info = [`${x.count} câu · ${x.duration} phút`, x.open_at && x.status === 'new' ? 'mở ' + when(x.open_at) : '', x.close_at && x.status === 'new' ? 'hạn ' + when(x.close_at) : '',
      x.submitted ? 'đã nộp ' + when(x.submitted) : ''].filter(Boolean).join(' · ');
    const badge = { new: notYet ? '<span class="badge">Chưa đến giờ</span>' : '<span class="badge b">Chưa làm</span>', doing: '<span class="badge y">Đang làm dở</span>',
      grading: '<span class="badge y">Đang chấm</span>', pending: '<span class="badge y">Chờ chấm tự luận</span>', graded: '<span class="badge g">Đã nộp</span>' }[x.status] || '';
    const score = x.max_score ? ` <b style="color:${scoreColor(x.score / x.max_score)}">${fmtNum(Math.round(x.score / x.max_score * 100) / 10)}/10</b>` : '';
    const btn = x.status === 'new' ? `<button class="sm pri" data-exam="${esc(x.code)}" ${notYet || !x.open ? 'disabled' : ''}>Làm bài</button>`
      : x.status === 'doing' ? `<button class="sm ok" data-exam="${esc(x.code)}">Làm tiếp</button>` : `<button class="sm" data-exam="${esc(x.code)}">Xem kết quả</button>`;
    return `<div class="lesson-row"><div class="grow"><b>${esc(x.title)}</b> ${badge}${score}<div class="small muted">${info}</div></div>${btn}</div>`;
  };
  if (!h.topics.some(t => t.id === openTopic)) openTopic = null;

  const lessonRow = l => `<div class="pl-row">
      <div class="grow"><div class="pl-name">${esc(l.name)}</div>
        <div class="small muted">${l.qcount} câu${l.done ? ` · đã làm ${l.done} lượt · đúng ${pctTxt(l.avg)}` : ' · chưa luyện'}${l.wrong ? ` · <span style="color:var(--bad)">${l.wrong} câu sai</span>` : ''}</div>
        ${l.done ? progressBar(l.avg, l.done) : ''}</div>
      <button class="sm pri" data-scope='${JSON.stringify({ type: 'lesson', id: l.id })}' data-title="${esc(l.name)}" ${l.qcount || h.ai_enabled ? '' : 'disabled title="Bài này chưa có câu hỏi"'}>Luyện tập</button></div>`;

  const topicCard = t => `<button class="pt-card ${t.id === openTopic ? 'on' : ''}" data-topic="${t.id}" ${t.qcount || h.ai_enabled ? '' : 'disabled'}>
      <span class="pt-code">${esc(t.code)}</span>
      <span class="pt-name">${esc(t.name)}</span>
      <span class="small muted">${t.lessons.length} bài · ${t.qcount} câu${t.done ? ` · đúng ${pctTxt(t.avg)}` : ''}</span>
      ${progressBar(t.avg, t.done)}</button>`;

  const topicPanel = t => !t ? '' : `<div class="pt-panel" id="ptPanel">
      <div class="row between" style="flex-wrap:wrap;gap:8px"><h3 style="margin:0">${esc(t.code)}: ${esc(t.name)}</h3>
        <div class="row"><button class="pri" data-scope='${JSON.stringify({ type: 'topic', id: t.id })}' data-title="Ôn tập ${esc(t.code)}: ${esc(t.name)}" ${t.qcount || h.ai_enabled ? '' : 'disabled'}>📖 Ôn cả chủ đề</button>
        ${t.wrong ? `<button data-wrongscope='${JSON.stringify({ type: 'topic', id: t.id })}'>🔁 Làm lại ${t.wrong} câu sai</button>` : ''}</div></div>
      <p class="small muted" style="margin:6px 0 4px">Bước 3: chọn bài muốn luyện</p>
      ${t.lessons.map(lessonRow).join('')}</div>`;

  const draw = () => {
    const t = h.topics.find(x => x.id === openTopic);
    app().innerHTML = studentShell(`
    <h1>Chào ${esc(me.name.split(' ').pop())}! 👋</h1>
    <p class="muted">Lớp ${esc(me.class_name)} · đã luyện ${h.total_attempts} câu${h.avg != null ? ` · đúng ${pctTxt(h.avg)}` : ''}</p>
    <div class="card"><h3>📝 Bài kiểm tra</h3>
      ${exams.length ? exams.map(examRow).join('') : '<p class="small muted" style="margin:0 0 8px">Chưa có bài kiểm tra nào giao cho lớp em.</p>'}
      <form class="row" id="ex" style="margin-top:8px"><input name="c" placeholder="Hoặc nhập mã bài kiểm tra thầy cô cho" style="flex:1;text-transform:uppercase"><button class="pri">Làm bài</button></form></div>
    ${h.sets.length ? `<div class="card"><h3>📌 Thầy cô giao</h3>${h.sets.map(s => `<div class="lesson-row"><div class="grow"><b>${esc(s.title)}</b><div class="small muted">${KIND_NAMES[s.kind] || ''} · ${s.count} câu</div></div>
      <button class="sm pri" data-set="${s.id}">Làm</button></div>`).join('')}</div>` : ''}
    <div class="card">
      <h3>📚 Luyện tập</h3>
      <p class="small muted" style="margin:0 0 6px">Bước 1: chọn khối lớp</p>
      <div class="pg-tabs">${[10, 11, 12].map(g => `<button class="pg-tab ${g === grade ? 'on' : ''}" data-grade="${g}">Tin học ${g}${g === me.grade ? '<small>lớp em</small>' : ''}</button>`).join('')}</div>
      <div class="pe-row">
        ${Object.entries(SCOPE_PERIODS).map(([k, n]) => `<button data-scope='${JSON.stringify({ type: 'period', grade, period: k })}' data-title="${n} – Tin học ${grade}">🎯 ${n}</button>`).join('')}
        <button data-scope='${JSON.stringify({ type: 'grade', grade })}' data-title="Tổng hợp cả năm – Tin học ${grade}">🎲 Trộn câu cả năm</button>
        <button data-wrongscope='${JSON.stringify({ type: 'grade', grade })}' ${h.wrong_count ? '' : 'disabled'}>🔁 Câu làm sai (${h.wrong_count})</button>
      </div>
      <p class="small muted" style="margin:14px 0 6px">Bước 2: chọn chủ đề cần luyện</p>
      <div class="pt-grid">${h.topics.map(topicCard).join('') || '<div class="muted">Khối này chưa có chủ đề.</div>'}</div>
      ${topicPanel(t)}
    </div>`, me);
    $('#ex').onsubmit = e => { e.preventDefault(); const c = e.target.c.value.trim().toUpperCase(); if (c) go('#/exam/' + c); };
    $$('[data-exam]').forEach(b => b.onclick = () => go('#/exam/' + b.dataset.exam));
    $$('[data-scope]').forEach(b => b.onclick = () => practiceOptions(JSON.parse(b.dataset.scope), b.dataset.title, h.ai_enabled));
    $$('[data-wrongscope]').forEach(b => b.onclick = e => busy(e.currentTarget, () => startPractice({ mode: 'wrong', scope: JSON.parse(b.dataset.wrongscope), count: 20 }), 'Đang chuẩn bị…'));
    $$('[data-set]').forEach(b => b.onclick = e => busy(e.currentTarget, () => startPractice({ mode: 'set', set_id: +b.dataset.set }), 'Đang mở…'));
    $$('[data-grade]').forEach(b => b.onclick = () => { store.set('pGrade', +b.dataset.grade); store.set('pTopic', null); render(); });
    $$('[data-topic]').forEach(b => b.onclick = () => {
      openTopic = openTopic === +b.dataset.topic ? null : +b.dataset.topic;
      store.set('pTopic', openTopic);
      draw();
      const p = $('#ptPanel'); if (p) p.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  };
  draw();
});

/* Hộp chọn trước khi luyện: số câu, dạng câu, mức độ, nguồn câu hỏi – có đếm số câu phù hợp */
async function practiceOptions(scope, title, aiEnabled) {
  let prefs = {};
  try { prefs = JSON.parse(store.get('pOpts') || '{}') || {}; } catch { }
  const m = modal(esc(title), `<div id="poBody" class="muted">Đang đếm câu hỏi…</div>`,
    { buttons: `<button data-c>Huỷ</button><button class="pri" id="poGo" disabled>▶ Bắt đầu</button>` });
  m.querySelector('[data-c]').onclick = closeModal;
  let av;
  try { av = await S('/api/practice/available', { method: 'POST', body: { scope } }); }
  catch (e) { closeModal(); return fail(e); }
  if (!$('#poBody')) return;   // đã đóng hộp
  const sum = (rows, f) => rows.filter(f).reduce((a, r) => a + r[2], 0);
  const tCount = t => sum(av.combos, r => r[0] === t), vCount = v => sum(av.combos, r => r[1] === v);
  const wrongTotal = sum(av.wrong, () => true);
  const types = TYPES.filter(t => tCount(t));
  const levels = Object.keys(LEVEL_NAMES).filter(v => vCount(v));
  const chk = (arr, x) => !arr || arr.includes(x);
  $('#poBody').outerHTML = `<div>
    ${av.total ? '' : `<p class="muted">Phần này chưa có câu hỏi trong ngân hàng.${aiEnabled ? ' Em có thể luyện với câu hỏi AI tạo.' : ''}</p>`}
    <label class="f">Số câu</label>
    <div class="po-seg" id="poN">${[5, 10, 15, 20, 30].map(n => `<button type="button" data-n="${n}" class="${n === (prefs.count || 10) ? 'on' : ''}">${n}</button>`).join('')}</div>
    ${types.length ? `<label class="f">Dạng câu hỏi</label>
    <div class="po-chips">${types.map(t => `<label><input type="checkbox" class="poT" value="${t}" ${chk(prefs.types, t) ? 'checked' : ''}> ${TYPE_NAMES[t]} <small>${tCount(t)}</small></label>`).join('')}</div>` : ''}
    ${levels.length ? `<label class="f">Mức độ</label>
    <div class="po-chips">${levels.map(v => `<label><input type="checkbox" class="poV" value="${v}" ${chk(prefs.levels, v) ? 'checked' : ''}> ${LEVEL_NAMES[v]} <small>${vCount(v)}</small></label>`).join('')}</div>` : ''}
    <label class="f">Nguồn câu hỏi</label>
    <div class="po-src">
      <label><input type="radio" name="poM" value="bank" ${av.total ? 'checked' : 'disabled'}> 📚 Ngân hàng câu hỏi của thầy cô <small>ưu tiên câu em chưa làm và làm sai</small></label>
      <label><input type="radio" name="poM" value="wrong" ${wrongTotal ? '' : 'disabled'}> 🔁 Chỉ những câu em đã làm sai <small>${wrongTotal ? wrongTotal + ' câu' : 'chưa có câu sai'}</small></label>
      ${aiEnabled ? `<label><input type="radio" name="poM" value="ai" ${av.total ? '' : 'checked'}> ✨ Câu hỏi mới do AI tạo <small>tối đa 10 câu, chờ khoảng 30 giây</small></label>` : ''}
    </div>
    <div class="po-info" id="poInfo"></div></div>`;
  const sel = cls => $$(cls).filter(c => c.checked).map(c => c.value);
  const mode = () => $('input[name=poM]:checked')?.value;
  const count = () => +($('#poN .on')?.dataset.n || 10);
  const update = () => {
    const ts = sel('.poT'), vs = sel('.poV'), md = mode();
    const pool = md === 'wrong' ? av.wrong : av.combos;
    const n = sum(pool, r => ts.includes(r[0]) && vs.includes(r[1]));
    let msg, ok = true;
    if (!md) { msg = 'Phần này chưa có câu hỏi để luyện.'; ok = false; }
    else if (md === 'ai') msg = `✨ AI sẽ soạn ${Math.min(count(), 10)} câu mới cho em.`;
    else if (!ts.length || !vs.length) { msg = 'Hãy chọn ít nhất một dạng câu và một mức độ.'; ok = false; }
    else if (!n) { msg = 'Không có câu nào khớp lựa chọn – hãy chọn thêm dạng câu hoặc mức độ.'; ok = false; }
    else msg = `Có <b>${n}</b> câu phù hợp → em sẽ làm <b>${Math.min(n, count())}</b> câu${n < count() ? ' (ít hơn số câu em chọn)' : ''}.`;
    $('#poInfo').innerHTML = msg;
    $('#poInfo').classList.toggle('bad', !ok);
    $('#poGo').disabled = !ok;
  };
  $$('#poN [data-n]').forEach(b => b.onclick = () => { $$('#poN [data-n]').forEach(x => x.classList.toggle('on', x === b)); update(); });
  $$('.poT, .poV, input[name=poM]').forEach(x => x.onchange = update);
  update();
  $('#poGo').onclick = e => {
    const body = { scope, mode: mode(), count: count(), types: sel('.poT'), levels: sel('.poV') };
    store.set('pOpts', JSON.stringify({ count: body.count, types: body.types.length ? body.types : null, levels: body.levels.length ? body.levels : null }));
    busy(e.target, () => startPractice(body, title), body.mode === 'ai' ? '⏳ AI đang soạn câu hỏi…' : '⏳ Đang chuẩn bị…');
  };
}

/* Phiên luyện tập được lưu tạm trong tab, tải lại trang không bị mất */
let PRACTICE = null;
function savePractice() { try { sessionStorage.setItem('practice', JSON.stringify(PRACTICE)); } catch { } }
function loadPractice() { try { return JSON.parse(sessionStorage.getItem('practice')); } catch { return null; } }
async function startPractice(body, title) {
  const r = await S('/api/practice/start', { method: 'POST', body });
  if (!r.questions.length) return toast('Không có câu hỏi phù hợp', true);
  PRACTICE = { title: title && body.mode !== 'ai' ? title : r.title, questions: r.questions, i: 0, results: [], body: body.mode === 'set' || body.mode === 'bank' ? body : null };
  savePractice();
  closeModal();
  go('#/student/practice');
}

/* ---------- Phiên luyện tập: từng câu, có phản hồi ngay ---------- */
addRoute(/^\/student\/practice$/, async () => {
  if (!PRACTICE) PRACTICE = loadPractice();
  if (!PRACTICE || !store.get('sToken')) return go('#/student/home');
  const P = PRACTICE;
  if (P.results.length > P.i) P.i = P.results.length;   // đã kiểm tra câu này trước khi tải lại trang
  const me = await S('/api/student/me').catch(() => null);
  const next =() => { P.i++; savePractice(); drawQ(); };
  const drawQ = () => {
    if (P.i >= P.questions.length) return summary();
    const q = P.questions[P.i];
    const pct = P.i / P.questions.length * 100;
    const right = P.results.filter(r => r.frac >= 1).length;
    app().innerHTML = studentShell(`<div class="row between"><b>${esc(P.title)}</b>
        <span class="row"><span class="badge" title="Số câu đúng">✅ ${right}</span><span class="badge">Câu ${P.i + 1}/${P.questions.length}</span>
        <button class="sm" id="stop" title="Dừng và xem kết quả các câu đã làm">✕ Dừng</button></span></div>
      <div class="bar" style="margin:10px 0 14px"><i style="width:${pct}%;background:var(--pri)"></i></div>
      <div class="card">${qBadges(q)}<div id="qa"></div><div id="fb"></div>
        <div class="row end" style="margin-top:14px"><button id="skip">Bỏ qua</button><button class="pri" id="chk">Kiểm tra</button></div></div>`, me);
    const ui = renderAnswer(q, $('#qa'));
    $('#stop').onclick = async () => {
      if (P.results.length && !await confirmBox('Dừng luyện tập và xem kết quả các câu đã làm?')) return;
      P.questions = P.questions.slice(0, P.results.length); P.i = P.results.length; savePractice();
      P.results.length ? summary() : (sessionStorage.removeItem('practice'), go('#/student/home'));
    };
    $('#skip').onclick = () => { P.results.push({ q, frac: 0, skipped: true }); next(); };
    $('#chk').onclick = e => busy(e.target, async () => {
      if (!ui.done() && !await confirmBox('Em chưa trả lời xong. Vẫn kiểm tra?')) return;
      const ans = ui.get();
      const r = await S('/api/practice/check', { method: 'POST', body: { question_id: q.id, answer: ans } });
      P.results.push({ q, frac: r.frac, pending: r.pending });
      savePractice();
      $$('#qa button, #qa input, #qa select, #qa textarea').forEach(x => x.disabled = true);
      $('#fb').innerHTML = reviewHTML(q, r.data, ans, r, r.explanation);
      $('#skip').remove();
      const b = $('#chk');
      b.textContent = P.i + 1 < P.questions.length ? 'Câu tiếp ▶' : 'Xem kết quả 🏁';
      b.disabled = false;
      b.onclick = next;
      b.focus();
    }, q.type === 'essay' ? '⏳ AI đang chấm…' : 'Đang kiểm tra…');
  };
  const summary = () => {
    const n = P.results.length;
    const score = P.results.reduce((a, r) => a + (r.frac || 0), 0);
    const pct = n ? Math.round(score / n * 100) : 0;
    app().innerHTML = studentShell(`<div class="card center"><h2>🏁 ${esc(P.title)}</h2>
      <div class="scorebig">${pct}%</div><p>${fmtNum(score)} / ${n} câu đúng</p>
      <p>${pct >= 90 ? '🌟 Xuất sắc! Em nắm bài rất chắc.' : pct >= 70 ? '👍 Tốt lắm! Ôn thêm vài câu sai là ổn.' : pct >= 50 ? '💪 Khá! Hãy xem lại lời giải và luyện thêm.' : '📖 Em nên đọc lại bài trong SGK rồi luyện lại nhé.'}</p>
      <div class="row" style="justify-content:center;flex-wrap:wrap"><a class="btn" href="#/student/home">← Về trang chính</a><button class="pri" id="again">🔁 Luyện lại các câu sai</button>
        ${P.body ? '<button id="more">▶ Luyện tiếp câu mới</button>' : ''}</div></div>
      <div class="card"><h3>Chi tiết</h3>${P.results.map((r, i) => `<div class="lesson-row"><span>${r.skipped ? '⏭' : r.pending ? '⏳' : r.frac >= 1 ? '✅' : r.frac > 0 ? '🟡' : '❌'}</span>
        <div class="grow small">Câu ${i + 1}: ${fmtInline(r.q.content.replace(/```[\s\S]*?```/g, '[code]').slice(0, 120))}</div></div>`).join('')}</div>`, me);
    const wrong = P.results.filter(r => r.frac < 1).map(r => r.q);
    $('#again').disabled = !wrong.length;
    $('#again').onclick = () => { PRACTICE = { title: 'Luyện lại câu sai', questions: wrong, i: 0, results: [] }; savePractice(); render(); };
    if ($('#more')) $('#more').onclick = e => busy(e.currentTarget, () => startPractice(P.body, P.title), 'Đang chuẩn bị…');
  };
  drawQ();
});

/* ---------- Bài kiểm tra ---------- */
addRoute(/^\/exam\/([A-Za-z0-9]+)$/, async code => {
  code = code.toUpperCase();
  if (!store.get('sToken')) { sessionStorage.setItem('afterLogin', '#/exam/' + code); toast('Em hãy đăng nhập để làm bài'); return go('#/student'); }
  let data;
  try { data = await S('/api/exam/' + code); }
  catch (e) {
    app().innerHTML = studentShell(`<div class="card center"><h2>${esc(e.message)}</h2><a class="btn" href="#/student/home">← Về trang chính</a></div>`);
    return;
  }
  const me = data.student;
  if (data.submission) return showExamResult({ ...data, code }, me);

  const answers = data.saved || {};
  let uis = {};
  let endAt = Date.now() + data.remaining * 1000, saveT = null, submitted = false;
  const total = data.questions.reduce((x, q) => x + (q.points || 0), 0);
  const monitor = data.set.monitor !== false, onePage = data.set.one_per_page !== false;
  app().innerHTML = studentShell(`<div class="card"><div class="row between"><div><h2 style="margin:0">${esc(data.set.title)}</h2>
      <div class="small muted">${data.questions.length} câu · ${data.set.duration} phút${data.set.attempts !== 1 && data.set.online ? ` · lượt ${data.attempt}${data.set.attempts ? '/' + data.set.attempts : ''}` : ''}${data.set.online && total ? ` · tổng ${fmtNum(total)} điểm` : ''}</div>
      ${monitor ? '<div class="monitor-tag">🔒 Bài làm đang được giám sát</div>' : ''}</div><div class="timer" id="et" style="background:var(--pri-soft);color:var(--pri)"></div></div>
      ${data.set.note ? `<div class="passage" style="margin-bottom:0">📌 ${fmt(data.set.note)}</div>` : ''}</div>
    <div id="paper"></div>
    ${onePage ? `<div class="sticky-foot"><div class="row between" style="flex-wrap:wrap;gap:8px"><div class="row"><button id="pPrev">◀ Câu trước</button><b id="pPos" style="min-width:90px;text-align:center"></b><button class="pri" id="pNext">Câu tiếp theo ▶</button></div>
        <div class="row"><button id="pFlag" title="Đánh dấu để nhớ quay lại xem câu này trước khi nộp">🚩 Đánh dấu xem lại</button><button class="ok" id="sub">📤 Nộp bài</button></div></div>
        <div class="qpanel-foot" id="nav" style="margin-top:8px"></div></div>`
    : '<div class="sticky-foot"><div class="row between"><div class="qpanel-foot" id="nav"></div><button class="pri big" id="sub">📤 Nộp bài</button></div></div>'}
    <div class="qside card" id="qside"></div>`, me);

  // Thứ tự câu đúng như trên đề (theo phần I, II, III…); mỗi câu kèm tiêu đề phần và đoạn văn dùng chung
  let pages = [], cur = 0;
  const buildPages = () => {
    pages = [];
    let head = null, pass = null;
    [...$('#paper').children].forEach(n => {
      if (n.classList.contains('part-head')) { head = n; pass = null; return; }
      if (n.classList.contains('passage')) { pass = n; return; }
      const q = data.questions.find(x => 'q' + x.id === n.id);
      if (q) pages.push({ n, head, pass: q.group ? pass : null, id: q.id });
    });
  };
  const show = i => {
    cur = Math.max(0, Math.min(pages.length - 1, i));
    if (!onePage) return $('#q' + pages[cur].id).scrollIntoView({ behavior: 'smooth', block: 'center' });
    const p = pages[cur];
    [...$('#paper').children].forEach(n => n.style.display = (n === p.n || n === p.head || n === p.pass) ? '' : 'none');
    $('#pPos').textContent = `Câu ${cur + 1} / ${pages.length}`;
    $('#pPrev').disabled = cur === 0;
    $('#pNext').disabled = cur === pages.length - 1;
    nav();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };
  // Bảng câu hỏi: nút số của tất cả các câu (đã làm / chưa làm / đang xem / đánh dấu xem lại), bấm để tới câu đó
  const flagKey = 'flags-' + code;
  const flags = new Set(JSON.parse(sessionStorage.getItem(flagKey) || '[]'));
  const saveFlags = () => sessionStorage.setItem(flagKey, JSON.stringify([...flags]));
  const qBtn = (p, i, cls = '') => `<button class="${uis[p.id].done() ? 'done' : ''} ${flags.has(p.id) ? 'flag' : ''} ${onePage && i === cur ? 'cur' : ''} ${cls}" data-go="${i}"
      title="Câu ${i + 1}: ${uis[p.id].done() ? 'đã làm' : 'chưa làm'}${flags.has(p.id) ? ', cần xem lại' : ''}">${i + 1}</button>`;
  const qGrid = (cls, flat) => {
    if (flat) return `<div class="qnav">${pages.map((p, i) => qBtn(p, i, cls)).join('')}</div>`;
    const groups = [];
    pages.forEach((p, i) => {
      if (!groups.length || groups[groups.length - 1].head !== p.head) groups.push({ head: p.head, items: [] });
      groups[groups.length - 1].items.push(qBtn(p, i, cls));
    });
    return groups.map(g => `${g.head && groups.length > 1 ? `<div class="qnav-part">${esc(g.head.querySelector('h3')?.textContent || '')}</div>` : ''}<div class="qnav">${g.items.join('')}</div>`).join('');
  };
  const legend = '<div class="qlegend"><span><i class="done"></i>Đã làm</span><span><i></i>Chưa làm</span><span><i class="flag"></i>Cần xem lại</span>' + (onePage ? '<span><i class="cur"></i>Đang xem</span>' : '') + '</div>';
  const nav = () => {
    const nDone = pages.filter(p => uis[p.id].done()).length;
    const head = `<div class="row between"><b>📋 Bảng câu hỏi</b><span class="small"><b>${nDone}</b>/${pages.length} câu đã làm</span></div>`;
    $('#qside').innerHTML = head + qGrid() + legend;
    $('#nav').innerHTML = `<div class="qpanel-head small muted">Bấm số câu để chuyển tới câu đó · đã làm ${nDone}/${pages.length}${flags.size ? ` · 🚩 ${flags.size} câu cần xem lại` : ''}</div>` + qGrid('', true);
    if (onePage && pages[cur]) {
      const f = flags.has(pages[cur].id);
      $('#pFlag').textContent = f ? '🚩 Bỏ đánh dấu' : '🚩 Đánh dấu xem lại';
      $('#pFlag').classList.toggle('warn', f);
    }
    $$('[data-go]').forEach(b => b.onclick = () => { closeModal(); show(+b.dataset.go); });
  };
  const autosave = () => {
    clearTimeout(saveT);
    saveT = setTimeout(sync, 1500);
  };
  // Lưu bài và hỏi máy chủ thời gian còn lại (thầy cô có thể cộng giờ hoặc thu bài sớm)
  const sync = () => S(`/api/exam/${code}/save`, { method: 'POST', body: { answers: collect() } }).then(r => {
    if (submitted) return;
    if (r.closed) { submitted = true; stopAll(); toast('Thầy cô đã thu bài'); go('#/exam/' + code, true); return; }
    if (r.remaining != null && Math.abs(Date.now() + r.remaining * 1000 - endAt) > 3000) {
      if (r.remaining * 1000 > endAt - Date.now() + 30000) toast('Thầy cô đã cộng thêm thời gian làm bài');
      endAt = Date.now() + r.remaining * 1000;
    }
  }).catch(() => { });
  const beat = setInterval(sync, 20000);
  const collect = () => { const o = {}; data.questions.forEach(q => o[q.id] = uis[q.id].get()); return o; };
  uis = renderExamPaper($('#paper'), data, answers, () => { nav(); autosave(); });
  buildPages();
  if (onePage) {
    $('#pPrev').onclick = () => show(cur - 1);
    $('#pNext').onclick = () => show(cur + 1);
    $('#pFlag').onclick = () => { const id = pages[cur].id; flags.has(id) ? flags.delete(id) : flags.add(id); saveFlags(); nav(); };
    show(0);
  } else nav();

  /* ----- Giám sát: toàn màn hình, ghi lại mỗi lần chuyển tab / mở cửa sổ khác / thoát toàn màn hình -----
     Trình duyệt không cho trang web chặn hẳn việc chuyển tab, nên app phát hiện, cảnh báo và báo cho thầy cô. */
  let leaves = 0, lastViol = 0, started = !monitor;
  const fsOK = !!document.documentElement.requestFullscreen;
  const enterFS = () => fsOK && !document.fullscreenElement ? document.documentElement.requestFullscreen().catch(() => { }) : Promise.resolve();
  const hideWarn = () => { const w = $('.leave-warn'); if (w) w.parentNode.removeChild(w); };
  const warnBox = (title, msg, btn) => {
    hideWarn();
    document.body.insertAdjacentHTML('beforeend', `<div class="leave-warn"><div><h2>${title}</h2><p>${msg}</p><button class="pri big" id="lwOk">${btn}</button></div></div>`);
    $('#lwOk').onclick = () => { hideWarn(); if (monitor) enterFS(); };
  };
  const violation = why => {
    if (submitted || !started || !(monitor || data.set.warn_leave)) return;
    const now = Date.now();
    if (now - lastViol < 2000) return;   // một lần rời trang thường bật nhiều sự kiện cùng lúc
    lastViol = now;
    leaves++;
    S(`/api/exam/${code}/leave`, { method: 'POST', body: {} }).catch(() => { });
    setTimeout(() => {
      if (submitted) return;
      warnBox('⚠️ Em vừa ' + why, `Lần vi phạm thứ <b>${leaves}</b> đã được ghi lại và gửi cho thầy cô.`,
        monitor && fsOK ? '⛶ Quay lại toàn màn hình và làm tiếp' : 'Tiếp tục làm bài');
    }, 200);
  };
  const onVis = () => { if (document.visibilityState === 'hidden') violation('rời khỏi trang làm bài (chuyển tab / thu nhỏ cửa sổ)'); };
  const onBlur = () => { if (monitor) violation('chuyển sang cửa sổ hoặc ứng dụng khác'); };
  const onFS = () => { if (monitor && !document.fullscreenElement) violation('thoát chế độ toàn màn hình'); };
  const noCopy = e => { if (monitor) e.preventDefault(); };
  document.addEventListener('visibilitychange', onVis);
  window.addEventListener('blur', onBlur);
  document.addEventListener('fullscreenchange', onFS);
  ['copy', 'cut', 'contextmenu'].forEach(ev => document.addEventListener(ev, noCopy));
  if (monitor) {
    document.body.insertAdjacentHTML('beforeend', `<div class="leave-warn"><div style="max-width:480px">
      <h2>🔒 Bài kiểm tra có giám sát</h2>
      <p style="text-align:left">Khi làm bài:</p><ul style="text-align:left;margin-top:0">
        ${fsOK ? '<li>Bài làm hiện <b>toàn màn hình</b>.</li>' : ''}
        <li>Mỗi lần em <b>chuyển tab, mở cửa sổ/ứng dụng khác${fsOK ? ' hoặc thoát toàn màn hình' : ''}</b> đều bị ghi lại và gửi cho thầy cô.</li>
        <li>Không sao chép được nội dung đề.</li>
        ${onePage ? '<li>Mỗi lần hiện <b>một câu</b>; bấm <b>Câu tiếp theo</b> để sang câu sau, hoặc bấm số câu trong <b>Bảng câu hỏi</b> để tới câu bất kỳ, xem lại và sửa trước khi nộp.</li>' : ''}</ul>
      <button class="pri big" id="lwOk">▶ Bắt đầu làm bài</button></div></div>`);
    $('#lwOk').onclick = () => { hideWarn(); enterFS(); setTimeout(() => started = true, 800); };
  }

  const stopAll = () => {
    clearInterval(tm); clearInterval(beat); hideWarn();
    window.removeEventListener('beforeunload', warn);
    document.removeEventListener('visibilitychange', onVis);
    window.removeEventListener('blur', onBlur);
    document.removeEventListener('fullscreenchange', onFS);
    ['copy', 'cut', 'contextmenu'].forEach(ev => document.removeEventListener(ev, noCopy));
    if (document.fullscreenElement) document.exitFullscreen().catch(() => { });
  };
  // Xem lại toàn bộ bài trước khi nộp: câu chưa làm, câu đã đánh dấu; bấm số câu để quay lại sửa
  const reviewBox = () => new Promise(res => {
    const miss = pages.map((p, i) => uis[p.id].done() ? null : i + 1).filter(Boolean);
    const fl = pages.map((p, i) => flags.has(p.id) ? i + 1 : null).filter(Boolean);
    const m = modal('📋 Xem lại bài trước khi nộp', `${qGrid('big')}${legend}
      <p>${miss.length ? `⚠️ Em còn <b>${miss.length}</b> câu chưa làm: <b>${miss.join(', ')}</b>.` : '✅ Em đã làm tất cả các câu.'}</p>
      ${fl.length ? `<p>🚩 Câu em đánh dấu cần xem lại: <b>${fl.join(', ')}</b>.</p>` : ''}
      <p class="small muted">Bấm vào số câu để quay lại xem và sửa. Sau khi nộp em không sửa được nữa.</p>`,
      { buttons: '<button data-no>◀ Quay lại làm bài</button><button class="ok" data-yes>📤 Nộp bài</button>' });
    $$('#modal [data-go]').forEach(b => b.onclick = () => { closeModal(); res(false); show(+b.dataset.go); });
    m.querySelector('[data-yes]').onclick = () => { closeModal(); res(true); };
    m.querySelector('[data-no]').onclick = () => { closeModal(); res(false); };
    m.querySelector('[data-close]').onclick = () => { closeModal(); res(false); };
  });
  const submit = async (force = false) => {
    if (submitted) return;
    if (!force && !await reviewBox()) return;
    submitted = true;
    clearInterval(tm); clearInterval(beat);
    const b = $('#sub');
    b.disabled = true;
    b.textContent = '⏳ Đang nộp và chấm bài…';
    try {
      const r = await S(`/api/exam/${code}/submit`, { method: 'POST', body: { answers: collect() } });
      stopAll();
      showExamResult({ set: data.set, submission: r, code, can_retry: data.set.online && data.set.attempts !== 1 && (data.set.attempts === 0 || data.attempt < data.set.attempts) }, me);
    } catch (e) { submitted = false; b.disabled = false; b.textContent = '📤 Nộp bài'; fail(e); }
  };
  $('#sub').onclick = () => submit();
  const tick = () => {
    const s = Math.max(0, Math.round((endAt - Date.now()) / 1000));
    $('#et').textContent = `⏱ ${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
    $('#et').style.background = s < 60 ? 'var(--bad-soft)' : 'var(--pri-soft)';
    if (s === 0) { toast('Hết giờ! Bài làm được nộp tự động.'); submit(true); }
  };
  const tm = setInterval(tick, 1000);
  tick();
  const warn = e => { if (!submitted) { e.preventDefault(); e.returnValue = ''; } };
  window.addEventListener('beforeunload', warn);
  onLeave(() => { const was = submitted; stopAll(); if (!was) S(`/api/exam/${code}/save`, { method: 'POST', body: { answers: collect() } }).catch(() => { }); });
});

function showExamResult(data, me) {
  const s = data.submission;
  const ten = s.max_score ? s.score / s.max_score * 10 : 0;
  app().innerHTML = studentShell(`<div class="card center"><h2>${esc(data.set.title)}</h2>
    <p class="muted">Đã nộp lúc ${s.submitted ? new Date(s.submitted * 1000).toLocaleString('vi-VN') : ''}</p>
    ${s.hidden_score ? '<p style="font-size:20px">✅ Bài làm đã được nộp thành công.</p><p class="muted">Thầy cô sẽ thông báo điểm sau.</p>' : `
    <div class="scorebig">${fmtNum(ten)}<span style="font-size:24px" class="muted">/10</span></div>
    <p>${fmtNum(s.score)} / ${fmtNum(s.max_score)} điểm ${s.status === 'pending' ? '<br><span class="badge y">Còn câu tự luận chờ thầy cô chấm – điểm có thể thay đổi</span>' : ''}</p>`}
    <div class="row" style="justify-content:center"><a class="btn" href="#/student/home">← Về trang chính</a>
    ${data.can_retry ? '<button class="pri" id="exRetry">🔁 Làm lại (lượt mới)</button>' : ''}</div></div>
    ${s.details ? s.details.map((d, i) => `<div class="card">${qBadges(d.question, `<b>Câu ${i + 1}</b>`)}<div class="qtext">${fmt(d.question.content)}</div>
      ${reviewHTML(d.question, d.question.data, d.answer, d.result, d.question.explanation)}</div>`).join('') : s.hidden_score ? '' : '<p class="center muted">Thầy cô chưa cho xem đáp án chi tiết.</p>'}`, me);
  typesetMath(app());
  if ($('#exRetry')) $('#exRetry').onclick = e => busy(e.target, async () => {
    if (!await confirmBox('Bắt đầu lượt làm mới? Bài làm mới sẽ thay cho kết quả hiện tại trong bảng điểm.')) return;
    await S(`/api/exam/${data.code}/retry`, { method: 'POST', body: {} });
    go('#/exam/' + data.code, true);
  });
}

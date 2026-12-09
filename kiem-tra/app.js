/* Kiểm tra online – giao diện học sinh và giáo viên */
(function () {
  'use strict';
  const X = window.XaoDe;
  const W = window.XaoDeWord;
  const XL = window.XaoDeXlsx;
  const KTc = window.KT;
  const CFG = window.KT_CONFIG || {};
  const $ = (id) => document.getElementById(id);
  const qsa = (sel, el) => Array.from((el || document).querySelectorAll(sel));

  // ======================= Tiện ích =======================
  const LS = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } },
    del(k) { try { localStorage.removeItem(k); } catch (e) { /* */ } },
  };
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function fmt(text) {
    let s = esc(text || '');
    s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)\)/g, (m, alt, src) => {
      if (!/^(https?:|data:image\/)/i.test(src)) return m;
      const z = /^(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)cm(?:\|.*)?$/.exec(alt);
      return `<img src="${src}" alt=""${z ? ` style="width:${z[1]}cm;max-width:100%;height:auto"` : ''}>`;
    });
    return s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|[^_])__([^_\n]+?)__(?!_)/g, '$1<u>$2</u>');
  }
  function paras(text) {
    const lines = String(text || '').split('\n').filter((l) => l.trim());
    const out = [];
    lines.forEach((l) => {
      if (W.isTableLine(l)) {
        const last = out[out.length - 1];
        const cells = W.splitTableLine(l);
        if (last && last.rows) last.rows.push(cells); else out.push({ rows: [cells] });
      } else out.push(l);
    });
    return out.map((l) => {
      if (l.rows) {
        if (l.rows.every((r) => r.every((c) => /^:?-{2,}:?$/.test(c) || !c))) return '';
        const rows = l.rows.filter((r) => !r.every((c) => /^:?-{2,}:?$/.test(c)));
        const n = Math.max(...rows.map((r) => r.length));
        return '<table class="data">' + rows.map((r) => '<tr>' + Array.from({ length: n }, (_, c) => `<td>${fmt(r[c] || '')}</td>`).join('') + '</tr>').join('') + '</table>';
      }
      return `<p>${fmt(l.trim())}</p>`;
    }).join('');
  }
  function typeset(el, tries) {
    tries = tries || 0;
    if (!el) return;
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise([el]).catch(() => {});
    } else if (tries < 40) setTimeout(() => typeset(el, tries + 1), 300);
  }
  let toastT = 0;
  function toast(msg, bad, ms) {
    const t = $('toast');
    t.textContent = msg;
    t.className = 'toast' + (bad ? ' bad' : '');
    t.hidden = false;
    clearTimeout(toastT);
    toastT = setTimeout(() => (t.hidden = true), ms || 3500);
  }
  let modalOnClose = null;
  function modal(html, onClose) {
    $('modalBody').innerHTML = html;
    $('modal').hidden = false;
    modalOnClose = onClose || null;
    typeset($('modalBody'));
    return $('modalBody');
  }
  function closeModal() {
    $('modal').hidden = true;
    $('modalBody').innerHTML = '';
    const f = modalOnClose; modalOnClose = null;
    if (f) f();
  }
  $('modalX').onclick = closeModal;
  $('modal').addEventListener('click', (e) => { if (e.target === $('modal') && !$('modal').dataset.lock) closeModal(); });
  function confirmBox(html, okText, danger) {
    return new Promise((resolve) => {
      let done = false;
      const body = modal(`${html}<div class="modal-actions"><button class="btn ghost" data-a="no" type="button">Hủy</button>` +
        `<button class="btn ${danger ? 'danger' : 'primary'}" data-a="yes" type="button">${esc(okText || 'Đồng ý')}</button></div>`, () => { if (!done) resolve(false); });
      body.querySelector('[data-a=yes]').onclick = () => { done = true; closeModal(); resolve(true); };
      body.querySelector('[data-a=no]').onclick = () => { done = true; closeModal(); resolve(false); };
    });
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function fmtDate(ms) {
    if (!ms) return '';
    const d = new Date(ms);
    return `${pad(d.getHours())}:${pad(d.getMinutes())} ${pad(d.getDate())}/${pad(d.getMonth() + 1)}/${d.getFullYear()}`;
  }
  function fmtDur(ms) {
    const s = Math.max(0, Math.round(ms / 1000));
    return `${Math.floor(s / 60)} ph ${pad(s % 60)} giây`;
  }
  function toLocalInput(ms) {
    if (!ms) return '';
    const d = new Date(ms);
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }
  function fromLocalInput(v) { return v ? new Date(v).getTime() || 0 : 0; }
  function num(v, d) { const x = parseFloat(String(v).replace(',', '.')); return isNaN(x) ? d : x; }
  function roundN(x, n) { const p = Math.pow(10, n || 2); return Math.round(x * p) / p; }
  function fmtNum(x) { return String(roundN(x, 2)).replace('.', ','); }
  async function copyText(t) {
    try { await navigator.clipboard.writeText(t); return true; } catch (e) {
      const ta = document.createElement('textarea');
      ta.value = t; document.body.appendChild(ta); ta.select();
      let ok = false; try { ok = document.execCommand('copy'); } catch (x) { /* */ }
      ta.remove(); return ok;
    }
  }
  function download(name, blob) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a); a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
  }
  function secName(sec, si, total) {
    if (sec.label) return sec.label.charAt(0) + sec.label.slice(1).toLowerCase().replace(/\b(i{1,3}|iv|v)\b/g, (m) => m.toUpperCase());
    if (total <= 1) return '';
    return 'Phần ' + (si + 1);
  }
  const TYPE_NAME = { mcq: 'Nhiều lựa chọn', tf: 'Đúng/Sai', short: 'Trả lời ngắn', essay: 'Tự luận' };

  // ======================= Máy chủ =======================
  function normServer(s) {
    s = String(s || '').trim();
    if (!s) return '';
    if (s === 'demo') return 'demo';
    if (/^[\w-]{30,}$/.test(s)) return `https://script.google.com/macros/s/${s}/exec`;
    if (/^https:\/\/script\.google(usercontent)?\.com\//.test(s)) {
      s = s.replace(/[?#].*$/, '').replace(/\/(dev|edit|exec)?\/?$/, '/exec');
      if (!/\/exec$/.test(s)) s += '/exec';
      return s;
    }
    return '';
  }
  function serverParam(url) {
    if (url === 'demo') return 'demo';
    const m = /^https:\/\/script\.google\.com\/macros\/s\/([\w-]+)\/exec$/.exec(url);
    return m ? m[1] : url;
  }
  function hashStr(s) { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }

  // Bản lưu thử ngay trong trình duyệt (chế độ dùng thử)
  const LocalStore = {
    _d() { return LS.get('ktdemo', { tests: {}, atts: {} }); },
    _s(d) { if (!LS.set('ktdemo', d)) throw Object.assign(new Error('Bộ nhớ trình duyệt đã đầy (đề có quá nhiều hình ảnh?).'), { userMessage: true }); },
    getTest(code) { return this._d().tests[code] || null; },
    saveTest(t) { const d = this._d(); d.tests[t.code] = t; this._s(d); },
    deleteTest(code) { const d = this._d(); delete d.tests[code]; Object.keys(d.atts).forEach((k) => { if (d.atts[k].code === code) delete d.atts[k]; }); this._s(d); },
    listTests() { return Object.values(this._d().tests); },
    getAttempt(id) { return this._d().atts[id] || null; },
    addAttempt(a) { const d = this._d(); d.atts[a.id] = a; this._s(d); },
    updateAttempt(a) { this.addAttempt(a); },
    findAttempts(code, key) { return Object.values(this._d().atts).filter((a) => a.code === code && a.key === key); },
    listAttempts(code) { return Object.values(this._d().atts).filter((a) => a.code === code); },
    listAttemptsAll() { return Object.values(this._d().atts); },
    recordResult() {},
    withLock(fn) { return fn(); },
  };

  class ApiError extends Error {
    constructor(msg, extra) { super(msg); Object.assign(this, extra || {}); }
  }
  async function api(server, action, data) {
    if (!server) throw new ApiError('Chưa có địa chỉ máy chủ.');
    if (server === 'demo') {
      await sleep(120);
      const r = KTc.handle(action, JSON.parse(JSON.stringify(data || {})), LocalStore, { demo: true });
      if (!r.ok) throw new ApiError(r.error, { code: r.code, retry: false });
      return r;
    }
    let res, txt;
    try {
      res = await fetch(server, {
        method: 'POST', redirect: 'follow',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(Object.assign({ action }, data || {})),
      });
      txt = await res.text();
    } catch (e) {
      throw new ApiError('Không kết nối được máy chủ (mất mạng hoặc sai địa chỉ).', { retry: true, network: true });
    }
    let r;
    try { r = JSON.parse(txt); } catch (e) {
      if (/accounts\.google\.com|ServiceLogin/i.test(txt)) throw new ApiError('Máy chủ yêu cầu đăng nhập Google: khi triển khai hãy chọn "Người có quyền truy cập: Bất kỳ ai".');
      throw new ApiError(`Máy chủ trả về dữ liệu lạ (mã ${res.status}). Hãy kiểm tra lại URL /exec và triển khai "Ứng dụng web".`, { retry: res.status >= 500 || res.status === 429 });
    }
    if (!r.ok) throw new ApiError(r.error || 'Lỗi không rõ.', { code: r.code, retry: !!r.retry });
    return r;
  }
  async function apiRetry(server, action, data, opts) {
    opts = opts || {};
    const max = opts.tries || 6;
    for (let i = 1; ; i++) {
      try { return await api(server, action, data); } catch (e) {
        if (!e.retry || i >= max) throw e;
        if (opts.onRetry) opts.onRetry(i, e);
        await sleep(Math.min(15000, 1000 * Math.pow(1.7, i)) * (0.6 + Math.random() * 0.8));
      }
    }
  }

  // ======================= Hiển thị câu hỏi =======================
  // order: cấu trúc hiển thị (đã đảo nếu cần): [{ sec, si, items: [{ group?, passage, title } | { q, no, opt: [chỉ số gốc] }] }]
  function buildOrder(test, seed) {
    const s = test.settings || {};
    const rng = X.makeRng(seed || 'goc');
    const multi = test.sections.length > 1;
    let cont = 0;
    return test.sections.map((sec, si) => {
      let units = sec.units.slice();
      if (seed && s.shuffleQ) units = X.shuffle(units, rng);
      const items = [];
      let no = 0;
      units.forEach((u) => {
        let qs = u.kind === 'group' ? u.questions.slice() : [u.question];
        if (u.kind === 'group') {
          if (seed && s.shuffleQ) qs = X.shuffle(qs, rng);
          items.push({ group: true, title: u.title, passage: u.passage, first: null });
        }
        qs.forEach((q) => {
          no++; cont++;
          let opt = (q.options || []).map((_, i) => i);
          if (seed && s.shuffleOpt && q.type === 'mcq' && !q.lock) opt = X.shuffle(opt, rng);
          items.push({ q, no: multi ? no : cont, opt });
        });
      });
      return { sec, si, items, name: secName(sec, si, test.sections.length) };
    });
  }

  function questionHTML(it, mode, st) {
    const q = it.q;
    const L = (i) => String.fromCharCode(65 + i);
    const st0 = st || {};
    const a = st0.answers ? st0.answers[q.id] : undefined;
    const d = st0.detail ? st0.detail[q.id] : null;
    let body = '';
    if (q.type === 'mcq') {
      const keyIdx = d && d.key ? d.key.charCodeAt(0) - 65 : -1;
      body = '<div class="opts">' + it.opt.map((oi, pos) => {
        const o = q.options[oi];
        let cls = 'opt';
        if (mode === 'exam' && a === oi) cls += ' sel';
        if (mode === 'preview' && o.correct) cls += ' correct';
        if (mode === 'review') {
          if (d && d.given === oi) cls += ' sel';
          if (oi === keyIdx) cls += ' right';
          else if (d && d.given === oi) cls += ' wrong';
        }
        return `<label class="${cls}" data-i="${oi}">${mode === 'exam' ? `<input type="radio" name="q${q.id}" value="${oi}"${a === oi ? ' checked' : ''}>` : ''}` +
          `<span class="L">${L(pos)}</span><div class="opt-text">${paras(o.text)}</div></label>`;
      }).join('') + '</div>';
      if (mode === 'review' && d) {
        const kpos = it.opt.indexOf(keyIdx);
        const gpos = it.opt.indexOf(d.given);
        body += `<div class="key">Em chọn: <b>${gpos >= 0 ? L(gpos) : '(bỏ trống)'}</b> · Đáp án đúng: <span class="good">${kpos >= 0 ? L(kpos) : '?'}</span></div>`;
      }
    } else if (q.type === 'tf') {
      const arr = Array.isArray(a) ? a : [];
      const key = d && d.key ? d.key.split('') : [];
      const given = d && Array.isArray(d.given) ? d.given : [];
      body = '<div class="opts">' + it.opt.map((oi) => {
        const o = q.options[oi];
        let cls = 'tf-row';
        let v = mode === 'exam' ? arr[oi] : mode === 'review' ? given[oi] : null;
        if (mode === 'preview') { v = o.correct; if (o.correct) cls += ' correct'; }
        if (mode === 'review' && key[oi]) {
          const want = key[oi] === 'Đ';
          if (v === want) cls += ' right'; else cls += ' wrong';
        }
        const kt = mode === 'review' && key[oi] ? `<span class="small ${v === (key[oi] === 'Đ') ? 'good' : 'bad'}" style="margin-left:6px">→ ${key[oi] === 'Đ' ? 'Đúng' : 'Sai'}</span>` : '';
        return `<div class="${cls}" data-i="${oi}"><span class="L">${String.fromCharCode(97 + oi)})</span><div class="opt-text">${paras(o.text)}</div>` +
          `<div class="tf-btns"><button type="button" class="t${v === true ? ' on' : ''}" data-v="1"${mode !== 'exam' ? ' disabled' : ''}>Đúng</button>` +
          `<button type="button" class="f${v === false ? ' on' : ''}" data-v="0"${mode !== 'exam' ? ' disabled' : ''}>Sai</button>${kt}</div></div>`;
      }).join('') + '</div>';
      if (mode === 'review' && d) body += `<div class="key">Đúng ${d.items || 0}/${q.options.length} ý.</div>`;
    } else if (q.type === 'short') {
      if (mode === 'exam') body = `<input class="short-in" data-id="${q.id}" maxlength="200" placeholder="Nhập đáp án" value="${esc(a == null ? '' : a)}" autocomplete="off">`;
      else if (mode === 'preview') body = `<div class="key">Đáp án: <span class="good">${esc(q.answer || '(chưa có)')}</span></div>`;
      else if (d) body = `<div class="key">Em trả lời: <b class="${d.ok ? 'good' : 'bad'}">${esc(d.given == null || d.given === '' ? '(bỏ trống)' : d.given)}</b> · Đáp án: <span class="good">${esc(d.key)}</span></div>`;
    } else {
      if (mode === 'exam') body = `<textarea class="essay-in" data-id="${q.id}" maxlength="8000" placeholder="Viết câu trả lời…">${esc(a == null ? '' : a)}</textarea>`;
      else if (mode === 'review' && d) body = `<div class="key">Bài làm: <div class="note">${esc(d.given || '(bỏ trống)')}</div>${d.pending ? 'Đang chờ giáo viên chấm.' : `Điểm: <b>${fmtNum(d.pts)}</b>/${fmtNum(d.max)}`}</div>`;
      else if (mode === 'preview') body = '<div class="key muted">Học sinh gõ câu trả lời; thầy/cô chấm tay trong trang kết quả.</div>';
    }
    let mark = '';
    if (mode === 'review' && d && q.type !== 'essay') mark = `<span class="pv-type ${d.ok ? 'good' : 'bad'}" style="font-weight:600;color:var(--${d.ok ? 'ok' : d.pts > 0 ? 'warn' : 'bad'})">${d.ok ? '✔' : d.pts > 0 ? '◐' : '✘'} ${fmtNum(d.pts)}đ</span>`;
    if (mode === 'preview') mark = `<span class="pv-type">${TYPE_NAME[q.type]}${q.lock && q.type === 'mcq' ? ' · không đảo PA' : ''}</span>`;
    const flag = mode === 'exam' ? `<button type="button" class="flag-btn${st0.flags && st0.flags[q.id] ? ' on' : ''}" title="Đánh dấu để xem lại">🚩</button>` : '';
    return `<div class="q${mode === 'preview' ? ' preview-q' : ''}" id="q-${q.id}" data-id="${q.id}" data-type="${q.type}">` +
      `<div class="q-head"><span class="q-no">Câu ${it.no}.</span><div class="q-stem">${paras(q.stem)}</div>${flag}${mark}</div>${body}</div>`;
  }

  function examHTML(order, mode, st) {
    return order.map((s) => {
      let h = '';
      if (s.name || s.sec.intro) h += `<div class="sec">${s.name ? `<b>${esc(s.name)}.</b> ` : ''}${fmt(s.sec.intro || '').replace(/\n/g, '<br>')}</div>`;
      s.items.forEach((it) => {
        if (it.group) {
          if (it.title || it.passage) h += `<div class="passage">${it.title ? `<p><b>${fmt(it.title)}</b></p>` : ''}${paras(it.passage)}</div>`;
        } else h += questionHTML(it, mode, st);
      });
      return h;
    }).join('');
  }

  // ======================= Điều hướng =======================
  const VIEWS = ['v-home', 'v-join', 'v-exam', 'v-result', 'v-setup', 'v-list', 'v-edit', 'v-results'];
  function show(id) {
    VIEWS.forEach((v) => ($(v).hidden = v !== id));
    document.body.classList.toggle('examining', id === 'v-exam');
    window.scrollTo(0, 0);
    if (id !== 'v-results') stopAuto();
  }
  const params = new URLSearchParams(location.search);

  function route() {
    const code = (params.get('de') || '').toUpperCase().trim();
    if (code && location.hash !== '#gv' && !location.hash.startsWith('#gv/')) return studentOpen(code, params.get('sv'));
    const h = location.hash;
    if (h === '#gv' || h.startsWith('#gv/')) return teacherRoute(h);
    show('v-home');
  }
  window.addEventListener('hashchange', () => { if (!exam) route(); });
  qsa('[data-go=list]').forEach((b) => (b.onclick = () => { location.hash = '#gv'; }));

  $('homeJoin').addEventListener('submit', (e) => {
    e.preventDefault();
    const code = $('homeCode').value.trim().toUpperCase();
    if (!code) return;
    const url = new URL(location.href);
    url.hash = '';
    url.search = '?de=' + encodeURIComponent(code);
    location.href = url.toString();
  });

  // ======================= HỌC SINH =======================
  let exam = null; // trạng thái bài đang làm
  let joinCtx = null;

  function studentServer(sv) {
    if (sv) return normServer(sv);
    if (CFG.server) return normServer(CFG.server);
    const t = LS.get('kt_teacher', null);
    return t && t.server ? t.server : '';
  }
  function attKey(server, code) { return 'kt_att_' + hashStr(server) + '_' + code; }

  async function studentOpen(code, sv) {
    show('v-join');
    $('joinLoading').hidden = false; $('joinBody').hidden = true; $('joinError').hidden = true;
    const server = studentServer(sv);
    if (!server) {
      $('joinLoading').hidden = true;
      $('joinError').hidden = false;
      $('joinError').textContent = 'Link chưa đầy đủ. Hãy mở đúng đường link giáo viên gửi (link có chứa "&sv=…").';
      return;
    }
    const saved = LS.get(attKey(server, code), null);
    // Bài đã nộp nhưng chưa nhận được xác nhận => nộp lại ngay
    if (saved && saved.pendingSubmit) {
      $('joinLoading').textContent = 'Đang nộp lại bài làm của em…';
    }
    let r;
    try {
      r = await apiRetry(server, 'getTest', { code }, { tries: 5, onRetry: (i) => ($('joinLoading').textContent = `Đang kết nối máy chủ… (thử lại lần ${i})`) });
    } catch (e) {
      if (saved && saved.pendingSubmit) return resumePendingSubmit(server, code, saved);
      $('joinLoading').hidden = true;
      $('joinError').hidden = false;
      $('joinError').textContent = e.message;
      const last = LS.get('kt_res_' + hashStr(server) + '_' + code, null);
      if (last) $('joinError').innerHTML += '<br><a href="#" id="seeLast">Xem lại kết quả lần nộp trước</a>';
      if (last) $('seeLast').onclick = (ev) => { ev.preventDefault(); showResult(last.test, last.order, last.result, last.answers); };
      return;
    }
    const test = r.test;
    joinCtx = { server, code, test, saved };
    if (saved && saved.pendingSubmit) return resumePendingSubmit(server, code, saved, test);
    document.title = test.title + ' – Kiểm tra online';
    $('joinLoading').hidden = true; $('joinBody').hidden = false;
    $('joinCode').textContent = 'Mã bài: ' + test.code;
    $('joinTitle').textContent = test.title;
    const s = test.settings;
    const info = [`⏱ ${s.duration} phút`, `📝 ${test.count} câu`];
    if (s.maxAttempts > 1) info.push(`🔁 Được làm ${s.maxAttempts} lượt`);
    if (s.closeAt) info.push(`⛔ Đóng lúc ${fmtDate(s.closeAt)}`);
    $('joinInfo').innerHTML = info.map((x) => `<li>${esc(x)}</li>`).join('');
    $('joinNote').hidden = !test.note; $('joinNote').textContent = test.note || '';
    $('stClassWrap').hidden = !s.requireClass;
    $('stClass').required = !!s.requireClass;
    const who = saved || LS.get('kt_student', null);
    if (who) { $('stName').value = who.name || ''; $('stClass').value = who.cls || ''; }
    $('joinBtn').textContent = saved && saved.attemptId ? 'Tiếp tục làm bài' : 'Bắt đầu làm bài';
    $('joinResume').hidden = true;
    $('joinMsg').hidden = true;
    $('joinRules').textContent = 'Thời gian được tính từ lúc bấm bắt đầu. Bài làm được lưu tự động; nếu lỡ tắt trang, mở lại link và nhập đúng họ tên, lớp để làm tiếp. ' +
      (s.antiCheat ? 'Số lần em rời khỏi trang làm bài sẽ được ghi lại.' : '');
  }

  async function doStart(confirmResume) {
    const ctx = joinCtx;
    if (!ctx) return;
    const name = $('stName').value.replace(/\s+/g, ' ').trim();
    const cls = $('stClass').value.replace(/\s+/g, ' ').trim();
    $('joinMsg').hidden = true;
    if (name.split(' ').length < 2) { $('joinMsg').hidden = false; $('joinMsg').textContent = 'Hãy nhập đầy đủ họ và tên (có dấu).'; return; }
    if (ctx.test.settings.requireClass && !cls) { $('joinMsg').hidden = false; $('joinMsg').textContent = 'Hãy nhập lớp.'; return; }
    LS.set('kt_student', { name, cls });
    $('joinBtn').disabled = true; $('joinResume').disabled = true;
    const old = $('joinBtn').textContent;
    $('joinBtn').textContent = 'Đang vào bài…';
    try {
      const saved = ctx.saved && KTc.nameKey(ctx.saved.name, ctx.saved.cls) === KTc.nameKey(name, cls) ? ctx.saved : null;
      const r = await apiRetry(ctx.server, 'start', { code: ctx.code, name, cls, resumeId: saved ? saved.attemptId : '', confirmResume: !!confirmResume },
        { tries: 6, onRetry: (i) => ($('joinBtn').textContent = `Máy chủ đang bận, thử lại lần ${i}…`) });
      startExam(ctx, r, name, cls, saved);
    } catch (e) {
      $('joinMsg').hidden = false;
      $('joinMsg').textContent = e.message;
      $('joinResume').hidden = e.code !== 'needConfirm';
    } finally {
      $('joinBtn').disabled = false; $('joinResume').disabled = false;
      $('joinBtn').textContent = old;
    }
  }
  $('joinForm').addEventListener('submit', (e) => { e.preventDefault(); doStart(false); });
  $('joinResume').onclick = () => doStart(true);

  function startExam(ctx, r, name, cls, saved) {
    const test = ctx.test;
    const s = test.settings;
    const offset = r.serverNow - Date.now();
    let deadline = r.startedAt + s.duration * 60000;
    if (s.closeAt && s.closeAt < deadline) deadline = s.closeAt;
    let answers = r.answers || {};
    let flags = {};
    let tabs = r.tabs || 0;
    if (saved && saved.attemptId === r.attemptId) {
      answers = Object.assign({}, answers, saved.answers || {});
      flags = saved.flags || {};
      tabs = Math.max(tabs, saved.tabs || 0);
    }
    exam = {
      server: ctx.server, code: ctx.code, test, name, cls, attemptId: r.attemptId, seed: r.seed, startedAt: r.startedAt,
      offset, deadline, answers, flags, tabs, dirty: true, saving: false, lastSaved: 0, submitting: false,
      key: attKey(ctx.server, ctx.code), warned5: false, warned1: false,
    };
    exam.order = buildOrder(test, r.seed);
    persist();
    renderExam();
    if (r.resumed) toast('Đã mở lại bài đang làm. Thời gian vẫn tính tiếp từ lúc bắt đầu.');
  }

  function persist() {
    if (!exam) return;
    LS.set(exam.key, {
      attemptId: exam.attemptId, name: exam.name, cls: exam.cls, answers: exam.answers, flags: exam.flags, tabs: exam.tabs,
      pendingSubmit: exam.submitting || false, startedAt: exam.startedAt,
    });
  }

  function renderExam() {
    show('v-exam');
    document.title = exam.test.title + ' – đang làm bài';
    $('exTitle').textContent = exam.test.title;
    $('exWho').textContent = exam.name + (exam.cls ? ' – ' + exam.cls : '');
    $('exQuestions').innerHTML = examHTML(exam.order, 'exam', exam);
    renderNav();
    typeset($('exQuestions'));
    tick();
    clearInterval(exam.timerI);
    exam.timerI = setInterval(tick, 500);
    clearInterval(exam.saveI);
    exam.saveI = setInterval(autoSave, 20000 + Math.random() * 10000);
    setSaveText();
  }

  function allQs() {
    const out = [];
    exam.order.forEach((s) => s.items.forEach((it) => { if (!it.group) out.push(it); }));
    return out;
  }
  function isAnswered(q) {
    const a = exam.answers[q.id];
    if (a == null) return false;
    if (q.type === 'tf') return Array.isArray(a) && q.options.every((_, i) => a[i] === true || a[i] === false);
    if (q.type === 'mcq') return a !== '' && a !== null;
    return String(a).trim() !== '';
  }
  function renderNav() {
    let h = '';
    exam.order.forEach((s) => {
      if (exam.order.length > 1) h += `<div class="secname">${esc(s.name || '')}</div>`;
      h += '<div class="grid">' + s.items.filter((it) => !it.group).map((it) =>
        `<a href="#q-${it.q.id}" data-id="${it.q.id}" class="${isAnswered(it.q) ? 'done' : ''}${exam.flags[it.q.id] ? ' flag' : ''}">${it.no}</a>`).join('') + '</div>';
    });
    $('exNavGrid').innerHTML = h;
    const qs = allQs();
    $('exProgress').textContent = qs.filter((it) => isAnswered(it.q)).length + '/' + qs.length;
  }
  $('exNavGrid').addEventListener('click', (e) => {
    const a = e.target.closest('a[data-id]');
    if (!a) return;
    e.preventDefault();
    const el = $('q-' + a.dataset.id);
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    $('exNav').classList.remove('show');
  });
  $('exNavBtn').onclick = () => $('exNav').classList.toggle('show');
  $('exNavClose').onclick = () => $('exNav').classList.remove('show');

  function changed(q) {
    exam.dirty = true;
    persist();
    renderNav();
    setSaveText();
    // lưu lên máy chủ sau vài giây (gộp nhiều thay đổi)
    clearTimeout(exam.debI);
    exam.debI = setTimeout(autoSave, 8000 + Math.random() * 6000);
  }

  $('exQuestions').addEventListener('click', (e) => {
    if (!exam || exam.submitting) return;
    const qEl = e.target.closest('.q');
    if (!qEl) return;
    const id = qEl.dataset.id;
    const it = allQs().find((x) => String(x.q.id) === id);
    if (!it) return;
    const q = it.q;
    if (e.target.closest('.flag-btn')) {
      exam.flags[id] = !exam.flags[id];
      e.target.closest('.flag-btn').classList.toggle('on', !!exam.flags[id]);
      persist(); renderNav();
      return;
    }
    if (q.type === 'mcq') {
      const o = e.target.closest('.opt');
      if (!o) return;
      e.preventDefault();
      const i = +o.dataset.i;
      exam.answers[id] = exam.answers[id] === i ? null : i; // bấm lại để bỏ chọn
      qsa('.opt', qEl).forEach((x) => x.classList.toggle('sel', +x.dataset.i === exam.answers[id]));
      changed(q);
    } else if (q.type === 'tf') {
      const b = e.target.closest('.tf-btns button');
      if (!b) return;
      const row = b.closest('.tf-row');
      const i = +row.dataset.i;
      const arr = Array.isArray(exam.answers[id]) ? exam.answers[id].slice() : q.options.map(() => null);
      const v = b.dataset.v === '1';
      arr[i] = arr[i] === v ? null : v;
      exam.answers[id] = arr;
      qsa('button', row).forEach((x) => x.classList.toggle('on', (x.dataset.v === '1') === arr[i] && arr[i] !== null));
      changed(q);
    }
  });
  $('exQuestions').addEventListener('input', (e) => {
    if (!exam || exam.submitting) return;
    const el = e.target.closest('.short-in, .essay-in');
    if (!el) return;
    exam.answers[el.dataset.id] = el.value;
    changed();
  });

  function now() { return Date.now() + (exam ? exam.offset : 0); }
  function tick() {
    if (!exam) return;
    const left = exam.deadline - now();
    const s = Math.max(0, Math.ceil(left / 1000));
    const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
    $('exTimer').textContent = (h ? h + ':' + pad(m) : pad(m)) + ':' + pad(sec);
    $('exTimer').classList.toggle('low', s <= 60);
    if (s <= 300 && !exam.warned5 && exam.test.settings.duration > 5) { exam.warned5 = true; toast('Còn 5 phút. Hãy kiểm tra lại bài!'); }
    if (s <= 60 && !exam.warned1) { exam.warned1 = true; toast('Còn 1 phút! Hết giờ bài sẽ tự nộp.', true, 6000); }
    if (left <= 0 && !exam.submitting) { toast('Hết giờ! Đang tự nộp bài…', true, 6000); submitExam(true); }
  }
  function setSaveText(err) {
    if (!exam) return;
    const el = $('exSave');
    if (err) el.textContent = '⚠ Chưa lưu được lên máy chủ (' + err + '). Bài vẫn được giữ trên máy này, cứ làm tiếp.';
    else if (exam.lastSaved && !exam.dirty) el.textContent = '✔ Đã lưu lên máy chủ lúc ' + new Date(exam.lastSaved).toLocaleTimeString('vi-VN');
    else el.textContent = exam.lastSaved ? 'Đã lưu trên máy, sẽ tự lưu lên máy chủ…' : 'Bài làm được tự động lưu.';
  }
  async function autoSave() {
    if (!exam || exam.saving || exam.submitting || !exam.dirty) return;
    exam.saving = true;
    exam.dirty = false;
    try {
      const r = await api(exam.server, 'save', { attemptId: exam.attemptId, answers: exam.answers, tabs: exam.tabs });
      if (r.done) { exam.dirty = false; }
      exam.lastSaved = Date.now();
      setSaveText();
    } catch (e) {
      exam.dirty = true;
      setSaveText(e.network ? 'mất mạng' : e.message);
    } finally { if (exam) exam.saving = false; }
  }

  // Ghi nhận rời khỏi trang
  let awayAt = 0;
  function goAway() { if (exam && !exam.submitting && !awayAt) awayAt = Date.now(); }
  function comeBack() {
    if (!awayAt || !exam) { awayAt = 0; return; }
    const dt = Date.now() - awayAt;
    awayAt = 0;
    if (dt < 1500 || exam.submitting) return;
    exam.tabs++;
    exam.dirty = true;
    persist();
    if (exam.test.settings.antiCheat) toast(`⚠ Em vừa rời khỏi trang làm bài (lần ${exam.tabs}). Giáo viên sẽ thấy số lần này.`, true, 5000);
  }
  document.addEventListener('visibilitychange', () => (document.hidden ? goAway() : comeBack()));
  window.addEventListener('blur', goAway);
  window.addEventListener('focus', comeBack);
  window.addEventListener('beforeunload', (e) => {
    if (exam && !exam.done) { persist(); e.preventDefault(); e.returnValue = ''; }
  });

  async function askSubmit() {
    if (!exam || exam.submitting) return;
    const qs = allQs();
    const empty = qs.filter((it) => !isAnswered(it.q));
    const fl = qs.filter((it) => exam.flags[it.q.id]);
    let html = '<h2>Nộp bài?</h2>';
    if (empty.length) html += `<div class="alert warn">Em còn <b>${empty.length}</b> câu chưa làm xong: ${empty.slice(0, 30).map((it) => it.no).join(', ')}${empty.length > 30 ? '…' : ''}.</div>`;
    if (fl.length) html += `<div class="alert warn">Có ${fl.length} câu đang đánh dấu xem lại.</div>`;
    html += '<p>Sau khi nộp sẽ không sửa được nữa.</p>';
    if (await confirmBox(html, 'Nộp bài')) submitExam(false);
  }
  $('exSubmitBtn').onclick = askSubmit;
  $('exSubmitBtn2').onclick = () => { $('exNav').classList.remove('show'); askSubmit(); };

  async function submitExam(auto) {
    if (!exam || exam.submitting) return;
    exam.submitting = true;
    clearInterval(exam.saveI); clearTimeout(exam.debI);
    persist();
    $('modal').dataset.lock = '1';
    modal(`<h2>${auto ? 'Hết giờ – ' : ''}Đang nộp bài…</h2><p id="subMsg">Em đừng tắt trang nhé.</p>`);
    $('modalX').hidden = true;
    const ex = exam;
    let r;
    for (let i = 1; ; i++) {
      try {
        r = await api(ex.server, 'submit', { attemptId: ex.attemptId, answers: ex.answers, tabs: ex.tabs });
        break;
      } catch (e) {
        if (!e.retry) {
          $('subMsg').innerHTML = `<span class="alert error" style="display:block">${esc(e.message)}</span>`;
          $('modalX').hidden = false; delete $('modal').dataset.lock;
          ex.submitting = false; persist();
          return;
        }
        const wait = Math.min(20000, 1500 * Math.pow(1.6, i)) * (0.6 + Math.random() * 0.8);
        if ($('subMsg')) $('subMsg').textContent = `${e.network ? 'Mất kết nối' : 'Máy chủ đang bận'} — tự thử lại sau ${Math.round(wait / 1000)} giây (lần ${i}). Bài làm vẫn được giữ trên máy, em đừng tắt trang.`;
        await sleep(wait);
      }
    }
    clearInterval(ex.timerI);
    ex.done = true;
    LS.del(ex.key);
    const keep = { test: ex.test, order: ex.order, result: r, answers: ex.answers };
    LS.set('kt_res_' + hashStr(ex.server) + '_' + ex.code, keep);
    exam = null;
    delete $('modal').dataset.lock; $('modalX').hidden = false;
    closeModal();
    showResult(keep.test, keep.order, r, keep.answers);
  }

  async function resumePendingSubmit(server, code, saved, test) {
    show('v-join');
    $('joinLoading').hidden = false; $('joinBody').hidden = true; $('joinError').hidden = true;
    for (let i = 1; ; i++) {
      $('joinLoading').textContent = `Đang nộp lại bài làm của em${i > 1 ? ` (lần ${i})` : ''}…`;
      try {
        const r = await api(server, 'submit', { attemptId: saved.attemptId, answers: saved.answers, tabs: saved.tabs });
        LS.del(attKey(server, code));
        const order = test ? buildOrder(test, null) : null;
        if (test) LS.set('kt_res_' + hashStr(server) + '_' + code, { test, order, result: r, answers: saved.answers });
        return showResult(test, order, r, saved.answers);
      } catch (e) {
        if (!e.retry) { $('joinLoading').hidden = true; $('joinError').hidden = false; $('joinError').textContent = e.message; LS.del(attKey(server, code)); return; }
        await sleep(Math.min(20000, 1500 * Math.pow(1.6, i)));
      }
    }
  }

  function showResult(test, order, r, answers) {
    show('v-result');
    document.body.classList.remove('examining');
    let h = '<div style="font-size:2.4rem">🎉</div><h1>Em đã nộp bài thành công!</h1>';
    h += `<p class="muted">${esc(r.name || '')}${r.cls ? ' – Lớp ' + esc(r.cls) : ''}${test ? '<br>' + esc(test.title) : ''}<br>Nộp lúc ${fmtDate(r.submittedAt)}</p>`;
    if (r.score != null) {
      h += `<div class="bigscore">${fmtNum(r.score)}<small> / ${fmtNum(r.outOf)}</small></div>`;
      h += `<p>Đúng ${r.correct}/${r.total} câu${r.pending ? ` · <b>${r.pending}</b> câu tự luận chờ giáo viên chấm (điểm sẽ thay đổi)` : ''}</p>`;
    } else h += '<p>Giáo viên sẽ thông báo điểm sau.</p>';
    if (r.late) h += '<p class="alert warn">Bài nộp sau khi đã hết giờ.</p>';
    $('resCard').innerHTML = h;
    $('resDetail').innerHTML = '';
    if (r.detail && test && order) {
      const det = {};
      r.detail.forEach((d) => (det[d.id] = d));
      $('resDetail').innerHTML = '<h2>Xem lại bài làm</h2><div class="questions">' + examHTML(order, 'review', { detail: det }) + '</div>';
      typeset($('resDetail'));
    }
  }

  // ======================= GIÁO VIÊN =======================
  let T = LS.get('kt_teacher', null); // { server, pw }
  function teacherApi(action, data) { return apiRetry(T.server, action, Object.assign({ password: T.pw }, data || {}), { tries: 3 }); }

  function teacherRoute(h) {
    if (!T || !T.server) return showSetup();
    const parts = h.split('/');
    if (parts[1] === 'kq' && parts[2]) return openResults(parts[2]);
    if (parts[1] === 'sua' && parts[2]) return openEdit(parts[2]);
    if (parts[1] === 'moi') return openEdit(null);
    return openList();
  }

  function showSetup(msg) {
    show('v-setup');
    if (T && T.server && T.server !== 'demo') $('setupUrl').value = T.server;
    $('setupMsg').hidden = !msg;
    if (msg) { $('setupMsg').className = 'alert error'; $('setupMsg').textContent = msg; }
  }
  $('copyServer').onclick = async () => {
    try {
      const txt = await (await fetch('server.js', { cache: 'no-cache' })).text();
      if (await copyText(txt)) toast('Đã sao chép mã máy chủ. Hãy dán vào Apps Script.');
      else throw new Error();
    } catch (e) { window.open('server.js', '_blank'); toast('Không sao chép tự động được — hãy chọn hết (Ctrl+A) trong trang vừa mở và sao chép.', true, 6000); }
  };
  $('setupForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const server = normServer($('setupUrl').value);
    const pw = $('setupPw').value;
    const msg = $('setupMsg');
    msg.hidden = false; msg.className = 'alert'; msg.textContent = 'Đang kết nối…';
    if (!server || server === 'demo') { msg.className = 'alert error'; msg.textContent = 'URL không đúng. URL đúng có dạng https://script.google.com/macros/s/…/exec'; return; }
    try {
      const p = await api(server, 'ping', {});
      if (p.needPassword) {
        // Lần đầu kết nối: mật khẩu vừa gõ trở thành mật khẩu giáo viên
        if (pw.length < 4) throw new ApiError('Lần đầu kết nối: hãy gõ mật khẩu giáo viên muốn dùng (ít nhất 4 ký tự).');
        if (!(await confirmBox(`<p>Máy chủ chưa có mật khẩu. Đặt mật khẩu giáo viên là mật khẩu vừa gõ?</p><p class="muted small">Hãy ghi nhớ mật khẩu này. Quên mật khẩu: trong Apps Script chọn hàm <b>xoaMatKhau</b> → Chạy.</p>`, 'Đặt mật khẩu'))) { msg.hidden = true; return; }
        await api(server, 'setPassword', { newPassword: pw });
      }
      await api(server, 'login', { password: pw });
      T = { server, pw };
      LS.set('kt_teacher', T);
      msg.className = 'alert ok'; msg.textContent = 'Kết nối thành công!';
      setTimeout(() => { location.hash = '#gv'; teacherRoute('#gv'); }, 400);
    } catch (err) {
      msg.className = 'alert error'; msg.textContent = err.message;
    }
  });
  $('setupDemo').onclick = () => {
    T = { server: 'demo', pw: '' };
    LS.set('kt_teacher', T);
    location.hash = '#gv';
    teacherRoute('#gv');
  };

  function testLink(code) {
    const base = location.href.replace(/[?#].*$/, '').replace(/index\.html$/, '');
    const fixed = CFG.server && normServer(CFG.server) === T.server;
    return base + '?de=' + code + (fixed ? '' : '&sv=' + encodeURIComponent(serverParam(T.server)));
  }

  async function changePassword() {
    const p = confirmBox(`<h2>Đổi mật khẩu giáo viên</h2>
      <label>Mật khẩu hiện tại <input type="password" id="cpOld" autocomplete="current-password"></label>
      <label>Mật khẩu mới (ít nhất 4 ký tự) <input type="password" id="cpNew" autocomplete="new-password"></label>
      <label>Gõ lại mật khẩu mới <input type="password" id="cpNew2" autocomplete="new-password"></label>`, 'Đổi mật khẩu');
    const v = {};
    ['cpOld', 'cpNew', 'cpNew2'].forEach((id) => { const el = $(id); if (el) el.oninput = () => (v[id] = el.value); });
    if ($('cpOld')) $('cpOld').focus();
    if (!(await p)) return;
    const oldPw = v.cpOld || '', np = v.cpNew || '';
    if (np.length < 4) return toast('Mật khẩu mới cần ít nhất 4 ký tự.', true);
    if (np !== (v.cpNew2 || '')) return toast('Hai lần gõ mật khẩu mới không giống nhau.', true);
    try {
      await api(T.server, 'setPassword', { password: oldPw, newPassword: np });
      T.pw = np; LS.set('kt_teacher', T);
      toast('Đã đổi mật khẩu.');
    } catch (e) { toast(e.message, true, 6000); }
  }

  async function openList() {
    show('v-list');
    $('serverInfo').innerHTML = T.server === 'demo'
      ? '🧪 Đang ở <b>chế độ dùng thử</b> (dữ liệu chỉ nằm trong trình duyệt này, học sinh ở máy khác không vào được). <a href="#" id="toSetup">Kết nối máy chủ thật</a>'
      : `Máy chủ: Google Apps Script của thầy/cô · <a href="#" id="changePw">Đổi mật khẩu</a> · <a href="#" id="toSetup">Đổi máy chủ / đăng xuất</a>`;
    $('toSetup').onclick = (e) => { e.preventDefault(); showSetup(); };
    if ($('changePw')) $('changePw').onclick = (e) => { e.preventDefault(); changePassword(); };
    $('testList').innerHTML = '<p class="muted">Đang tải…</p>';
    try {
      const r = await teacherApi('listTests');
      renderList(r.tests);
    } catch (e) {
      if (/mật khẩu/i.test(e.message)) return showSetup(e.message);
      $('testList').innerHTML = `<div class="alert error">${esc(e.message)}</div>`;
    }
  }
  function renderList(tests) {
    if (!tests.length) {
      $('testList').innerHTML = '<div class="empty">Chưa có bài kiểm tra nào.<br><br><button class="btn primary" type="button" id="newTest2">＋ Tạo bài kiểm tra đầu tiên</button></div>';
      $('newTest2').onclick = () => (location.hash = '#gv/moi');
      return;
    }
    $('testList').innerHTML = tests.map((t) => `<div class="titem" data-code="${t.code}">
      <div><h3>${esc(t.title)}</h3><div class="meta">
        <span class="pill ${t.open ? 'open' : 'closed'}">${t.open ? 'Đang mở' : 'Đã đóng'}</span>
        <span>Mã: <b>${t.code}</b></span><span>${t.count} câu · ${t.settings.duration} phút</span>
        <span>✅ ${t.submitted} bài nộp${t.doing ? ` · ✍ ${t.doing} đang làm` : ''}</span><span>Tạo ${fmtDate(t.createdAt)}</span></div></div>
      <div class="acts">
        <button class="btn primary sm" data-a="kq" type="button">Kết quả</button>
        <button class="btn ghost sm" data-a="link" type="button">Link & QR</button>
        <button class="btn ghost sm" data-a="sua" type="button">Sửa</button>
        <button class="btn ghost sm" data-a="open" type="button">${t.open ? 'Đóng bài' : 'Mở bài'}</button>
        <button class="btn danger sm" data-a="xoa" type="button">Xóa</button>
      </div></div>`).join('');
    $('testList').onclick = async (e) => {
      const b = e.target.closest('button[data-a]');
      if (!b) return;
      const item = b.closest('.titem');
      const code = item.dataset.code;
      const t = tests.find((x) => x.code === code);
      const a = b.dataset.a;
      if (a === 'kq') location.hash = '#gv/kq/' + code;
      else if (a === 'sua') location.hash = '#gv/sua/' + code;
      else if (a === 'link') shareBox(t);
      else if (a === 'open') {
        b.disabled = true;
        try { await teacherApi('setOpen', { code, open: !t.open }); openList(); } catch (err) { toast(err.message, true); b.disabled = false; }
      } else if (a === 'xoa') {
        if (!(await confirmBox(`<h2>Xóa bài kiểm tra?</h2><p>Xóa <b>${esc(t.title)}</b> cùng <b>${t.submitted}</b> bài làm của học sinh. Không thể khôi phục.</p>`, 'Xóa hẳn', true))) return;
        try { await teacherApi('deleteTest', { code }); toast('Đã xóa.'); openList(); } catch (err) { toast(err.message, true); }
      }
    };
  }
  $('newTest').onclick = () => (location.hash = '#gv/moi');

  function shareBox(t) {
    const link = testLink(t.code);
    let qrImg = '';
    try {
      const qr = window.qrcode(0, 'M');
      qr.addData(link);
      qr.make();
      qrImg = qr.createDataURL(8, 2);
    } catch (e) { /* link quá dài */ }
    const body = modal(`<div class="share"><h2>${esc(t.title)}</h2>
      ${T.server === 'demo' ? '<div class="alert warn">Chế độ dùng thử: link chỉ mở được trên trình duyệt này.</div>' : ''}
      ${!t.open ? '<div class="alert warn">Bài đang <b>đóng</b> — học sinh chưa vào được. Hãy bấm “Mở bài”.</div>' : ''}
      <p class="muted">Học sinh quét mã QR hoặc mở link dưới đây:</p>
      ${qrImg ? `<div class="qr"><img src="${qrImg}" alt="Mã QR"></div>` : ''}
      <div class="copyrow"><input readonly value="${esc(link)}" id="shareLink"><button class="btn primary sm" type="button" id="shareCopy">Sao chép</button></div>
      <p>Mã bài: <span class="code">${t.code}</span></p>
      <div class="modal-actions" style="justify-content:center">
        ${qrImg ? `<a class="btn ghost sm" download="QR-${t.code}.gif" href="${qrImg}">Tải ảnh QR</a>` : ''}
        <a class="btn ghost sm" href="${esc(link)}" target="_blank" rel="noopener">Mở thử</a>
        <button class="btn ghost sm" type="button" id="shareBig">Chiếu lên màn hình</button>
      </div></div>`);
    body.querySelector('#shareCopy').onclick = async () => { if (await copyText(link)) toast('Đã sao chép link. Dán vào Zalo/Messenger cho học sinh.'); };
    body.querySelector('#shareLink').onclick = (e) => e.target.select();
    const big = body.querySelector('#shareBig');
    big.onclick = () => {
      const w = window.open('', '_blank');
      if (!w) return;
      w.document.write(`<!DOCTYPE html><meta charset="utf-8"><title>${esc(t.title)}</title><body style="font-family:Segoe UI,Arial;text-align:center;margin:20px">
        <h1 style="font-size:2.4rem;margin:10px">${esc(t.title)}</h1>${qrImg ? `<img src="${qrImg}" style="width:min(70vh,90vw);image-rendering:pixelated">` : ''}
        <p style="font-size:1.6rem">Mã bài: <b style="letter-spacing:.15em">${t.code}</b></p><p style="font-size:1.1rem;word-break:break-all">${esc(link)}</p></body>`);
      w.document.close();
    };
  }

  // ---------- Soạn đề ----------
  let edit = null; // { code, parsed, source }
  const SAMPLE = `[PHẦN I] Trắc nghiệm nhiều phương án lựa chọn. Mỗi câu chỉ chọn một phương án.
Câu 1. Thủ đô của Việt Nam là
A. Thành phố Hồ Chí Minh
*B. Hà Nội
C. Đà Nẵng
D. Huế
Câu 2. Nghiệm của phương trình $2x - 6 = 0$ là
A. $x = -3$   B. $x = 2$   *C. $x = 3$   D. $x = 6$
Câu 3. Đơn vị đo lượng thông tin nhỏ nhất là
*A. Bit
B. Byte
C. KB
D. MB
Câu 4. Chọn phương án đúng.
A. $\\sqrt{4} = \\pm 2$
B. $2^3 = 6$
C. $(-1)^2 = -1$
D. Cả A, B, C đều sai
Đáp án: D

[PHẦN II] Trắc nghiệm đúng sai. Trong mỗi ý a), b), c), d) chọn Đúng hoặc Sai.
Câu 1. Cho hàm số $y = x^2 - 4x + 3$.
a) Đồ thị hàm số đi qua điểm $(1; 0)$. (Đ)
b) Hàm số đạt giá trị nhỏ nhất bằng $-1$. (Đ)
c) Trục đối xứng của đồ thị là $x = -2$. (S)
d) Hàm số đồng biến trên khoảng $(0; 2)$. (S)

[PHẦN III] Trả lời ngắn.
Câu 1. Tính $1,5 + 2,25$.
Đáp án: 3,75
Câu 2. Có bao nhiêu số tự nhiên có 2 chữ số?
Đáp án: 90

[TỰ LUẬN]
Câu 1. Em hãy nêu một việc làm cụ thể để tiết kiệm điện ở trường học.`;

  function fillForm(t) {
    const s = KTc.normSettings(JSON.parse(JSON.stringify((t && t.settings) || {})));
    $('fTitle').value = (t && t.title) || '';
    $('fNote').value = (t && t.note) || '';
    $('fDuration').value = s.duration;
    $('fAttempts').value = s.maxAttempts;
    $('fRequireClass').checked = s.requireClass;
    $('fOpenAt').value = toLocalInput(s.openAt);
    $('fCloseAt').value = toLocalInput(s.closeAt);
    $('fShuffleQ').checked = s.shuffleQ;
    $('fShuffleOpt').checked = s.shuffleOpt;
    $('fShowScore').checked = s.showScore;
    $('fShowAnswers').checked = s.showAnswers;
    $('fAntiCheat').checked = s.antiCheat;
    $('pMcq').value = s.points.mcq; $('pTf').value = s.points.tf; $('pShort').value = s.points.short; $('pEssay').value = s.points.essay;
    $('fScale10').checked = s.scale10;
    $('fSource').value = (t && t.source) || '';
  }
  function readSettings() {
    return KTc.normSettings({
      duration: $('fDuration').value, maxAttempts: $('fAttempts').value, requireClass: $('fRequireClass').checked,
      openAt: fromLocalInput($('fOpenAt').value), closeAt: fromLocalInput($('fCloseAt').value),
      shuffleQ: $('fShuffleQ').checked, shuffleOpt: $('fShuffleOpt').checked, showScore: $('fShowScore').checked,
      showAnswers: $('fShowAnswers').checked, antiCheat: $('fAntiCheat').checked, scale10: $('fScale10').checked,
      points: { mcq: num($('pMcq').value, 0.25), tf: num($('pTf').value, 1), short: num($('pShort').value, 0.25), essay: num($('pEssay').value, 1) },
    });
  }

  async function openEdit(code) {
    show('v-edit');
    edit = { code: code || null };
    $('editHead').textContent = code ? 'Sửa bài kiểm tra ' + code : 'Tạo bài kiểm tra';
    if (code) {
      fillForm(null);
      $('pvBody').innerHTML = '<p class="muted">Đang tải…</p>';
      try {
        const r = await teacherApi('getFullTest', { code });
        fillForm(r.test);
      } catch (e) { toast(e.message, true); }
    } else {
      const draft = LS.get('kt_draft', null);
      fillForm(draft);
    }
    preview();
  }

  let pvT = 0;
  function preview() {
    const src = $('fSource').value;
    const parsed = X.parseExam(src);
    edit.parsed = parsed;
    const t = { sections: parsed.sections, settings: readSettings() };
    const n = KTc.questionCount(t);
    const cnt = { mcq: 0, tf: 0, short: 0, essay: 0 };
    KTc.eachQuestion(t, (q) => cnt[q.type]++);
    $('pvCount').textContent = n ? `(${n} câu: ${Object.keys(cnt).filter((k) => cnt[k]).map((k) => cnt[k] + ' ' + TYPE_NAME[k].toLowerCase()).join(', ')})` : '';
    const P = t.settings.points;
    const raw = cnt.mcq * P.mcq + cnt.tf * P.tf + cnt.short * P.short + cnt.essay * P.essay;
    $('ptsSummary').textContent = `tổng ${fmtNum(raw)} điểm${t.settings.scale10 && n ? ' → quy về thang 10' : ''}`;
    const msgs = [];
    parsed.errors.forEach((m) => msgs.push(`<li>${esc(m)}</li>`));
    parsed.warnings.forEach((m) => msgs.push(`<li>${esc(m)}</li>`));
    $('pvWarn').innerHTML = msgs.length ? `<div class="alert ${parsed.errors.length ? 'error' : 'warn'}"><b>Cần xem lại:</b><ul>${msgs.slice(0, 30).join('')}</ul></div>` : '';
    if (!n) {
      $('pvBody').innerHTML = '<p class="muted">Chưa có câu hỏi. Dán đề vào ô bên trái, mở file Word hoặc bấm “Đề mẫu”.</p>';
      return;
    }
    $('pvBody').innerHTML = examHTML(buildOrder(t, null), 'preview');
    typeset($('pvBody'));
    if (!edit.code) LS.set('kt_draft', { title: $('fTitle').value, note: $('fNote').value, settings: t.settings, source: src.length < 400000 ? src : '' });
  }
  ['fSource', 'fTitle', 'fNote'].forEach((id) => $(id).addEventListener('input', () => { clearTimeout(pvT); pvT = setTimeout(preview, 400); }));
  qsa('#v-edit input[type=number], #v-edit input[type=checkbox], #v-edit input[type=datetime-local]').forEach((el) => el.addEventListener('change', () => { clearTimeout(pvT); pvT = setTimeout(preview, 200); }));
  $('fSample').onclick = async () => {
    if ($('fSource').value.trim() && !(await confirmBox('<p>Thay nội dung hiện tại bằng đề mẫu?</p>', 'Thay'))) return;
    $('fSource').value = SAMPLE;
    if (!$('fTitle').value) $('fTitle').value = 'Bài kiểm tra mẫu';
    $('fDuration').value = 15;
    preview();
  };
  $('fDocx').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    e.target.value = '';
    if (!f) return;
    toast('Đang đọc file Word…');
    try {
      const r = await window.XaoDeDocx.docxToSource(await f.arrayBuffer());
      if ($('fSource').value.trim() && !(await confirmBox('<p>Thay nội dung hiện tại bằng nội dung file Word?</p>', 'Thay'))) return;
      $('fSource').value = r.text;
      if (!$('fTitle').value.trim()) {
        const m = r.meta || {};
        $('fTitle').value = [m.examName, m.subjectText ? 'Môn ' + m.subjectText : ''].filter(Boolean).join(' – ') || f.name.replace(/\.docx$/i, '');
      }
      if (r.meta && r.meta.time) $('fDuration').value = r.meta.time;
      preview();
      if (r.warnings && r.warnings.length) toast(r.warnings[0], false, 6000); else toast('Đã đọc xong file Word. Hãy xem lại phần Xem trước.');
    } catch (err) { toast('Không đọc được file: ' + err.message, true, 6000); }
  });

  // ---- Mở đề từ file PDF: câu hỏi được cắt thành ảnh (giữ công thức, hình), ảnh nén JPEG để nhẹ khi lưu ----
  function shrinkImages(text, maxW, q) {
    const re = /!\[([^\]]*)\]\((data:image\/png;base64,[A-Za-z0-9+/=]+)\)/g;
    const found = []; let m;
    while ((m = re.exec(text))) found.push({ full: m[0], alt: m[1], src: m[2] });
    return Promise.all(found.map((f) => new Promise((res) => {
      const img = new Image();
      img.onload = () => {
        const k = Math.min(1, maxW / img.width);
        const c = document.createElement('canvas');
        c.width = Math.max(1, Math.round(img.width * k)); c.height = Math.max(1, Math.round(img.height * k));
        const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height);
        res([f.full, '![' + f.alt + '](' + c.toDataURL('image/jpeg', q) + ')']);
      };
      img.onerror = () => res([f.full, f.full]);
      img.src = f.src;
    }))).then((pairs) => { let t = text; pairs.forEach((p) => { t = t.split(p[0]).join(p[1]); }); return t; });
  }
  $('fPdf').addEventListener('change', async (e) => {
    const f = e.target.files[0];
    e.target.value = '';
    if (!f) return;
    if ($('fSource').value.trim() && !(await confirmBox('<p>Thay nội dung hiện tại bằng nội dung file PDF?</p>', 'Thay'))) return;
    toast('Đang đọc file PDF…', false, 60000);
    try {
      const r = await window.XaoDePdf.pdfToSource(await f.arrayBuffer(), {
        base: '../xao-de/vendor/pdfjs/',
        onProgress: (m) => toast(m, false, 60000),
      });
      const text = await shrinkImages(r.text, 900, 0.72);
      $('fSource').value = text;
      if (!$('fTitle').value.trim()) {
        const m = r.meta || {};
        $('fTitle').value = [m.examName, m.subjectText ? 'Môn ' + m.subjectText : ''].filter(Boolean).join(' – ') || f.name.replace(/\.pdf$/i, '');
      }
      if (r.meta && r.meta.time) $('fDuration').value = r.meta.time;
      preview();
      if (r.warnings && r.warnings.length) toast(r.warnings[0], false, 7000); else toast('Đã đọc xong file PDF. Hãy xem lại phần Xem trước và đáp án.');
    } catch (err) { toast('Không đọc được file PDF: ' + err.message, true, 7000); }
  });

  function collectTest() {
    preview();
    return {
      code: edit.code || undefined,
      title: $('fTitle').value.trim() || 'Bài kiểm tra',
      note: $('fNote').value.trim(),
      settings: readSettings(),
      sections: edit.parsed.sections,
      source: $('fSource').value,
    };
  }
  $('editSave').onclick = async () => {
    const t = collectTest();
    const n = KTc.questionCount(t);
    if (!n) return toast('Đề chưa có câu hỏi nào.', true);
    if (!$('fTitle').value.trim()) { $('fTitle').focus(); return toast('Hãy đặt tên bài kiểm tra.', true); }
    if (edit.parsed.errors.length && !(await confirmBox('<h2>Đề còn lỗi</h2><p>Phần xem trước đang báo lỗi đáp án. Vẫn lưu?</p>', 'Vẫn lưu'))) return;
    if (edit.code && !(await confirmBox('<p>Lưu thay đổi? Học sinh <b>đã nộp</b> giữ nguyên điểm cũ; học sinh đang làm sẽ được chấm theo đề mới.</p>', 'Lưu'))) return;
    $('editSave').disabled = true;
    try {
      const r = await teacherApi('saveTest', { test: t });
      if (!edit.code) LS.del('kt_draft');
      edit.code = r.code;
      if (r.missing && r.missing.length) toast(`Lưu xong. Lưu ý: ${r.missing.length} câu chưa có đáp án (câu ${r.missing.slice(0, 10).join(', ')}).`, true, 7000);
      else toast('Đã lưu!');
      location.hash = '#gv/kq/' + r.code;
      setTimeout(() => shareBox({ code: r.code, title: t.title, open: true }), 300);
    } catch (e) { toast(e.message, true, 6000); } finally { $('editSave').disabled = false; }
  };
  $('editTry').onclick = () => {
    const t = collectTest();
    if (!KTc.questionCount(t)) return toast('Đề chưa có câu hỏi nào.', true);
    t.code = 'THU' + (LS.get('kt_try_n', 100) % 900 + 100);
    LS.set('kt_try_n', LS.get('kt_try_n', 100) + 1);
    t.open = true;
    t.settings.maxAttempts = 100;
    t.settings.openAt = 0; t.settings.closeAt = 0;
    try {
      LocalStore.deleteTest(t.code);
      t.settings = KTc.normSettings(t.settings);
      t.createdAt = t.updatedAt = Date.now();
      LocalStore.saveTest(t);
      const base = location.href.replace(/[?#].*$/, '').replace(/index\.html$/, '');
      window.open(base + '?de=' + t.code + '&sv=demo', '_blank');
    } catch (e) { toast(e.message, true); }
  };

  // ---------- Kết quả ----------
  let RS = null; // { code, test, attempts, sort }
  let autoI = 0;
  function stopAuto() { clearInterval(autoI); autoI = 0; }
  async function openResults(code) {
    show('v-results');
    RS = { code, sort: RS && RS.code === code ? RS.sort : { k: 'cls', dir: 1 } };
    $('rsTitle').textContent = 'Đang tải…';
    $('rsStats').innerHTML = ''; $('rsTable').innerHTML = ''; $('rsItems').innerHTML = ''; $('rsOpenBar').innerHTML = '';
    await loadResults();
    stopAuto();
    autoI = setInterval(() => { if ($('rsAuto').checked && !document.hidden && $('modal').hidden) loadResults(true); }, 15000);
  }
  async function loadResults(quiet) {
    if (!RS) return;
    try {
      const r = await teacherApi('getResults', { code: RS.code });
      if (!RS || RS.code !== r.test.code) return;
      RS.test = r.test; RS.attempts = r.attempts; RS.serverNow = r.serverNow;
      renderResults();
    } catch (e) { if (!quiet) { $('rsTitle').textContent = 'Lỗi'; $('rsTable').innerHTML = `<div class="alert error">${esc(e.message)}</div>`; } }
  }
  $('rsRefresh').onclick = () => loadResults();
  $('rsShare').onclick = () => RS && RS.test && shareBox(RS.test);
  $('rsEdit').onclick = () => RS && (location.hash = '#gv/sua/' + RS.code);
  qsa('.tab').forEach((b) => (b.onclick = () => {
    qsa('.tab').forEach((x) => x.classList.toggle('active', x === b));
    ['rsTable', 'rsItems'].forEach((id) => ($(id).hidden = id !== b.dataset.tab));
    if (b.dataset.tab === 'rsItems') typeset($('rsItems'));
  }));

  function givenName(n) { const p = String(n || '').trim().split(/\s+/); return p[p.length - 1] || ''; }
  const coll = new Intl.Collator('vi');
  function sortAtts(list) {
    const { k, dir } = RS.sort;
    const val = (a) => k === 'name' ? givenName(a.name) + ' ' + a.name : k === 'cls' ? (a.cls || '') : k === 'score' ? (a.score == null ? -1 : a.score)
      : k === 'time' ? (a.submittedAt ? a.submittedAt - a.startedAt : 1e12) : k === 'tabs' ? (a.tabs || 0) : k === 'at' ? (a.submittedAt || a.startedAt) : 0;
    return list.slice().sort((a, b) => {
      const va = val(a), vb = val(b);
      let c = typeof va === 'number' ? va - vb : coll.compare(va, vb);
      if (!c && k === 'cls') c = coll.compare(givenName(a.name) + ' ' + a.name, givenName(b.name) + ' ' + b.name);
      return c * dir;
    });
  }
  function origLabels(test) {
    const map = {};
    const multi = test.sections.length > 1;
    let cont = 0;
    test.sections.forEach((s, si) => {
      let no = 0;
      s.units.forEach((u) => (u.kind === 'group' ? u.questions : [u.question]).forEach((q) => {
        no++; cont++;
        map[q.id] = { label: multi ? `${secName(s, si, 2).replace(/^Phần\s*/i, 'P.')} – Câu ${no}` : `Câu ${cont}`, q, sec: s };
      }));
    });
    return map;
  }

  function renderResults() {
    const t = RS.test, atts = RS.attempts;
    $('rsTitle').textContent = t.title;
    const ob = $('rsOpenBar');
    ob.className = 'openbar ' + (t.open ? 'open' : 'closed');
    ob.innerHTML = `<b>${t.open ? '🟢 Đang mở' : '🔴 Đã đóng'}</b><span>Mã bài <b>${t.code}</b> · ${KTc.questionCount(t)} câu · ${t.settings.duration} phút` +
      `${t.settings.closeAt ? ' · đóng lúc ' + fmtDate(t.settings.closeAt) : ''}</span><span class="spacer"></span>` +
      `<button class="btn ${t.open ? 'danger' : 'primary'} sm" type="button" id="rsToggle">${t.open ? 'Đóng bài (không cho vào làm nữa)' : 'Mở bài'}</button>`;
    $('rsToggle').onclick = async () => {
      try { await teacherApi('setOpen', { code: t.code, open: !t.open }); loadResults(); } catch (e) { toast(e.message, true); }
    };
    const done = atts.filter((a) => a.status === 'done');
    const doing = atts.filter((a) => a.status === 'doing');
    const sc = done.map((a) => a.score);
    const outOf = done.length ? done[0].outOf : (t.settings.scale10 ? 10 : 0);
    const avg = sc.length ? sc.reduce((x, y) => x + y, 0) / sc.length : 0;
    const pass = sc.filter((x) => x >= outOf / 2).length;
    let st = [
      [done.length, 'Đã nộp'], [doing.length, 'Đang làm'], [sc.length ? fmtNum(avg) : '–', 'Điểm trung bình'],
      [sc.length ? fmtNum(Math.max(...sc)) : '–', 'Cao nhất'], [sc.length ? fmtNum(Math.min(...sc)) : '–', 'Thấp nhất'],
      [sc.length ? Math.round(pass * 100 / sc.length) + '%' : '–', `Từ ${fmtNum(outOf / 2)} điểm trở lên`],
    ].map(([v, l]) => `<div class="stat"><b>${v}</b><span>${l}</span></div>`).join('');
    if (sc.length && outOf) {
      const B = 10, bins = new Array(B).fill(0);
      sc.forEach((x) => bins[Math.min(B - 1, Math.floor((x / outOf) * B))]++);
      const mx = Math.max(...bins);
      st += `<div class="hist"><span class="small muted">Phổ điểm</span><div class="bars">${bins.map((b) => `<div class="bar">${b || ''}<i style="height:${(b / mx) * 70}px"></i></div>`).join('')}</div>` +
        `<div class="labels">${bins.map((_, i) => `<span>${fmtNum((i * outOf) / B)}–${fmtNum(((i + 1) * outOf) / B)}</span>`).join('')}</div></div>`;
    }
    $('rsStats').innerHTML = st;

    const cols = [['stt', '#'], ['name', 'Họ và tên'], ['cls', 'Lớp'], ['score', 'Điểm'], ['ok', 'Đúng'], ['time', 'Thời gian làm'], ['tabs', 'Rời trang'], ['at', 'Nộp lúc'], ['note', 'Ghi chú'], ['act', '']];
    const sorted = sortAtts(atts);
    const nowS = RS.serverNow || Date.now();
    let h = '<div class="tablewrap"><table class="res"><thead><tr>' + cols.map(([k, l]) =>
      `<th data-k="${k}" class="${['score', 'tabs', 'ok'].includes(k) ? 'num' : ''}">${l}${RS.sort.k === k ? (RS.sort.dir > 0 ? ' ▲' : ' ▼') : ''}</th>`).join('') + '</tr></thead><tbody>';
    if (!sorted.length) h += `<tr><td colspan="${cols.length}" class="muted center" style="padding:30px">Chưa có học sinh nào vào làm. Bấm <b>🔗 Link & QR</b> để gửi bài cho học sinh.</td></tr>`;
    sorted.forEach((a, i) => {
      const notes = [];
      if (a.late) notes.push('Nộp trễ');
      if (a.autoClosed) notes.push('Hết giờ, tự thu');
      if (a.pending) notes.push(`<span class="warnc">${a.pending} câu TL chưa chấm</span>`);
      if (a.devices > 1) notes.push(`<span class="warnc">Đổi máy ${a.devices - 1} lần</span>`);
      if (a.attemptNo > 1) notes.push('Lượt ' + a.attemptNo);
      const okN = (a.detail || []).filter((d) => d.ok).length;
      if (a.status === 'doing') {
        const left = a.startedAt + t.settings.duration * 60000 - nowS;
        notes.unshift(`Đang làm${left > 0 ? ' · còn ' + Math.ceil(left / 60000) + ' ph' : ''}`);
      }
      h += `<tr class="${a.status}" data-id="${a.id}"><td>${i + 1}</td><td>${esc(a.name)}</td><td>${esc(a.cls)}</td>` +
        `<td class="num"><b>${a.status === 'done' ? fmtNum(a.score) : ''}</b></td><td class="num">${a.status === 'done' ? okN + '/' + (a.detail || []).length : ''}</td>` +
        `<td>${a.submittedAt ? fmtDur(a.submittedAt - a.startedAt) : ''}</td><td class="num">${a.tabs ? `<span class="warnc">${a.tabs}</span>` : 0}</td>` +
        `<td>${fmtDate(a.submittedAt || a.startedAt)}</td><td>${notes.join(' · ')}</td>` +
        `<td>${a.status === 'done' ? '<button class="btn ghost sm" data-a="view" type="button">Xem bài</button> ' : ''}<button class="btn danger sm" data-a="del" type="button" title="Xóa bài làm này để học sinh làm lại">Cho làm lại</button></td></tr>`;
    });
    h += '</tbody></table></div>';
    $('rsTable').innerHTML = h;
    qsa('#rsTable th[data-k]').forEach((th) => (th.onclick = () => {
      const k = th.dataset.k;
      if (['stt', 'act', 'note', 'ok'].includes(k)) return;
      RS.sort = { k, dir: RS.sort.k === k ? -RS.sort.dir : (k === 'score' ? -1 : 1) };
      renderResults();
    }));
    $('rsTable').onclick = async (e) => {
      const b = e.target.closest('button[data-a]');
      if (!b) return;
      const a = atts.find((x) => x.id === b.closest('tr').dataset.id);
      if (b.dataset.a === 'view') viewAttempt(a);
      else if (b.dataset.a === 'del') {
        if (!(await confirmBox(`<h2>Cho làm lại?</h2><p>Bài làm của <b>${esc(a.name)}</b> (${esc(a.cls)}) sẽ bị xóa${a.status === 'done' ? `, kể cả điểm ${fmtNum(a.score)}` : ''}. Em ấy có thể vào làm lại từ đầu.</p>`, 'Xóa và cho làm lại', true))) return;
        try { await teacherApi('deleteAttempt', { attemptId: a.id }); toast('Đã xóa. Học sinh có thể làm lại.'); loadResults(); } catch (err) { toast(err.message, true); }
      }
    };
    renderItems();
  }

  function renderItems() {
    const t = RS.test;
    const done = RS.attempts.filter((a) => a.status === 'done');
    const labels = origLabels(t);
    const stat = {};
    done.forEach((a) => (a.detail || []).forEach((d) => {
      const s = stat[d.id] || (stat[d.id] = { n: 0, ok: 0, pts: 0, max: 0, choice: {}, items: [], wrong: {} });
      s.n++; if (d.ok) s.ok++; s.pts += d.pts; s.max += d.max;
      if (d.type === 'mcq') { const k = d.given == null ? '–' : d.given; s.choice[k] = (s.choice[k] || 0) + 1; }
      if (d.type === 'tf') { const key = (d.key || '').split(''); key.forEach((v, i) => { s.items[i] = s.items[i] || 0; const g = Array.isArray(d.given) ? d.given[i] : null; if (g === (v === 'Đ')) s.items[i]++; }); }
      if (d.type === 'short' && !d.ok) { const g = d.given == null || d.given === '' ? '(trống)' : String(d.given); s.wrong[g] = (s.wrong[g] || 0) + 1; }
    }));
    if (!done.length) { $('rsItems').innerHTML = '<p class="muted">Chưa có bài nộp.</p>'; return; }
    let h = '<p class="muted small">Tỉ lệ = số học sinh làm đúng hoàn toàn / số bài đã nộp. Câu có tỉ lệ thấp là câu khó hoặc học sinh hiểu sai — nên chữa trên lớp.</p><div class="tablewrap"><table class="res"><thead><tr><th>Câu (đề gốc)</th><th>Dạng</th><th>Nội dung</th><th>Tỉ lệ đúng</th><th>Chi tiết</th></tr></thead><tbody>';
    Object.keys(labels).forEach((id) => {
      const { label, q } = labels[id];
      const s = stat[id] || { n: 0, ok: 0, choice: {}, items: [], wrong: {}, pts: 0, max: 0 };
      const pct = s.n ? Math.round((q.type === 'essay' || q.type === 'tf' ? (s.max ? s.pts / s.max : 0) : s.ok / s.n) * 100) : 0;
      let det = '';
      if (q.type === 'mcq') det = q.options.map((o, i) => `<span style="${o.correct ? 'color:var(--ok);font-weight:700' : ''}">${String.fromCharCode(65 + i)}: ${s.choice[i] || 0}</span>`).join(' · ') + (s.choice['–'] ? ` · bỏ trống: ${s.choice['–']}` : '');
      if (q.type === 'tf') det = q.options.map((_, i) => `${String.fromCharCode(97 + i)}) ${s.n ? Math.round(((s.items[i] || 0) * 100) / s.n) : 0}%`).join(' · ');
      if (q.type === 'short') det = `Đáp án: <b>${esc(q.answer)}</b>` + (Object.keys(s.wrong).length ? ' · Sai hay gặp: ' + Object.entries(s.wrong).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([k, v]) => `${esc(k)} (${v})`).join(', ') : '');
      if (q.type === 'essay') det = 'Điểm TB: ' + (s.n ? fmtNum(s.pts / s.n) : '–');
      const stem = q.stem.replace(/!\[[^\]]*\]\([^)]*\)/g, '[hình]').replace(/\s+/g, ' ');
      h += `<tr><td>${esc(label)}</td><td>${TYPE_NAME[q.type]}</td><td style="white-space:normal;min-width:240px;max-width:420px">${esc(stem.length > 160 ? stem.slice(0, 160) + '…' : stem)}</td>` +
        `<td><div style="display:flex;align-items:center;gap:6px"><div class="itembar"><i style="width:${pct}%"></i></div>${pct}%</div></td><td style="white-space:normal">${det}</td></tr>`;
    });
    $('rsItems').innerHTML = h + '</tbody></table></div>';
  }

  function viewAttempt(a) {
    const t = RS.test;
    const det = {};
    (a.detail || []).forEach((d) => (det[d.id] = d));
    const order = buildOrder(t, null);
    let h = `<h2>${esc(a.name)} – ${esc(a.cls)}</h2><p>Điểm: <b style="font-size:1.3rem">${fmtNum(a.score)}</b>/${fmtNum(a.outOf)} · Đúng ${(a.detail || []).filter((d) => d.ok).length}/${(a.detail || []).length} câu · ` +
      `Làm trong ${fmtDur(a.submittedAt - a.startedAt)} · Rời trang ${a.tabs || 0} lần</p>`;
    const essays = (a.detail || []).filter((d) => d.type === 'essay');
    if (essays.length) h += `<div class="alert warn">Chấm tự luận: nhập điểm vào ô bên dưới mỗi câu tự luận (tối đa ${fmtNum(t.settings.points.essay)} điểm/câu) rồi bấm <b>Lưu điểm tự luận</b>.</div>`;
    h += '<div class="questions">' + examHTML(order, 'review', { detail: det }) + '</div>';
    if (essays.length) h += '<div class="modal-actions"><button class="btn primary" type="button" id="saveEssay">Lưu điểm tự luận</button></div>';
    const body = modal(h);
    // ô nhập điểm tự luận
    essays.forEach((d) => {
      const el = body.querySelector('#q-' + d.id);
      if (!el) return;
      const box = document.createElement('label');
      box.className = 'chk';
      box.innerHTML = `Điểm câu này: <input type="number" step="0.25" min="0" max="${t.settings.points.essay}" style="width:110px" data-essay="${d.id}" value="${d.pending ? '' : d.pts}">`;
      el.appendChild(box);
    });
    const sb = body.querySelector('#saveEssay');
    if (sb) sb.onclick = async () => {
      const scores = {};
      qsa('[data-essay]', body).forEach((i) => (scores[i.dataset.essay] = i.value));
      sb.disabled = true;
      try {
        const r = await teacherApi('setEssay', { attemptId: a.id, scores });
        toast(`Đã lưu. Điểm mới: ${fmtNum(r.attempt.score)}`);
        closeModal();
        loadResults();
      } catch (e) { toast(e.message, true); sb.disabled = false; }
    };
  }

  $('rsExport').onclick = () => {
    if (!RS || !RS.test) return;
    const t = RS.test;
    const done = sortAtts(RS.attempts.filter((a) => a.status === 'done'));
    const labels = origLabels(t);
    const ids = Object.keys(labels);
    const H = (v) => ({ v, s: 3 }), C = (v) => ({ v, s: 4 }), Lc = (v) => ({ v, s: 7 }), N = (v) => ({ v: v == null ? '' : String(roundN(v, 2)), s: 4, n: true });
    const s1 = { name: 'Bảng điểm', rows: [], merges: [], widths: [6, 28, 10, 9, 10, 16, 10, 18, 30], freeze: 3 };
    s1.rows.push([{ v: t.title.toUpperCase(), s: 1 }]); s1.merges.push('A1:I1');
    s1.rows.push([{ v: `Mã bài ${t.code} – ${done.length} bài nộp – xuất lúc ${fmtDate(Date.now())}`, s: 6 }]); s1.merges.push('A2:I2');
    s1.rows.push(['STT', 'Họ và tên', 'Lớp', 'Điểm', 'Số câu đúng', 'Thời gian làm (phút)', 'Rời trang', 'Nộp lúc', 'Ghi chú'].map(H));
    done.forEach((a, i) => {
      const notes = [a.late ? 'Nộp trễ' : '', a.autoClosed ? 'Hết giờ, tự thu' : '', a.pending ? a.pending + ' câu TL chưa chấm' : ''].filter(Boolean).join('; ');
      s1.rows.push([N(i + 1), Lc(a.name), C(a.cls), N(a.score), C((a.detail || []).filter((d) => d.ok).length + '/' + (a.detail || []).length),
        N((a.submittedAt - a.startedAt) / 60000), N(a.tabs || 0), C(fmtDate(a.submittedAt)), Lc(notes)]);
    });
    const s2 = { name: 'Chi tiết từng câu', rows: [], widths: [26, 10, 8, ...ids.map(() => 9)], freeze: 1, freezeCols: 3 };
    s2.rows.push([H('Họ và tên'), H('Lớp'), H('Điểm'), ...ids.map((id) => H(labels[id].label))]);
    s2.rows.push([Lc('ĐÁP ÁN'), C(''), C(''), ...ids.map((id) => C(KTc.correctText(labels[id].q) || 'TL'))]);
    done.forEach((a) => {
      const det = {}; (a.detail || []).forEach((d) => (det[d.id] = d));
      s2.rows.push([Lc(a.name), C(a.cls), N(a.score), ...ids.map((id) => {
        const d = det[id]; const q = labels[id].q;
        if (!d) return C('');
        let g = '';
        if (q.type === 'mcq') g = d.given == null ? '' : String.fromCharCode(65 + d.given);
        else if (q.type === 'tf') g = Array.isArray(d.given) ? d.given.map((v) => (v === true ? 'Đ' : v === false ? 'S' : '-')).join('') : '';
        else if (q.type === 'short') g = d.given == null ? '' : String(d.given);
        else g = d.pending ? '?' : String(d.pts);
        return C((d.ok ? '' : q.type === 'essay' ? '' : '✗ ') + g);
      })]);
    });
    const bytes = XL.workbook([s1, s2], t.title);
    const name = (t.title.replace(/[\\/:*?"<>|]+/g, ' ').trim().slice(0, 80) || 'ket-qua') + ` (${t.code}).xlsx`;
    download(name, new Blob([bytes], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' }));
  };

  // ======================= Khởi động =======================
  if (!CFG.server) $('homeNoServer').hidden = false;
  route();
})();

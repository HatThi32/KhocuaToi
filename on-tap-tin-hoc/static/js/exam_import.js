/* ============ Kiểm tra online: tạo bài từ đề Word / PDF của giáo viên ============
   Dùng bộ đọc đề của KhocuaToi (XaoDe.parseExam, XaoDeDocx) + pdf.js — chạy ngay trên trình duyệt, không cần Internet.
   Đề có 3 phần: I. Trắc nghiệm nhiều lựa chọn, II. Đúng/Sai, III. Trả lời ngắn (có thể thêm Tự luận). */

// docx-reader cần hàm nhận dạng ảnh PNG/JPEG/GIF (bản gốc nằm trong word.js của KhocuaToi)
window.XaoDeWord = window.XaoDeWord || {
  imageInfo(b) {
    if (b.length > 24 && b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return { ext: 'png', mime: 'image/png' };
    if (b.length > 10 && b[0] === 0x47 && b[1] === 0x49 && b[2] === 0x46) return { ext: 'gif', mime: 'image/gif' };
    if (b.length > 4 && b[0] === 0xff && b[1] === 0xd8) return { ext: 'jpeg', mime: 'image/jpeg' };
    return null;
  },
};

let EXAM_LIBS = null;
function examLibs() {
  const load = src => new Promise((res, rej) => {
    const s = document.createElement('script');
    s.src = src; s.onload = res; s.onerror = () => rej(new Error('Không tải được ' + src));
    document.head.appendChild(s);
  });
  if (!EXAM_LIBS) EXAM_LIBS = Promise.all(['/vendor/xaode/core.js', '/vendor/xaode/mathtype.js', '/vendor/xaode/docx-reader.js', '/vendor/xaode/qrcode.js'].map(load));
  return EXAM_LIBS;
}

const EXAM_TYPES = { mcq: 'Trắc nghiệm nhiều lựa chọn', tf: 'Trắc nghiệm Đúng/Sai', short: 'Trả lời ngắn', essay: 'Tự luận' };
const EXAM_ROMAN = ['I', 'II', 'III', 'IV', 'V'];
const EXAM_DEF_POINTS = { mcq: 0.25, tf: 1, short: 0.5, essay: 1 };

/* ---------- Ô cài đặt dùng chung (tạo mới và sửa) ---------- */
function examSettingsHTML(m = {}, s = {}, withDuration = false) {
  const dt = v => { if (!v) return ''; const d = new Date(v * 1000); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 16); };
  const ck = (id, on, label) => `<label class="row"><input type="checkbox" id="${id}" ${on ? 'checked' : ''}> <span style="flex:1;min-width:0">${label}</span></label>`;
  return `<div class="fields">
      ${withDuration ? `<div><label class="f">Thời gian làm bài (phút)</label><input type="number" id="eDuration" min="1" max="300" step="1" value="${s.duration || 45}"></div>` : ''}
      <div><label class="f">Mở lúc (tuỳ chọn)</label><input type="datetime-local" id="eOpenAt" value="${dt(m.open_at)}"></div>
      <div><label class="f">Đóng lúc (tuỳ chọn)</label><input type="datetime-local" id="eCloseAt" value="${dt(m.close_at)}"></div>
      <div><label class="f">Số lượt làm</label><select id="eAttempts">${[1, 2, 3, 5, 0].map(n => `<option value="${n}" ${(m.attempts ?? 1) === n ? 'selected' : ''}>${n ? n + ' lượt' : 'Không giới hạn'}</option>`).join('')}</select></div></div>
    <div class="field" style="margin-top:10px"><label class="f">Lời dặn học sinh</label><textarea id="eNote" rows="2" placeholder="VD: Đọc kĩ đề, không dùng tài liệu…">${esc(m.note || '')}</textarea></div>
    <div class="stack" style="margin-top:6px">
      ${ck('eShufQ', s.shuffle ?? true, 'Đảo thứ tự câu trong từng phần (mỗi học sinh một đề khác)')}
      ${ck('eShufO', m.shuffle_options ?? true, 'Đảo phương án A–D và ý a–d (câu nhắc “cả A và B”, “tất cả”… tự giữ nguyên)')}
      ${ck('eShowScore', m.show_score ?? true, 'Cho học sinh xem điểm sau khi nộp')}
      ${ck('eShowAns', s.show_answers ?? false, 'Cho học sinh xem đáp án sau khi nộp')}
      ${ck('eWarn', m.warn_leave ?? true, 'Cảnh báo và đếm số lần học sinh rời khỏi trang làm bài')}
      ${ck('eMon', m.monitor ?? true, 'Giám sát: bắt làm bài toàn màn hình, ghi lại mỗi lần chuyển tab / mở cửa sổ khác / thoát toàn màn hình, chặn sao chép đề')}
      ${ck('eOne', m.one_per_page ?? true, 'Mỗi lần chỉ hiện một câu (bấm “Câu tiếp theo” để sang câu sau)')}</div>
    <div class="field" style="margin-top:10px"><label class="f">Giao cho lớp</label>
      <div id="eCls" class="row" style="flex-wrap:wrap;gap:4px 14px" data-sel="${esc(JSON.stringify(m.classes || []))}"><span class="small muted">Đang tải danh sách lớp…</span></div>
      <input id="eClsMore" style="margin-top:6px" placeholder="Lớp khác (cách nhau bằng dấu phẩy), VD: 10A1, 10A2">
      <div class="small muted">Học sinh các lớp được giao thấy bài ngay ở trang của mình, không cần nhập mã; học sinh lớp khác không vào được.
        Không chọn lớp nào: ai có mã bài cũng vào làm được.</div></div>`;
}
/* Điền ô chọn lớp: lớp có danh sách tải lên + lớp có học sinh đã đăng kí + lớp đã giao trước đó */
async function fillExamClasses() {
  const box = $('#eCls');
  if (!box || box.dataset.ready) return;
  box.dataset.ready = 1;
  const sel = JSON.parse(box.dataset.sel || '[]');
  const norm = c => String(c).replace(/\s+/g, '').toUpperCase();
  let known = [];
  try { known = Object.keys(await T('/api/classes')).map(norm); } catch { }
  const all = [...new Set([...known, ...sel])].filter(Boolean).sort((a, b) => a.localeCompare(b, 'vi', { numeric: true }));
  box.innerHTML = all.length ? all.map(c => `<label class="row small"><input type="checkbox" class="eClsC" value="${esc(c)}" ${sel.includes(c) ? 'checked' : ''}> ${esc(c)}</label>`).join('')
    : '<span class="small muted">Chưa có lớp nào (tải danh sách lớp ở mục 👥 Học sinh, hoặc gõ tên lớp vào ô dưới).</span>';
}
function readExamSettings() {
  const ts = id => { const v = $(id).value; return v ? new Date(v).getTime() / 1000 : null; };
  const open_at = ts('#eOpenAt'), close_at = ts('#eCloseAt');
  if (open_at && close_at && close_at <= open_at) throw new Error('Giờ đóng phải sau giờ mở');
  return {
    meta: { open_at, close_at, attempts: +$('#eAttempts').value, note: $('#eNote').value.trim(), shuffle_options: $('#eShufO').checked,
      show_score: $('#eShowScore').checked, warn_leave: $('#eWarn').checked, scale10: true, monitor: $('#eMon').checked, one_per_page: $('#eOne').checked,
      classes: [...new Set([...($$('.eClsC').length ? $$('.eClsC').filter(c => c.checked).map(c => c.value) : JSON.parse($('#eCls')?.dataset.sel || '[]')),
        ...$('#eClsMore').value.split(/[,;\n]+/).map(c => c.replace(/\s+/g, '').toUpperCase()).filter(Boolean)])] },
    shuffle: $('#eShufQ').checked, show_answers: $('#eShowAns').checked,
  };
}

/* ---------- Đọc file đề ---------- */
async function readExamFile(file) {
  await examLibs();
  const buf = await file.arrayBuffer();
  const name = file.name.toLowerCase();
  let r;
  if (name.endsWith('.pdf')) {
    const p = await ExamPdf.toSource(buf);
    r = { text: p.text, warnings: p.warnings, meta: {} };
  } else if (name.endsWith('.docx')) r = await XaoDeDocx.docxToSource(buf);
  else if (name.endsWith('.doc')) throw new Error('File .doc (Word cũ) chưa đọc được. Hãy mở bằng Word → Lưu thành .docx hoặc xuất PDF.');
  else r = { text: new TextDecoder().decode(buf), warnings: [], meta: {} };
  r.text = tidyExamSource(r.text);
  return r;
}

/* Chuẩn hoá văn bản đề trước khi phân tích:
   - “B. Xanh dương*” / “c) … *” (dấu * cuối phương án) → “*B. Xanh dương”
   - ⟦ĐA:…⟧ (chữ tô màu cuối câu, từ bộ đọc Word) → dòng “Đáp án: …” nếu ở phần Trả lời ngắn
   - bảng đáp án trong PDF mất đường kẻ: “1 Đ S Đ S” → “Câu 1: Đ S Đ S”, bỏ dòng trống */
function tidyExamSource(text) {
  const RE_PART = /^\s*\[?\s*(PH[ẦẤÂAẢ]N\s+(III|II|IV|I|\d+)\b.*|T[ỰU]\s*LU[ẬA]N.*)$/i;
  const RE_KEYH = /^\s*([-–—_=.*\s]*H[ẾE]T\s*[-–—_=.*\s]*|\[?\s*((BẢNG|PHẦN)\s+)?(ĐÁP\s*ÁN|HƯỚNG\s+DẪN\s+CHẤM)(?!\s*[:：]).*)$/i;
  const tf = '(?:Đ|S|Đúng|Sai)';
  const RE_TFROW = new RegExp(`^\\s*(?:c[âa]u\\s*)?(\\d{1,3})\\s+(${tf}(?:\\s+${tf}){1,3})\\s*$`, 'i');
  let type = null, inKey = false, seenQ = false;
  const out = [];
  const src = String(text || '');
  // Đề đánh số “1.”, “2.” (không có chữ “Câu”) và đầu phần “I. TRẮC NGHIỆM …”
  const hasCau = /^\s*\*?\s*(C[âa]u|Question)\s*\d+/im.test(src);
  const pairs = /\b\d{1,3}\s*[.:\-–]?\s*[A-D]\b.*\b\d{1,3}\s*[.:\-–]?\s*[A-D]\b/;
  const lines = [];
  for (let line of src.split('\n')) {
    line = line.replace(/^\s*(III|II|IV|I)\s*[.:]\s+(?=.*(TRẮC|ĐÚNG|SAI|TRẢ\s*LỜI|TỰ\s*LUẬN))/i, 'PHẦN $1. ');
    // “Đáp án: 1A 2B 3C” (nhiều câu trên một dòng) là bảng đáp án, không phải đáp án của câu cuối
    const km = line.match(/^\s*(?:Đ[áa]p\s*[áa]n|ĐA)\s*[:：]\s*(.*)$/i);
    if (km && pairs.test(km[1])) { lines.push('ĐÁP ÁN', km[1]); continue; }
    if (!hasCau && !pairs.test(line)) line = line.replace(/^\s*(\d{1,3})\s*[.)]\s+(?=\S)/, 'Câu $1. ');
    lines.push(line);
  }
  for (let line of lines) {
    if (/^\s*(C[âa]u|Question)\s*\d+/i.test(line)) seenQ = true;
    const pm = line.match(RE_PART);
    if (pm && !inKey) {
      const u = pm[1].toUpperCase();
      type = /TRẢ\s*LỜI\s*NGẮN|TRA\s*LOI\s*NGAN/.test(u) ? 'short' : /ĐÚNG|SAI/.test(u) ? 'tf' : /TỰ\s*LUẬN|TU\s*LUAN/.test(u) ? 'essay'
        : /NHIỀU\s*LỰA\s*CHỌN|TRẮC\s*NGHIỆM/.test(u) ? 'mcq' : ({ I: 'mcq', II: 'tf', III: 'short', IV: 'essay', 1: 'mcq', 2: 'tf', 3: 'short', 4: 'essay' })[pm[2]] || type;
    }
    if (seenQ && !inKey && RE_KEYH.test(line)) inKey = true;
    line = line.replace(/⟦ĐA:([^⟧]*)⟧/g, (_, a) => (type === 'short' && !inKey ? '\nĐáp án: ' + a.trim() : ''));
    if (!inKey) {
      line = line.replace(/(^|\s)([A-Da-d])([.)]\s*)((?:(?!\s\*?[A-Da-d][.)]\s).)*?\S)\s*\*(?=\s{2,}|\t|\s*$)/g, '$1*$2$3$4');
    } else {
      if (!line.trim()) continue;
      const m = line.match(RE_TFROW);
      if (m) line = `Câu ${m[1]}: ${m[2]}`;
    }
    out.push(line);
  }
  return out.join('\n');
}

/* ---------- Từ kết quả phân tích → câu hỏi của app ---------- */
function examQuestions(parsed, ov) {
  const out = [], groups = {}, errs = [];
  parsed.sections.forEach((s, si) => s.units.forEach((u, ui) => {
    const qs = u.kind === 'group' ? u.questions : [u.question];
    let gid = null;
    if (u.kind === 'group') { gid = `g${si}_${ui}`; groups[gid] = { title: u.title || '', passage: u.passage || '' }; }
    qs.forEach(q => {
      const key = si + '|' + q.origNo, o = ov[key] || {};
      const label = `${s.label || EXAM_TYPES[s.type]} – Câu ${q.origNo}`;
      const base = { type: q.type, content: (q.stem || '').trim() || '(Không có nội dung)', level: 'TH', lock: !!q.lock, group: gid, label, key, sec: si };
      if (q.type === 'mcq') {
        const ans = o.mcq ?? q.options.findIndex(x => x.correct);
        out.push({ ...base, options: q.options.map(x => x.text.trim()), answer: ans });
        if (ans < 0) errs.push(label + ': chưa có đáp án');
      } else if (q.type === 'tf') {
        out.push({ ...base, statements: q.options.map(x => x.text.trim()), answers: q.options.map((x, i) => o.tf && o.tf[i] != null ? o.tf[i] : !!x.correct) });
      } else if (q.type === 'short') {
        const a = (o.short ?? q.answer ?? '').trim();
        out.push({ ...base, answer: a });
        if (!a) errs.push(label + ': chưa có đáp án');
      } else out.push({ ...base, type: 'essay' });
    });
  }));
  return { questions: out, groups, errs };
}

/* ---------- Trang tạo bài kiểm tra ---------- */
addRoute(/^\/teacher\/exam-new$/, async () => {
  if (!needTeacher()) return;
  app().innerHTML = teacherShell('sets', '<p class="muted">⏳ Đang tải bộ đọc đề…</p>');
  try { await examLibs(); } catch (e) { return fail(e); }
  const draft = JSON.parse(sessionStorage.getItem('examDraft') || 'null') || {};
  let parsed = null, fileWarn = [], ov = draft.ov || {}, t = null, imgs = draft.imgs || {};
  // ảnh trong ô soạn đề hiện gọn là ![](hình-1); khi phân tích/tạo bài mới thay lại bằng dữ liệu ảnh
  const withImgs = txt => txt.replace(/\]\((hình-\d+)\)/g, (m, k) => imgs[k] ? `](${imgs[k]})` : m);
  const pts = Object.assign({}, EXAM_DEF_POINTS, draft.points || {});
  app().innerHTML = teacherShell('sets', `<a class="small" href="#/teacher/sets">← Bộ đề & kiểm tra</a>
    <div class="row between"><h1>🧾 Tạo bài kiểm tra online từ đề Word / PDF</h1></div>
    <div class="ei-grid">
      <div class="card">
        <label class="drop" id="eiDrop">📂 <b>Kéo thả</b> hoặc <b>bấm để chọn</b> file đề (.docx, .pdf, .txt)
          <input type="file" id="eiFile" accept=".docx,.pdf,.txt,.doc" hidden></label>
        <div class="small muted" style="margin:8px 0">App tự nhận đáp án đúng khi: chữ cái/phương án được <mark>tô màu</mark> hoặc <u>gạch chân</u>, có dấu <b>*</b> (*B.),
          dòng <code>Đáp án: B</code>, hoặc <b>bảng đáp án cuối đề</b> (sau dòng HẾT / ĐÁP ÁN). Câu Đúng/Sai: tô màu ý đúng, ghi (Đ)/(S) cuối ý, hoặc <code>Đáp án: ĐSĐS</code>.
          Trả lời ngắn: <code>Đáp án: 2,5</code> (nhiều đáp án chấp nhận cách nhau dấu <b>;</b>).</div>
        <div class="row between"><label class="f">Nội dung đề — sửa trực tiếp được, bên phải cập nhật ngay</label><span id="eiFileName" class="small muted"></span></div>
        <textarea id="eiSrc" class="exam-src" spellcheck="false" placeholder="[PHẦN I] Trắc nghiệm nhiều lựa chọn
Câu 1. Thiết bị nào là thiết bị vào?
A. Màn hình   *B. Bàn phím   C. Loa   D. Máy in

[PHẦN II] Trắc nghiệm đúng/sai
Câu 1. Về mạng máy tính:
a) Internet là mạng toàn cầu. (Đ)
b) LAN là mạng diện rộng. (S)
c) Wi-Fi là mạng không dây. (Đ)
d) Router dùng để in ấn. (S)

[PHẦN III] Trả lời ngắn
Câu 1. 1 byte bằng bao nhiêu bit?
Đáp án: 8">${esc(draft.src || '')}</textarea>
        <details class="small" style="margin-top:8px"><summary><b>Cú pháp nâng cao</b></summary>
          <ul><li><code>[NHÓM: Đọc đoạn văn sau…]</code> … <code>[HẾT NHÓM]</code>: các câu dùng chung một đoạn văn/hình.</li>
          <li><code>[CỐ ĐỊNH]</code> trong câu: không đảo phương án của câu đó.</li>
          <li><code>[TỰ LUẬN]</code>: phần tự luận (chấm bằng AI hoặc giáo viên chấm).</li>
          <li>Ảnh, bảng và công thức MathType trong file Word được giữ lại.</li></ul></details>
      </div>
      <div>
        <div class="card" id="eiSum"><p class="muted center">Chọn file đề hoặc dán nội dung đề vào ô bên trái.</p></div>
        <div class="card" style="margin-top:14px"><h3>Cài đặt bài kiểm tra</h3>
          <div class="field"><label class="f">Tên bài kiểm tra</label><input id="eTitle" value="${esc(draft.title || '')}" placeholder="VD: Kiểm tra giữa kì I – Tin học 10"></div>
          <div class="fields"><div><label class="f">Khối</label><select id="eGrade"><option value="">–</option>${[10, 11, 12].map(g => `<option ${draft.grade == g ? 'selected' : ''}>${g}</option>`).join('')}</select></div>
            <div><label class="f">Loại</label><select id="eKind">${Object.entries(KIND_NAMES).map(([k, n]) => `<option value="${k}" ${(draft.kind || 'gk1') === k ? 'selected' : ''}>${n}</option>`).join('')}</select></div>
            <div><label class="f">Thời gian (phút)</label><input id="eDur" type="number" min="1" value="${draft.duration || 45}"></div></div>
          <label class="f" style="margin-top:10px">Điểm mỗi câu theo phần</label>
          <div class="fields">${Object.entries(EXAM_TYPES).map(([k, n]) => `<div><label class="small">${n}</label><input type="number" step="0.05" min="0" class="ePts" data-t="${k}" value="${pts[k]}"></div>`).join('')}</div>
          <div class="small muted" id="eTotal" style="margin-top:4px"></div>
          <div style="margin-top:10px">${examSettingsHTML(draft.meta || {}, draft)}</div>
          <div class="row end" style="margin-top:14px"><button id="eiTry">🧪 Làm thử như học sinh</button><button class="pri big" id="eiCreate">✅ Tạo & mở bài kiểm tra</button></div>
        </div>
        <div class="card" id="eiPrev" style="margin-top:14px"></div>
      </div>
    </div>`);

  const saveDraft = () => {
    try {
      sessionStorage.setItem('examDraft', JSON.stringify({ src: $('#eiSrc').value, ov, imgs, title: $('#eTitle').value, grade: $('#eGrade').value,
        kind: $('#eKind').value, duration: +$('#eDur').value, points: pts }));
    } catch { /* đề có nhiều ảnh: quá dung lượng bộ nhớ tạm */ }
  };
  const total = () => {
    if (!parsed) return;
    const c = XaoDe.countQuestions(parsed);
    const sum = ['mcq', 'tf', 'short', 'essay'].reduce((a, k) => a + (c[k] || 0) * (+pts[k] || 0), 0);
    $('#eTotal').innerHTML = `Tổng điểm: <b>${fmtNum(sum)}</b>${Math.abs(sum - 10) > 1e-6 && sum ? ' — điểm học sinh vẫn được quy về <b>thang 10</b>' : ''}`;
  };
  fillExamClasses();
  $$('.ePts').forEach(i => i.oninput = () => { pts[i.dataset.t] = +i.value; total(); saveDraft(); });
  ['#eTitle', '#eGrade', '#eKind', '#eDur'].forEach(id => $(id).onchange = saveDraft);

  const parse = () => {
    const src = $('#eiSrc').value;
    if (!src.trim()) { parsed = null; $('#eiSum').innerHTML = '<p class="muted center">Chọn file đề hoặc dán nội dung đề vào ô bên trái.</p>'; $('#eiPrev').innerHTML = ''; return; }
    parsed = XaoDe.parseExam(withImgs(src));
    draw();
  };
  const draw = () => {
    const c = XaoDe.countQuestions(parsed);
    const { questions, errs } = examQuestions(parsed, ov);
    const msgs = [...parsed.errors.map(e => `<div class="ei-msg err">⛔ ${esc(e)}</div>`),
      ...errs.map(e => `<div class="ei-msg err">⛔ ${esc(e)} — bấm vào phương án đúng ở bản xem trước để chọn.</div>`),
      ...fileWarn.concat(parsed.warnings).filter(w => !/chưa đánh dấu đáp án đúng|chưa có "Đáp án/.test(w)).map(w => `<div class="ei-msg warn">⚠️ ${esc(w)}</div>`)];
    $('#eiSum').innerHTML = `<div class="row" style="gap:8px;flex-wrap:wrap">
        ${Object.entries(EXAM_TYPES).filter(([k]) => c[k]).map(([k, n]) => `<span class="badge b">${n}: ${c[k]} câu</span>`).join('')}
        <span class="badge g">Tổng ${c.total} câu</span>${parsed.keyCount ? `<span class="badge">Đọc được ${parsed.keyCount} đáp án ở bảng cuối đề</span>` : ''}</div>
      ${msgs.length ? `<div style="margin-top:8px;max-height:220px;overflow:auto">${msgs.join('')}</div>` : '<div class="ei-msg" style="background:var(--ok-soft);color:var(--ok)">✅ Đề hợp lệ, mọi câu đều đã có đáp án.</div>'}`;
    let html = '<h3>Xem trước & sửa đáp án</h3><p class="small muted">Bấm vào phương án để chọn đáp án đúng; bấm Đ/S để đổi ý đúng/sai.</p>';
    parsed.sections.forEach((s, si) => {
      html += `<div class="part-head"><h3>${esc(s.label || 'PHẦN ' + EXAM_ROMAN[si])}</h3><div class="small muted">${esc(EXAM_TYPES[s.type])}${s.intro ? ' · ' + esc(s.intro) : ''}</div></div>`;
      let lastG = null;
      questions.filter(q => q.sec === si).forEach(q => {
        if (q.group && q.group !== lastG) {
          const g = examQuestions(parsed, ov).groups[q.group];
          html += `<div class="passage">${g.title ? `<b>${fmtInline(g.title)}</b><br>` : ''}${fmt(g.passage)}</div>`;
        }
        lastG = q.group;
        html += `<div class="ei-q"><b>Câu ${esc(q.key.split('|')[1])}.</b> ${q.lock ? '<span class="badge">không đảo phương án</span>' : ''}<div class="qtext">${fmt(q.content)}</div>`;
        if (q.type === 'mcq') html += q.options.map((o, i) => `<div class="opt-p ${i === q.answer ? 'ok' : ''}" data-k="${q.key}" data-mcq="${i}"><b>${LETTERS[i]}.</b><span>${fmtInline(o)}</span></div>`).join('');
        if (q.type === 'tf') html += `<table class="tf">${q.statements.map((st, i) => `<tr><td><b>${'abcd'[i] || i + 1})</b> ${fmtInline(st)}</td>
          <td class="ch"><button class="tgl sm ${q.answers[i] ? 'on-t' : 'on-f'}" data-k="${q.key}" data-tf="${i}" data-v="${q.answers[i] ? 1 : 0}">${q.answers[i] ? 'Đúng' : 'Sai'}</button></td></tr>`).join('')}</table>`;
        if (q.type === 'short') html += `<div class="row" style="margin-top:6px"><span class="small">Đáp án:</span><input class="inline" style="width:200px" data-k="${q.key}" data-short value="${esc(q.answer)}" placeholder="VD: 2,5 ; 2.5"></div>`;
        if (q.type === 'essay') html += '<div class="small muted">Tự luận — chấm bằng AI (nếu đã cài khoá Gemini) hoặc giáo viên chấm.</div>';
        html += '</div>';
      });
    });
    $('#eiPrev').innerHTML = html;
    typesetMath($('#eiPrev'));
    $$('[data-mcq]').forEach(el => el.onclick = () => { (ov[el.dataset.k] ||= {}).mcq = +el.dataset.mcq; saveDraft(); draw(); });
    $$('[data-tf]').forEach(el => el.onclick = () => {
      const o = (ov[el.dataset.k] ||= {}); o.tf ||= [];
      o.tf[+el.dataset.tf] = el.dataset.v !== '1'; saveDraft(); draw();
    });
    $$('[data-short]').forEach(el => el.onchange = () => { (ov[el.dataset.k] ||= {}).short = el.value; saveDraft(); draw(); });
    total();
  };
  $('#eiSrc').oninput = () => { clearTimeout(t); t = setTimeout(() => { ov = {}; parse(); saveDraft(); }, 500); };

  const openFile = async file => {
    if (!file) return;
    $('#eiFileName').textContent = '⏳ Đang đọc ' + file.name + '…';
    try {
      const r = await readExamFile(file);
      fileWarn = r.warnings || [];
      imgs = {}; let n = 0;
      $('#eiSrc').value = r.text.replace(/\]\((data:image\/[^)\s]+)\)/g, (_, u) => { const k = 'hình-' + (++n); imgs[k] = u; return `](${k})`; });
      const m = r.meta || {};
      if (!$('#eTitle').value) $('#eTitle').value = [m.examName, m.subjectText].filter(Boolean).join(' – ') || file.name.replace(/\.[^.]+$/, '');
      if (m.time) $('#eDur').value = m.time;
      ov = {};
      $('#eiFileName').textContent = '📄 ' + file.name;
      parse(); saveDraft();
    } catch (e) { $('#eiFileName').textContent = ''; fail(e); }
  };
  $('#eiFile').onchange = e => openFile(e.target.files[0]);
  const drop = $('#eiDrop');
  drop.ondragover = e => { e.preventDefault(); drop.classList.add('over'); };
  drop.ondragleave = () => drop.classList.remove('over');
  drop.ondrop = e => { e.preventDefault(); drop.classList.remove('over'); openFile(e.dataTransfer.files[0]); };

  const collectAll = () => {
    if (!parsed) throw new Error('Chưa có nội dung đề');
    const { questions, groups, errs } = examQuestions(parsed, ov);
    if (!questions.length) throw new Error('Không tìm thấy câu hỏi nào. Mỗi câu cần bắt đầu bằng “Câu 1.”, “Câu 2:”…');
    if (parsed.errors.length || errs.length) throw new Error('Đề còn lỗi (ô đỏ phía trên). Hãy sửa trước khi tạo bài.');
    const st = readExamSettings();
    const meta = { ...st.meta, groups, source: $('#eiSrc').value.length < 150000 ? $('#eiSrc').value : '',
      sections: parsed.sections.map((s, si) => ({ type: s.type, label: s.label || 'PHẦN ' + EXAM_ROMAN[si], intro: s.intro || '' })) };
    return { title: $('#eTitle').value.trim(), grade: +$('#eGrade').value || null, kind: $('#eKind').value, duration: +$('#eDur').value || 45,
      points: pts, questions, meta, shuffle: st.shuffle, show_answers: st.show_answers };
  };
  $('#eiCreate').onclick = e => busy(e.target, async () => {
    let body;
    try { body = collectAll(); } catch (err) { return fail(err); }
    if (!body.title) return fail(new Error('Hãy đặt tên bài kiểm tra'));
    const r = await T('/api/exam-import/create', { method: 'POST', body: { ...body, open: true } });
    sessionStorage.removeItem('examDraft');
    toast(`Đã tạo bài kiểm tra ${r.count} câu · mã ${r.code}`);
    go('#/teacher/set/' + r.id);
  }, '⏳ Đang tạo…');
  $('#eiTry').onclick = () => {
    let body;
    try { body = collectAll(); } catch (err) { return fail(err); }
    examTryOut(body);
  };
  if ($('#eiSrc').value.trim()) parse();
});

/* ---------- Làm thử như học sinh (không lưu, chấm ngay trên máy) ---------- */
function examTryOut(body) {
  const qs = body.questions.map((q, i) => ({ id: 'try' + i, type: q.type, level: 'TH', content: q.content, options: q.options, statements: q.statements,
    group: q.group, points: q.points ?? (+(body.points || {})[q.type] || 0), _q: q }));
  const alts = d => [...String(d.answer ?? '').split(';'), ...(d.alternatives || [])].map(x => x.trim()).filter(Boolean);
  const m = modal('🧪 Làm thử: ' + esc(body.title || 'Bài kiểm tra'), `<div id="tryPaper"></div>`, { wide: true, buttons: '<button data-c>Đóng</button><button class="pri" id="tryDone">📤 Nộp thử & xem kết quả</button>' });
  m.querySelector('[data-c]').onclick = closeModal;
  const uis = renderExamPaper($('#tryPaper'), { questions: qs, set: { sections: body.meta.sections, groups: body.meta.groups } }, {}, () => { });
  $('#tryDone').onclick = () => {
    let score = 0, max = 0;
    $('#tryPaper').innerHTML = qs.map((q, i) => {
      const a = uis[q.id].get(), d = q._q;
      let frac = null;
      if (q.type === 'mcq') frac = a === d.answer ? 1 : 0;
      if (q.type === 'tf') { const n = d.answers.filter((x, k) => a[k] != null && a[k] === x).length; frac = d.answers.length === 4 ? [0, 0.1, 0.25, 0.5, 1][n] : n / d.answers.length; }
      if (q.type === 'short') { const norm = v => String(v ?? '').trim().toLowerCase().replace(/\s+/g, '').replace(/^(-?\d+),(\d+)$/, '$1.$2'); frac = alts(d).map(norm).includes(norm(a)) && norm(a) !== '' ? 1 : 0; }
      max += q.points; if (frac != null) score += frac * q.points;
      const data = q.type === 'mcq' ? { options: d.options, answer: d.answer } : q.type === 'tf' ? { statements: d.statements, answers: d.answers } : q.type === 'short' ? { answer: alts(d)[0] || '', alternatives: alts(d).slice(1) } : { rubric: '', sample: '' };
      return `<div class="qcard"><b>Câu ${i + 1}</b><div class="qtext">${fmt(q.content)}</div>${reviewHTML(q, data, a, frac == null ? { pending: true } : { frac }, '')}</div>`;
    }).join('');
    $('#tryPaper').insertAdjacentHTML('afterbegin', `<div class="card center"><div class="scorebig">${fmtNum(max ? score / max * 10 : 0)}<span class="muted" style="font-size:22px">/10</span></div><p>${fmtNum(score)} / ${fmtNum(max)} điểm (chưa tính tự luận)</p></div>`);
    $('#tryDone').remove();
    m.querySelector('.mb').scrollTop = 0;
  };
}

/* ---------- Đề theo từng phần: dùng chung cho học sinh làm bài và giáo viên làm thử ----------
   data: { questions, set:{sections, groups} } ; trả về { [qid]: {get, done} } với đáp án theo vị trí GỐC */
function renderExamPaper(el, data, saved, onChange) {
  const order = ['mcq', 'tf', 'short', 'fill', 'order', 'match', 'essay'];
  const secs = data.set.sections || [];
  const byType = {};
  data.questions.forEach(q => (byType[q.type] ||= []).push(q));
  const types = order.filter(t => byType[t]);
  const multi = types.length > 1 || secs.length;
  let html = '', partNo = 0;
  types.forEach(t => {
    const sec = secs.find(s => s.type === t);
    if (multi) html += `<div class="part-head"><h3>${esc(sec?.label || 'PHẦN ' + EXAM_ROMAN[partNo])}</h3><div class="small muted">${esc(sec ? (EXAM_TYPES[t] || '') + (sec.intro ? ' · ' + sec.intro : '') : TYPE_NAMES[t])}</div></div>`;
    partNo++;
    let lastG = null;
    byType[t].forEach((q, i) => {
      const g = q.group && (data.set.groups || {})[q.group];
      if (g && q.group !== lastG) html += `<div class="passage">${g.title ? `<b>${fmtInline(g.title)}</b><br>` : ''}${fmt(g.passage)}</div>`;
      lastG = q.group;
      q._no = i + 1;
      html += `<div class="card" id="q${q.id}"><div class="qhead"><b>Câu ${i + 1}</b><span class="small muted">(${fmtNum(q.points)} điểm)</span></div><div class="qa" data-q="${q.id}"></div></div>`;
    });
  });
  el.innerHTML = html;
  const uis = {};
  data.questions.forEach(q => {
    const perm = q.perm;
    // đáp án lưu theo vị trí gốc; hiển thị theo vị trí đã đảo
    let init = saved[q.id];
    if (perm && q.type === 'mcq' && Number.isInteger(init)) init = perm.indexOf(init);
    if (perm && q.type === 'tf' && Array.isArray(init)) init = perm.map(o => init[o] ?? null);
    const ui = renderAnswer(q, $(`.qa[data-q="${q.id}"]`, el), init, onChange);
    uis[q.id] = {
      done: ui.done,
      get() {
        const v = ui.get();
        if (!perm) return v;
        if (q.type === 'mcq') return v === null ? null : perm[v];
        if (q.type === 'tf') { const o = []; v.forEach((x, i) => o[perm[i]] = x); return o; }
        return v;
      },
    };
  });
  typesetMath(el);
  return uis;
}

/* ---------- Mã QR + đường link cho học sinh ---------- */
async function examQR(el, code) {
  await examLibs();
  const host = await joinHost();
  const url = `http://${host}/#/exam/${code}`;
  const qr = qrcode(0, 'M'); qr.addData(url); qr.make();
  el.innerHTML = `<div class="row" style="gap:16px;align-items:center"><div class="qrbox">${qr.createSvgTag({ cellSize: 4, margin: 2 })}</div>
    <div><div class="small muted">Học sinh quét mã QR hoặc mở:</div><code style="word-break:break-all">${esc(url)}</code>
    <div class="row" style="margin-top:8px"><button class="sm" id="qrCopy">📋 Chép link</button></div></div></div>`;
  $('#qrCopy', el).onclick = () => navigator.clipboard.writeText(url).then(() => toast('Đã chép link'), () => toast(url));
}

/* ---------- Sửa cài đặt kiểm tra online (trang bộ đề) ---------- */
function examSettingsDialog(s, onSaved) {
  const meta = typeof s.meta === 'string' ? JSON.parse(s.meta || '{}') || {} : s.meta || {};
  const m = modal('⚙️ Cài đặt kiểm tra online', examSettingsHTML(meta, s, true) +
    '<div class="small muted" style="margin-top:6px">⏱ Mỗi học sinh có đồng hồ đếm ngược tính từ lúc bắt đầu làm (theo giờ máy chủ, tải lại trang không được thêm giờ). Hết giờ bài tự nộp. Nếu có giờ đóng thì hạn nộp không vượt quá giờ đóng.</div>', { buttons: '<button data-c>Huỷ</button><button class="pri" id="esSave">💾 Lưu</button>' });
  m.querySelector('[data-c]').onclick = closeModal;
  fillExamClasses();
  $('#esSave').onclick = e => busy(e.target, async () => {
    let st;
    try { st = readExamSettings(); } catch (err) { return fail(err); }
    const duration = Math.round(+$('#eDuration').value);
    if (!(duration >= 1 && duration <= 300)) return fail(new Error('Thời gian làm bài phải từ 1 đến 300 phút'));
    const nm = { ...meta, ...st.meta, online: true };
    await T('/api/sets/' + s.id, { method: 'PUT', body: { meta: nm, shuffle: st.shuffle, show_answers: st.show_answers, duration } });
    Object.assign(s, { meta: JSON.stringify(nm), shuffle: st.shuffle ? 1 : 0, show_answers: st.show_answers ? 1 : 0, duration });
    closeModal(); toast('Đã lưu cài đặt'); onSaved && onSaved();
  });
}

/* ---------- Phân tích từng câu + phổ điểm ---------- */
async function examAnalysisDialog(setId, subs) {
  const rows = await T(`/api/sets/${setId}/analysis`);
  const done = subs.filter(x => x.status !== 'doing' && x.max_score);
  const bins = Array(11).fill(0);
  done.forEach(x => bins[Math.min(10, Math.round(x.score / x.max_score * 10))]++);
  const top = Math.max(1, ...bins);
  const hist = `<div class="row" style="align-items:flex-end;gap:6px;height:150px;margin:8px 0 4px">${bins.map((n, i) =>
    `<div style="flex:1;text-align:center"><div class="small">${n || ''}</div><div style="height:${n / top * 110}px;background:${i < 5 ? 'var(--bad)' : i < 8 ? 'var(--warn)' : 'var(--ok)'};border-radius:6px 6px 0 0"></div><div class="small muted">${i}</div></div>`).join('')}</div>`;
  const pct = v => v == null ? '–' : Math.round(v * 100) + '%';
  const body = `<h3>Phổ điểm (thang 10) — ${done.length} bài</h3>${hist}
    <h3 style="margin-top:16px">Tỉ lệ làm đúng từng câu</h3><div class="scroll-x"><table class="list"><tr><th>#</th><th>Dạng</th><th>Câu hỏi</th><th>Tỉ lệ đúng</th><th>Học sinh chọn</th></tr>
    ${rows.map((r, i) => {
      let picks = '';
      if (r.type === 'mcq') picks = r.data.options.map((_, k) => `<span class="badge ${k === r.data.answer ? 'g' : ''}">${LETTERS[k]}: ${r.picks[k] || 0}</span>`).join(' ');
      else if (r.type === 'tf') picks = r.data.statements.map((_, k) => `<span class="badge">${'abcd'[k]}) đúng ${r.picks[k] || 0}</span>`).join(' ');
      else if (r.type === 'short') picks = Object.entries(r.picks).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([k, n]) => `<span class="badge">${esc(k)}: ${n}</span>`).join(' ');
      const c = r.rate == null ? '' : r.rate < 0.4 ? 'var(--bad)' : r.rate < 0.7 ? 'var(--warn)' : 'var(--ok)';
      return `<tr><td>${i + 1}</td><td class="small">${TYPE_NAMES[r.type]}</td><td class="small">${fmtInline(String(r.content).slice(0, 120))}${r.content.length > 120 ? '…' : ''}</td>
        <td><b style="color:${c}">${pct(r.rate)}</b></td><td>${picks}</td></tr>`;
    }).join('')}</table></div>`;
  const m = modal('📈 Phân tích kết quả', body, { wide: true, buttons: '<button data-c>Đóng</button>' });
  m.querySelector('[data-c]').onclick = closeModal;
}

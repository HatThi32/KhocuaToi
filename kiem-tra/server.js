/*
 * ============================================================================
 *  KIỂM TRA ONLINE – MÃ MÁY CHỦ (dán vào Google Apps Script)
 * ============================================================================
 *  Miễn phí, không quảng cáo, không giới hạn số học sinh. Đề thi và kết quả
 *  được lưu trong chính Google Sheets của thầy/cô.
 *
 *  CÀI ĐẶT (làm 1 lần, khoảng 5 phút):
 *   1. Vào https://sheets.new tạo một Google Sheets mới (đặt tên tùy ý, ví dụ "Kiểm tra online").
 *   2. Menu Tiện ích mở rộng (Extensions) → Apps Script.
 *   3. Xóa hết nội dung có sẵn, dán TOÀN BỘ đoạn mã này vào.
 *      KHÔNG cần sửa gì trong mã. Mật khẩu giáo viên được đặt trên trang web ở bước 7.
 *   4. Bấm Lưu (biểu tượng đĩa mềm).
 *   5. Bấm Triển khai (Deploy) → Tùy chọn triển khai mới (New deployment)
 *      → bánh răng chọn "Ứng dụng web" (Web app)
 *      → Thực thi với tư cách (Execute as): "Tôi" (Me)
 *      → Người có quyền truy cập (Who has access): "Bất kỳ ai" (Anyone)
 *      → Triển khai → Cấp quyền truy cập (chọn tài khoản → Nâng cao → Đi tới … → Cho phép).
 *   6. Sao chép "URL ứng dụng web" (kết thúc bằng /exec) và dán vào trang Kiểm tra online.
 *   7. Gõ mật khẩu giáo viên muốn dùng rồi bấm Kết nối: lần đầu, mật khẩu này được đặt luôn.
 *      Đổi mật khẩu: trên trang, mục Giáo viên → "Đổi mật khẩu".
 *
 *  QUÊN MẬT KHẨU: trong Apps Script, ở ô chọn hàm phía trên chọn "xoaMatKhau" → bấm Chạy (Run).
 *  Sau đó vào trang Kiểm tra online, bấm Kết nối với mật khẩu mới.
 *
 *  Khi sửa mã này về sau: Triển khai → Quản lý các bản triển khai → sửa (bút chì)
 *  → Phiên bản: "Phiên bản mới" → Triển khai (giữ nguyên URL cũ).
 * ============================================================================
 */

/* ------------------------- Phần lõi (không cần sửa) ------------------------- */
var KT = (function () {
  'use strict';
  var VERSION = 1;
  var GRACE_MS = 2 * 60 * 1000;        // cho phép nộp trễ 2 phút (mạng chậm)
  var MAX_TEXT = 8000;                  // độ dài tối đa một câu trả lời tự luận
  var TF_TABLE = [0, 0.1, 0.25, 0.5, 1]; // điểm câu đúng/sai theo số ý đúng (quy chế THPT 2025)

  function err(msg) { var e = new Error(msg); e.userMessage = true; return e; }
  function round2(x) { return Math.round(x * 100) / 100; }
  function clone(o) { return JSON.parse(JSON.stringify(o)); }

  function nameKey(name, cls) {
    var n = String(name || '').normalize('NFC').toLowerCase().replace(/\s+/g, ' ').trim();
    var c = String(cls || '').normalize('NFC').toLowerCase().replace(/\s+/g, '').trim();
    return n + '|' + c;
  }

  function newCode(exists) {
    var A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    for (var t = 0; t < 1000; t++) {
      var s = '';
      for (var i = 0; i < 6; i++) s += A.charAt(Math.floor(Math.random() * A.length));
      if (!exists(s)) return s;
    }
    throw err('Không tạo được mã đề.');
  }
  function newId() {
    return Date.now().toString(36) + Math.random().toString(36).slice(2, 10);
  }

  // ---------- Câu hỏi ----------
  function eachQuestion(test, fn) {
    (test.sections || []).forEach(function (s, si) {
      (s.units || []).forEach(function (u) {
        var qs = u.kind === 'group' ? u.questions : [u.question];
        qs.forEach(function (q) { fn(q, s, si); });
      });
    });
  }
  function questionCount(test) { var n = 0; eachQuestion(test, function () { n++; }); return n; }

  function defaultSettings() {
    return {
      duration: 45, maxAttempts: 1, shuffleQ: true, shuffleOpt: true,
      showScore: true, showAnswers: false, requireClass: true, antiCheat: true,
      scale10: true, points: { mcq: 0.25, tf: 1, short: 0.25, essay: 1 },
      openAt: 0, closeAt: 0,
    };
  }
  function normSettings(s) {
    var d = defaultSettings();
    s = s || {};
    Object.keys(d).forEach(function (k) { if (s[k] === undefined) s[k] = d[k]; });
    s.points = s.points || {};
    Object.keys(d.points).forEach(function (k) {
      var v = parseFloat(s.points[k]);
      s.points[k] = isNaN(v) || v < 0 ? d.points[k] : v;
    });
    s.duration = Math.max(1, Math.min(600, parseInt(s.duration, 10) || d.duration));
    s.maxAttempts = Math.max(1, Math.min(100, parseInt(s.maxAttempts, 10) || 1));
    s.openAt = +s.openAt || 0;
    s.closeAt = +s.closeAt || 0;
    return s;
  }

  // Bản đề gửi cho học sinh: bỏ đáp án
  function studentView(test) {
    var t = {
      code: test.code, title: test.title, note: test.note || '', settings: clone(test.settings),
      sections: clone(test.sections || []), count: questionCount(test),
    };
    eachQuestion(t, function (q) {
      delete q.answer; delete q.marks;
      (q.options || []).forEach(function (o) { delete o.correct; });
    });
    return t;
  }

  // ---------- Chấm điểm ----------
  function normShort(s) {
    return String(s == null ? '' : s).normalize('NFC').toLowerCase().replace(/\s+/g, '').replace(/,/g, '.').replace(/^\+/, '');
  }
  function shortMatch(given, answer) {
    var g = normShort(given);
    if (!g) return false;
    var alts = String(answer || '').split(/[;|]|\s+hoặc\s+/i).map(normShort).filter(Boolean);
    for (var i = 0; i < alts.length; i++) {
      var a = alts[i];
      if (g === a) return true;
      if (/^-?\d*\.?\d+$/.test(g) && /^-?\d*\.?\d+$/.test(a) && Math.abs(parseFloat(g) - parseFloat(a)) < 1e-9) return true;
    }
    return false;
  }
  function correctText(q) {
    if (q.type === 'mcq') {
      for (var i = 0; i < q.options.length; i++) if (q.options[i].correct) return String.fromCharCode(65 + i);
      return '?';
    }
    if (q.type === 'tf') return q.options.map(function (o) { return o.correct ? 'Đ' : 'S'; }).join('');
    if (q.type === 'short') return q.answer || '';
    return '';
  }

  /** answers: { [id]: số (mcq) | [true/false/null] (tf) | chuỗi (short, essay) } */
  function grade(test, answers, essayScores) {
    var P = test.settings.points;
    answers = answers || {};
    essayScores = essayScores || {};
    var detail = [];
    var raw = 0, max = 0, pending = 0, no = 0;
    eachQuestion(test, function (q, s, si) {
      no++;
      var a = answers[q.id];
      var d = { id: q.id, no: no, sec: si, type: q.type, pts: 0, max: 0, ok: false, given: a == null ? null : a, key: correctText(q) };
      if (q.type === 'mcq') {
        d.max = P.mcq;
        var ci = -1;
        q.options.forEach(function (o, i) { if (o.correct) ci = i; });
        d.ok = a !== null && a !== undefined && a !== '' && +a === ci;
        d.pts = d.ok ? P.mcq : 0;
      } else if (q.type === 'tf') {
        d.max = P.tf;
        var n = q.options.length, k = 0;
        var arr = Array.isArray(a) ? a : [];
        q.options.forEach(function (o, i) { if (arr[i] === true || arr[i] === false) { if (arr[i] === !!o.correct) k++; } });
        d.items = k;
        d.ok = k === n && n > 0;
        d.pts = n === 4 ? TF_TABLE[k] * P.tf : (n ? (k / n) * P.tf : 0);
      } else if (q.type === 'short') {
        d.max = P.short;
        d.ok = shortMatch(a, q.answer);
        d.pts = d.ok ? P.short : 0;
      } else {
        d.max = P.essay;
        var es = essayScores[q.id];
        if (es === undefined || es === null || es === '') { d.pending = true; pending++; }
        else { d.pts = Math.max(0, Math.min(P.essay, +es || 0)); d.ok = d.pts >= P.essay; }
      }
      d.pts = round2(d.pts);
      raw += d.pts; max += d.max;
      detail.push(d);
    });
    var score = test.settings.scale10 ? (max ? raw * 10 / max : 0) : raw;
    return { raw: round2(raw), max: round2(max), score: round2(score), outOf: test.settings.scale10 ? 10 : round2(max), pending: pending, detail: detail };
  }

  function cleanAnswers(test, answers) {
    var out = {};
    answers = answers || {};
    eachQuestion(test, function (q) {
      var a = answers[q.id];
      if (a === undefined || a === null) return;
      if (q.type === 'mcq') { var n = parseInt(a, 10); if (n >= 0 && n < q.options.length) out[q.id] = n; }
      else if (q.type === 'tf') {
        if (Array.isArray(a)) out[q.id] = q.options.map(function (_, i) { return a[i] === true ? true : a[i] === false ? false : null; });
      } else out[q.id] = String(a).slice(0, q.type === 'short' ? 200 : MAX_TEXT);
    });
    return out;
  }

  function resultFor(test, att, full) {
    var r = { ok: true, submitted: true, late: !!att.late, submittedAt: att.submittedAt, name: att.name, cls: att.cls };
    if (full || test.settings.showScore) {
      r.score = att.score; r.outOf = att.outOf; r.pending = att.pending;
      r.correct = (att.detail || []).filter(function (d) { return d.ok; }).length;
      r.total = (att.detail || []).length;
    }
    if (full || test.settings.showAnswers) r.detail = att.detail;
    return r;
  }

  function finalize(test, att, answers, tabs, now) {
    att.answers = cleanAnswers(test, answers || att.answers);
    if (tabs !== undefined) att.tabs = Math.max(att.tabs || 0, +tabs || 0);
    var g = grade(test, att.answers, att.essay);
    att.score = g.score; att.outOf = g.outOf; att.raw = g.raw; att.max = g.max; att.pending = g.pending; att.detail = g.detail;
    att.status = 'done';
    att.submittedAt = now;
    att.late = now > att.startedAt + test.settings.duration * 60000 + GRACE_MS;
    return att;
  }

  function isExpired(test, att, now) {
    return now > att.startedAt + test.settings.duration * 60000 + GRACE_MS;
  }

  function checkWindow(test, now) {
    if (!test.open) throw err('Bài kiểm tra này đang đóng. Hãy hỏi giáo viên.');
    var s = test.settings;
    if (s.openAt && now < s.openAt) throw err('Chưa đến giờ làm bài. Bài mở lúc ' + fmtTime(s.openAt) + '.');
    if (s.closeAt && now > s.closeAt) throw err('Đã hết thời hạn làm bài (đóng lúc ' + fmtTime(s.closeAt) + ').');
  }
  function fmtTime(ms) {
    var d = new Date(ms + 7 * 3600000); // giờ Việt Nam
    function p(n) { return (n < 10 ? '0' : '') + n; }
    return p(d.getUTCHours()) + ':' + p(d.getUTCMinutes()) + ' ngày ' + p(d.getUTCDate()) + '/' + p(d.getUTCMonth() + 1) + '/' + d.getUTCFullYear();
  }

  function testSummary(t, attempts) {
    var done = attempts.filter(function (a) { return a.status === 'done'; });
    return {
      code: t.code, title: t.title, open: !!t.open, createdAt: t.createdAt, updatedAt: t.updatedAt,
      count: questionCount(t), settings: t.settings, submitted: done.length,
      doing: attempts.filter(function (a) { return a.status === 'doing'; }).length,
    };
  }

  function getPw(opt) { return (opt.pw && opt.pw.get()) || ''; }
  function requireTeacher(p, opt) {
    if (opt.demo) return;
    var pw = getPw(opt);
    if (!pw) throw err('Máy chủ chưa có mật khẩu. Hãy gõ mật khẩu rồi bấm Kết nối trên trang Kiểm tra online để đặt mật khẩu.');
    if (String(p.password || '') !== pw) throw err('Sai mật khẩu giáo viên.');
  }
  function checkNewPw(v) {
    v = String(v == null ? '' : v);
    if (v.length < 4) throw err('Mật khẩu cần ít nhất 4 ký tự.');
    if (v.length > 100) throw err('Mật khẩu quá dài.');
    return v;
  }

  // ---------- Xử lý yêu cầu ----------
  function handle(action, p, store, opt) {
    opt = opt || {};
    p = p || {};
    var now = opt.now || Date.now();
    var test, att, list;
    switch (action) {
      case 'ping':
        return { ok: true, version: VERSION, serverNow: now, needPassword: !opt.demo && !getPw(opt) };

      // ===== Học sinh =====
      case 'getTest': {
        test = store.getTest(String(p.code || '').toUpperCase().trim());
        if (!test) throw err('Không tìm thấy bài kiểm tra có mã "' + (p.code || '') + '". Hãy kiểm tra lại mã.');
        checkWindow(test, now);
        return { ok: true, test: studentView(test), serverNow: now };
      }
      case 'start': {
        test = store.getTest(String(p.code || '').toUpperCase().trim());
        if (!test) throw err('Không tìm thấy bài kiểm tra.');
        checkWindow(test, now);
        var name = String(p.name || '').replace(/\s+/g, ' ').trim().slice(0, 80);
        var cls = String(p.cls || '').replace(/\s+/g, ' ').trim().slice(0, 30);
        if (name.length < 2) throw err('Hãy nhập họ và tên.');
        if (test.settings.requireClass && !cls) throw err('Hãy nhập lớp.');
        var key = nameKey(name, cls);
        return store.withLock(function () {
          var mine = store.findAttempts(test.code, key);
          var doing = null;
          mine.forEach(function (a) {
            if (a.status !== 'doing') return;
            if (isExpired(test, a, now)) { finalize(test, a, a.answers, undefined, a.startedAt + test.settings.duration * 60000); a.autoClosed = true; store.updateAttempt(a); store.recordResult(test, a); }
            else if (!doing) doing = a;
          });
          if (doing) {
            if (p.resumeId !== doing.id) {
              // Cùng họ tên + lớp đang làm bài trên một máy khác
              if (!p.confirmResume) {
                var e2 = err('Họ tên "' + doing.name + '" (lớp ' + (doing.cls || '—') + ') đang làm bài trên một máy khác, bắt đầu lúc ' + fmtTime(doing.startedAt) +
                  '. Nếu đúng là em vừa đổi máy, bấm "Tiếp tục bài đang làm". Nếu là bạn khác trùng tên, hãy thêm chữ để phân biệt (ví dụ: Nguyễn Văn An B).');
                e2.code = 'needConfirm';
                throw e2;
              }
              doing.devices = (doing.devices || 1) + 1;
              store.updateAttempt(doing);
            }
            return { ok: true, resumed: true, attemptId: doing.id, seed: doing.seed, startedAt: doing.startedAt, serverNow: now, answers: doing.answers || {}, tabs: doing.tabs || 0 };
          }
          var used = mine.filter(function (a) { return a.status === 'done'; }).length;
          if (used >= test.settings.maxAttempts) {
            throw err(test.settings.maxAttempts === 1 ? 'Em đã nộp bài kiểm tra này rồi. Nếu cần làm lại, hãy báo giáo viên.' : 'Em đã làm hết ' + test.settings.maxAttempts + ' lượt cho phép.');
          }
          att = { id: newId(), code: test.code, name: name, cls: cls, key: key, seed: newId(), startedAt: now, status: 'doing', answers: {}, tabs: 0, attemptNo: used + 1 };
          store.addAttempt(att);
          return { ok: true, attemptId: att.id, seed: att.seed, startedAt: now, serverNow: now, answers: {}, tabs: 0, attemptNo: att.attemptNo };
        });
      }
      case 'save': {
        att = store.getAttempt(String(p.attemptId || ''));
        if (!att) throw err('Không tìm thấy lượt làm bài.');
        if (att.status !== 'doing') return { ok: true, done: true };
        test = store.getTest(att.code);
        if (!test) throw err('Bài kiểm tra đã bị xóa.');
        att.answers = cleanAnswers(test, p.answers);
        att.tabs = Math.max(att.tabs || 0, +p.tabs || 0);
        att.savedAt = now;
        store.updateAttempt(att);
        return { ok: true, serverNow: now };
      }
      case 'submit': {
        return store.withLock(function () {
          att = store.getAttempt(String(p.attemptId || ''));
          if (!att) throw err('Không tìm thấy lượt làm bài.');
          test = store.getTest(att.code);
          if (!test) throw err('Bài kiểm tra đã bị xóa.');
          if (att.status !== 'done') {
            finalize(test, att, p.answers, p.tabs, now);
            store.updateAttempt(att);
            store.recordResult(test, att);
          }
          return resultFor(test, att, false);
        });
      }

      // ===== Giáo viên =====
      case 'login':
        requireTeacher(p, opt);
        return { ok: true };
      case 'setPassword': {
        // Lần đầu (chưa có mật khẩu): đặt luôn. Về sau: phải đúng mật khẩu cũ.
        if (opt.demo) return { ok: true };
        var np = checkNewPw(p.newPassword);
        return store.withLock(function () {
          if (getPw(opt)) requireTeacher(p, opt);
          opt.pw.set(np);
          return { ok: true };
        });
      }
      case 'listTests': {
        requireTeacher(p, opt);
        var all = store.listAttemptsAll();
        list = store.listTests().map(function (t) {
          return testSummary(t, all.filter(function (a) { return a.code === t.code; }));
        });
        list.sort(function (a, b) { return (b.createdAt || 0) - (a.createdAt || 0); });
        return { ok: true, tests: list };
      }
      case 'getFullTest': {
        requireTeacher(p, opt);
        test = store.getTest(String(p.code || ''));
        if (!test) throw err('Không tìm thấy bài kiểm tra.');
        return { ok: true, test: test };
      }
      case 'saveTest': {
        requireTeacher(p, opt);
        var t = p.test || {};
        if (!t.sections || !t.sections.length) throw err('Đề chưa có câu hỏi.');
        var n = questionCount(t);
        if (!n) throw err('Đề chưa có câu hỏi.');
        var old = t.code ? store.getTest(t.code) : null;
        var rec = {
          code: old ? old.code : newCode(function (c) { return !!store.getTest(c); }),
          title: String(t.title || 'Bài kiểm tra').slice(0, 200),
          note: String(t.note || '').slice(0, 2000),
          settings: normSettings(t.settings),
          sections: t.sections,
          source: String(t.source || ''),
          open: old ? old.open : t.open !== false,
          createdAt: old ? old.createdAt : now,
          updatedAt: now,
        };
        // kiểm tra đáp án
        var missing = [];
        var no = 0;
        eachQuestion(rec, function (q) {
          no++;
          if (q.type === 'mcq' && !q.options.some(function (o) { return o.correct; })) missing.push(no);
          if (q.type === 'short' && !q.answer) missing.push(no);
        });
        store.saveTest(rec);
        return { ok: true, code: rec.code, count: n, missing: missing };
      }
      case 'setOpen': {
        requireTeacher(p, opt);
        test = store.getTest(String(p.code || ''));
        if (!test) throw err('Không tìm thấy bài kiểm tra.');
        test.open = !!p.open;
        store.saveTest(test);
        return { ok: true, open: test.open };
      }
      case 'deleteTest': {
        requireTeacher(p, opt);
        store.deleteTest(String(p.code || ''));
        return { ok: true };
      }
      case 'getResults': {
        requireTeacher(p, opt);
        test = store.getTest(String(p.code || ''));
        if (!test) throw err('Không tìm thấy bài kiểm tra.');
        list = store.listAttempts(test.code).filter(function (a) { return a.status !== 'deleted'; });
        // bài đang làm đã quá giờ: tự thu
        list.forEach(function (a) {
          if (a.status === 'doing' && isExpired(test, a, now)) {
            store.withLock(function () {
              var cur = store.getAttempt(a.id);
              if (cur && cur.status === 'doing') {
                finalize(test, cur, cur.answers, undefined, cur.startedAt + test.settings.duration * 60000);
                cur.autoClosed = true;
                store.updateAttempt(cur); store.recordResult(test, cur);
                Object.keys(cur).forEach(function (k) { a[k] = cur[k]; });
              }
            });
          }
        });
        return { ok: true, test: test, attempts: list, serverNow: now };
      }
      case 'setEssay': {
        requireTeacher(p, opt);
        return store.withLock(function () {
          att = store.getAttempt(String(p.attemptId || ''));
          if (!att) throw err('Không tìm thấy bài làm.');
          test = store.getTest(att.code);
          att.essay = att.essay || {};
          Object.keys(p.scores || {}).forEach(function (id) {
            var v = p.scores[id];
            if (v === '' || v === null || v === undefined) delete att.essay[id];
            else att.essay[id] = Math.max(0, Math.min(test.settings.points.essay, parseFloat(String(v).replace(',', '.')) || 0));
          });
          var g = grade(test, att.answers, att.essay);
          att.score = g.score; att.outOf = g.outOf; att.raw = g.raw; att.max = g.max; att.pending = g.pending; att.detail = g.detail;
          store.updateAttempt(att);
          store.recordResult(test, att);
          return { ok: true, attempt: att };
        });
      }
      case 'deleteAttempt': {
        requireTeacher(p, opt);
        return store.withLock(function () {
          att = store.getAttempt(String(p.attemptId || ''));
          if (!att) throw err('Không tìm thấy bài làm.');
          att.status = 'deleted';
          store.updateAttempt(att);
          test = store.getTest(att.code);
          if (test) store.recordResult(test, att);
          return { ok: true };
        });
      }
      default:
        throw err('Yêu cầu không hợp lệ: ' + action);
    }
  }

  function safeHandle(action, p, store, opt) {
    try {
      return handle(action, p, store, opt);
    } catch (e) {
      var r = { ok: false, error: e && e.userMessage ? e.message : 'Lỗi máy chủ: ' + (e && e.message ? e.message : e) };
      if (e && e.code) r.code = e.code;
      if (e && e.busy || !(e && e.userMessage)) r.retry = true;
      return r;
    }
  }

  return {
    VERSION: VERSION, handle: safeHandle, grade: grade, studentView: studentView, shortMatch: shortMatch,
    normSettings: normSettings, defaultSettings: defaultSettings, eachQuestion: eachQuestion,
    questionCount: questionCount, correctText: correctText, nameKey: nameKey, fmtTime: fmtTime,
  };
})();

/* ------------------------- Lưu trữ bằng Google Sheets ------------------------- */
var SheetStore = (function () {
  var CHUNK = 45000;           // mỗi ô Google Sheets tối đa 50 000 ký tự
  var T_SHEET = 'DeThi', A_SHEET = 'BaiLam';
  var T_HEAD = ['Mã đề', 'Tên bài', 'Đang mở', 'Số câu', 'Tạo lúc', 'Cập nhật', 'Dữ liệu (không sửa tay)'];
  var A_HEAD = ['ID', 'Mã đề', 'Họ tên', 'Lớp', 'Khóa', 'Trạng thái', 'Bắt đầu', 'Nộp lúc', 'Điểm', 'Dữ liệu (không sửa tay)'];
  var T_DATA = 7, A_DATA = 10;
  var cacheT = {};

  function ss() { return SpreadsheetApp.getActiveSpreadsheet(); }
  function sheet(name, head) {
    var sh = ss().getSheetByName(name);
    if (!sh) {
      sh = ss().insertSheet(name);
      sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold');
      sh.setFrozenRows(1);
    }
    return sh;
  }
  function split(json) {
    var out = [];
    for (var i = 0; i < json.length; i += CHUNK) out.push(json.slice(i, i + CHUNK));
    return out.length ? out : [''];
  }
  function joinRow(row, from) {
    var s = '';
    for (var i = from - 1; i < row.length; i++) { if (row[i] === '' || row[i] === null) break; s += row[i]; }
    return s;
  }
  function findRow(sh, value) {
    if (sh.getLastRow() < 2) return 0;
    var f = sh.getRange(2, 1, sh.getLastRow() - 1, 1).createTextFinder(value).matchEntireCell(true).findNext();
    return f ? f.getRow() : 0;
  }
  function writeRow(sh, r, fixed, json, dataCol) {
    var parts = split(json);
    var old = r ? sh.getLastColumn() : 0;
    var row = fixed.concat(parts);
    if (r) {
      sh.getRange(r, 1, 1, row.length).setValues([row]);
      if (old > row.length) sh.getRange(r, row.length + 1, 1, old - row.length).clearContent();
    } else {
      r = sh.getLastRow() + 1;
      sh.getRange(r, 1, 1, row.length).setValues([row]);
    }
    return r;
  }
  function readRow(sh, r, dataCol) {
    var row = sh.getRange(r, 1, 1, sh.getLastColumn()).getValues()[0];
    return JSON.parse(joinRow(row, dataCol));
  }
  function cache() { try { return CacheService.getScriptCache(); } catch (e) { return null; } }

  var store = {
    getTest: function (code) {
      if (!code) return null;
      if (cacheT[code]) return cacheT[code];
      var c = cache(), hit = c && c.get('t_' + code);
      if (hit) return (cacheT[code] = JSON.parse(hit));
      var sh = sheet(T_SHEET, T_HEAD);
      var r = findRow(sh, code);
      if (!r) return null;
      var t = readRow(sh, r, T_DATA);
      var json = JSON.stringify(t);
      if (c && json.length < 95000) try { c.put('t_' + code, json, 21600); } catch (e) { /* bỏ qua */ }
      return (cacheT[code] = t);
    },
    saveTest: function (t) {
      var sh = sheet(T_SHEET, T_HEAD);
      var r = findRow(sh, t.code);
      writeRow(sh, r, [t.code, t.title, t.open ? 'Có' : 'Không', KT.questionCount(t), new Date(t.createdAt), new Date(t.updatedAt || t.createdAt)], JSON.stringify(t), T_DATA);
      delete cacheT[t.code];
      var c = cache(); if (c) c.remove('t_' + t.code);
    },
    deleteTest: function (code) {
      var sh = sheet(T_SHEET, T_HEAD);
      var r = findRow(sh, code);
      if (r) sh.deleteRow(r);
      delete cacheT[code];
      var c = cache(); if (c) c.remove('t_' + code);
      var kq = ss().getSheetByName('KQ_' + code);
      if (kq) ss().deleteSheet(kq);
      var ash = sheet(A_SHEET, A_HEAD);
      if (ash.getLastRow() >= 2) {
        var codes = ash.getRange(2, 2, ash.getLastRow() - 1, 1).getValues();
        for (var i = codes.length - 1; i >= 0; i--) if (codes[i][0] === code) ash.deleteRow(i + 2);
      }
    },
    listTests: function () {
      var sh = sheet(T_SHEET, T_HEAD);
      if (sh.getLastRow() < 2) return [];
      var rows = sh.getRange(2, 1, sh.getLastRow() - 1, sh.getLastColumn()).getValues();
      return rows.filter(function (r) { return r[0]; }).map(function (r) {
        try { return JSON.parse(joinRow(r, T_DATA)); } catch (e) { return null; }
      }).filter(Boolean);
    },
    getAttempt: function (id) {
      if (!id) return null;
      var sh = sheet(A_SHEET, A_HEAD);
      var r = findRow(sh, id);
      return r ? readRow(sh, r, A_DATA) : null;
    },
    addAttempt: function (a) {
      var sh = sheet(A_SHEET, A_HEAD);
      writeRow(sh, 0, fixedA(a), JSON.stringify(a), A_DATA);
    },
    updateAttempt: function (a) {
      var sh = sheet(A_SHEET, A_HEAD);
      var r = findRow(sh, a.id);
      writeRow(sh, r, fixedA(a), JSON.stringify(a), A_DATA);
    },
    findAttempts: function (code, key) {
      return this.listAttempts(code, key);
    },
    listAttempts: function (code, key) {
      var sh = sheet(A_SHEET, A_HEAD);
      if (sh.getLastRow() < 2) return [];
      var n = sh.getLastRow() - 1;
      var meta = sh.getRange(2, 1, n, 5).getValues();
      var want = [];
      meta.forEach(function (m, i) { if (m[1] === code && (!key || m[4] === key)) want.push(i + 2); });
      if (!want.length) return [];
      var rows = sh.getRange(2, 1, n, sh.getLastColumn()).getValues();
      return want.map(function (r) { try { return JSON.parse(joinRow(rows[r - 2], A_DATA)); } catch (e) { return null; } }).filter(Boolean);
    },
    listAttemptsAll: function () {
      var sh = sheet(A_SHEET, A_HEAD);
      if (sh.getLastRow() < 2) return [];
      return sh.getRange(2, 1, sh.getLastRow() - 1, 6).getValues().map(function (r) {
        return { code: r[1], status: r[5] === 'Đã nộp' ? 'done' : r[5] === 'Đang làm' ? 'doing' : 'deleted' };
      });
    },
    recordResult: function (t, a) {
      // Bảng kết quả dễ đọc cho giáo viên: sheet "KQ_<mã đề>"
      var name = 'KQ_' + t.code;
      var head = ['Họ và tên', 'Lớp', 'Điểm', 'Thang điểm', 'Số câu đúng', 'Bắt đầu', 'Nộp lúc', 'Thời gian làm (phút)', 'Số lần rời trang', 'Ghi chú', 'ID'];
      var sh = ss().getSheetByName(name);
      if (!sh) {
        sh = ss().insertSheet(name);
        sh.getRange(1, 1, 1, head.length).setValues([head]).setFontWeight('bold');
        sh.setFrozenRows(1);
        sh.getRange(1, 1).setNote(t.title);
      }
      var r = 0;
      if (sh.getLastRow() >= 2) {
        var f = sh.getRange(2, 11, sh.getLastRow() - 1, 1).createTextFinder(a.id).matchEntireCell(true).findNext();
        r = f ? f.getRow() : 0;
      }
      if (a.status === 'deleted') { if (r) sh.deleteRow(r); return; }
      var notes = [];
      if (a.late) notes.push('Nộp trễ');
      if (a.autoClosed) notes.push('Hết giờ, máy chủ tự thu');
      if (a.pending) notes.push('Còn ' + a.pending + ' câu tự luận chưa chấm');
      if (a.attemptNo > 1) notes.push('Lượt ' + a.attemptNo);
      var row = [a.name, a.cls, a.score, a.outOf, (a.detail || []).filter(function (d) { return d.ok; }).length + '/' + (a.detail || []).length,
        new Date(a.startedAt), new Date(a.submittedAt), Math.round((a.submittedAt - a.startedAt) / 6000) / 10, a.tabs || 0, notes.join('; '), a.id];
      if (r) sh.getRange(r, 1, 1, row.length).setValues([row]);
      else sh.appendRow(row);
    },
    withLock: function (fn) {
      var lock = LockService.getScriptLock();
      if (!lock.tryLock(28000)) throw Object.assign(new Error('Máy chủ đang bận, đang thử lại…'), { userMessage: true, busy: true });
      try { return fn(); } finally { lock.releaseLock(); }
    },
  };
  function fixedA(a) {
    var st = a.status === 'done' ? 'Đã nộp' : a.status === 'doing' ? 'Đang làm' : 'Đã xóa';
    return [a.id, a.code, a.name, a.cls, a.key, st, new Date(a.startedAt), a.submittedAt ? new Date(a.submittedAt) : '', a.score == null ? '' : a.score];
  }
  return store;
})();

/* ------------------------- Mật khẩu giáo viên (lưu trong Thuộc tính tập lệnh) ------------------------- */
var PwStore = {
  get: function () { return PropertiesService.getScriptProperties().getProperty('KT_MAT_KHAU') || ''; },
  set: function (v) { PropertiesService.getScriptProperties().setProperty('KT_MAT_KHAU', v); },
};

/* ------------------------- Điểm vào của ứng dụng web ------------------------- */
function respond_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
function doPost(e) {
  var body = {};
  try { body = JSON.parse((e && e.postData && e.postData.contents) || '{}'); } catch (x) { return respond_({ ok: false, error: 'Dữ liệu gửi lên không hợp lệ.' }); }
  return respond_(KT.handle(body.action, body, SheetStore, { pw: PwStore }));
}
function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.action === 'ping' || p.action === 'getTest') return respond_(KT.handle(p.action, p, SheetStore, { pw: PwStore }));
  return HtmlService.createHtmlOutput('<meta charset="utf-8"><h2>Máy chủ Kiểm tra online đang chạy ✔</h2><p>Hãy sao chép địa chỉ trang này (kết thúc bằng /exec) và dán vào mục <b>Kết nối máy chủ</b> trên trang Kiểm tra online.</p>');
}
// Chạy hàm này một lần trong trình soạn thảo Apps Script nếu muốn kiểm tra quyền truy cập.
function kiemTra() {
  SheetStore.listTests();
  Logger.log('Máy chủ hoạt động bình thường. Mật khẩu giáo viên: ' + (PwStore.get() ? 'đã đặt' : 'chưa đặt (đặt trên trang Kiểm tra online, bấm Kết nối)'));
}
// Quên mật khẩu: chọn hàm này ở thanh trên rồi bấm Chạy. Sau đó đặt mật khẩu mới trên trang Kiểm tra online.
function xoaMatKhau() {
  PropertiesService.getScriptProperties().deleteProperty('KT_MAT_KHAU');
  Logger.log('Đã xóa mật khẩu. Vào trang Kiểm tra online, gõ mật khẩu mới và bấm Kết nối.');
}
if (typeof module !== 'undefined' && module.exports) module.exports = { KT: KT };

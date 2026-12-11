/* Chạy: node --test kiem-tra/tests/ */
'use strict';
const test = require('node:test');
const assert = require('node:assert');
const X = require('../../xao-de/core.js');
const { makeGas } = require('./gas-mock.js');

const PW = 'matkhau123';
const SRC = `[PHẦN I] Trắc nghiệm
Câu 1. Một cộng một bằng
A. 1
*B. 2
C. 3
D. 4
Câu 2. Chọn đúng
A. Sai
B. Sai
C. Sai
D. Cả A, B, C đều sai
Đáp án: D
[PHẦN II] Đúng sai
Câu 1. Xét các ý
a) Ý a (Đ)
b) Ý b (S)
c) Ý c (Đ)
d) Ý d (S)
[PHẦN III] Trả lời ngắn
Câu 1. Tính 1,5 + 1
Đáp án: 2,5
[TỰ LUẬN]
Câu 1. Viết gì đó.`;

function setup() {
  const g = makeGas();
  let clock = Date.UTC(2026, 11, 8, 2, 0, 0);
  // đồng hồ giả: thay Date.now trong ngữ cảnh
  g.ctx.__now = () => clock;
  vm(g, 'Date.now = function () { return __now(); };');
  const call = (action, data) => {
    const e = { postData: { contents: JSON.stringify(Object.assign({ action }, data || {})) } };
    return JSON.parse(g.ctx.doPost(e).content);
  };
  assert.ok(call('setPassword', { newPassword: PW }).ok);
  return { g, call, tick: (ms) => (clock += ms), now: () => clock };
}
function vm(g, code) { require('vm').runInContext(code, g.ctx); }

function sections() { return X.parseExam(SRC).sections; }
function ids(secs) {
  const out = {};
  secs.forEach((s) => s.units.forEach((u) => (u.kind === 'group' ? u.questions : [u.question]).forEach((q) => (out[s.type + q.origNo] = q.id))));
  return out;
}

test('cần mật khẩu, tạo đề, học sinh không thấy đáp án', () => {
  const { call } = setup();
  assert.equal(call('ping').needPassword, false);
  assert.equal(call('listTests', { password: 'sai' }).ok, false);
  const r = call('saveTest', { password: PW, test: { title: 'KT thử', sections: sections(), settings: { duration: 10 } } });
  assert.ok(r.ok, r.error);
  assert.equal(r.count, 5);
  assert.deepEqual(r.missing, []);
  const g = call('getTest', { code: r.code.toLowerCase() });
  assert.ok(g.ok, g.error);
  const json = JSON.stringify(g.test);
  assert.ok(!/"correct"/.test(json), 'không lộ correct');
  assert.ok(!/"answer"/.test(json), 'không lộ answer');
  assert.ok(!/"source"/.test(json));
  const list = call('listTests', { password: PW });
  assert.equal(list.tests.length, 1);
});

test('làm bài, tự lưu, nộp, chấm điểm đúng quy chế', () => {
  const { call, tick } = setup();
  const secs = sections();
  const id = ids(secs);
  const { code } = call('saveTest', { password: PW, test: { title: 'KT', sections: secs, settings: { duration: 10, showScore: true, showAnswers: true } } });
  assert.equal(call('start', { code, name: 'A', cls: '10A1' }).ok, false); // tên quá ngắn
  assert.equal(call('start', { code, name: 'Nguyễn Văn An', cls: '' }).ok, false); // thiếu lớp
  const s = call('start', { code, name: 'Nguyễn  Văn An', cls: '10A1' });
  assert.ok(s.ok, s.error);
  tick(60000);
  const ans = {};
  ans[id.mcq1] = 1; // đúng (B)
  ans[id.mcq2] = 0; // sai
  ans[id.tf1] = [true, false, false, null]; // 2 ý đúng => 0.25
  ans[id.short1] = ' 2.5 '; // đúng (2,5)
  ans[id.essay1] = 'Bài tự luận';
  assert.ok(call('save', { attemptId: s.attemptId, answers: ans, tabs: 2 }).ok);
  // vào lại cùng máy => tiếp tục, giữ đáp án
  const again = call('start', { code, name: 'nguyễn văn an', cls: '10a1', resumeId: s.attemptId });
  assert.ok(again.resumed);
  assert.equal(again.attemptId, s.attemptId);
  assert.equal(again.answers[id.mcq1], 1);
  // máy khác => phải xác nhận
  const other = call('start', { code, name: 'Nguyễn Văn An', cls: '10A1' });
  assert.equal(other.ok, false);
  assert.equal(other.code, 'needConfirm');
  assert.ok(call('start', { code, name: 'Nguyễn Văn An', cls: '10A1', confirmResume: true }).resumed);

  const sub = call('submit', { attemptId: s.attemptId, answers: ans, tabs: 3 });
  assert.ok(sub.ok, sub.error);
  // thô: 0.25 + 0 + 0.25 + 0.25 + tự luận chưa chấm = 0.75 / max 0.25*2 + 1 + 0.25 + 1 = 2.75
  assert.equal(sub.pending, 1);
  assert.equal(sub.score, Math.round(0.75 * 10 / 2.75 * 100) / 100);
  assert.equal(sub.correct, 2);
  assert.ok(Array.isArray(sub.detail));
  // nộp lại không đổi gì
  const sub2 = call('submit', { attemptId: s.attemptId, answers: {} });
  assert.equal(sub2.score, sub.score);
  // hết lượt
  const s3 = call('start', { code, name: 'Nguyễn Văn An', cls: '10A1' });
  assert.equal(s3.ok, false);
  assert.match(s3.error, /nộp bài/);

  // giáo viên chấm tự luận
  const es = call('setEssay', { password: PW, attemptId: s.attemptId, scores: { [id.essay1]: '0,5' } });
  assert.ok(es.ok, es.error);
  assert.equal(es.attempt.pending, 0);
  assert.equal(es.attempt.score, Math.round(1.25 * 10 / 2.75 * 100) / 100);

  const res = call('getResults', { password: PW, code });
  assert.equal(res.attempts.length, 1);
  assert.equal(res.attempts[0].tabs, 3);

  // cho làm lại
  assert.ok(call('deleteAttempt', { password: PW, attemptId: s.attemptId }).ok);
  assert.ok(call('start', { code, name: 'Nguyễn Văn An', cls: '10A1' }).ok);
});

test('ẩn điểm khi giáo viên không cho xem; bài đóng; hết giờ tự thu', () => {
  const { call, tick, g } = setup();
  const { code } = call('saveTest', { password: PW, test: { title: 'KT', sections: sections(), settings: { duration: 5, showScore: false } } });
  const s = call('start', { code, name: 'Trần Thị Bình', cls: '10A2' });
  call('save', { attemptId: s.attemptId, answers: {}, tabs: 0 });
  tick(8 * 60000); // quá 5 phút + 2 phút ân hạn
  const res = call('getResults', { password: PW, code });
  assert.equal(res.attempts[0].status, 'done');
  assert.ok(res.attempts[0].autoClosed);
  const sub = call('submit', { attemptId: s.attemptId, answers: {} });
  assert.ok(sub.ok);
  assert.equal(sub.score, undefined);
  assert.equal(sub.detail, undefined);
  // sheet kết quả dễ đọc
  const kq = g.ss.getSheetByName('KQ_' + code);
  assert.ok(kq);
  assert.equal(kq.getLastRow(), 2);
  assert.equal(kq.data[1][0], 'Trần Thị Bình');
  // đóng bài
  call('setOpen', { password: PW, code, open: false });
  assert.equal(call('getTest', { code }).ok, false);
  assert.equal(call('start', { code, name: 'Lê Văn Cường', cls: '10A2' }).ok, false);
});

test('đề lớn (hình ảnh) được chia nhiều ô, xóa đề', () => {
  const { call, g } = setup();
  const secs = sections();
  secs[0].units[0].question.stem += '\n![](data:image/png;base64,' + 'A'.repeat(200000) + ')';
  const r = call('saveTest', { password: PW, test: { title: 'Đề có hình', sections: secs } });
  assert.ok(r.ok, r.error);
  const t = call('getTest', { code: r.code });
  assert.ok(t.ok, t.error);
  assert.ok(t.test.sections[0].units[0].question.stem.length > 200000);
  // sửa đề nhỏ lại: các ô thừa được xóa
  const r2 = call('saveTest', { password: PW, test: { code: r.code, title: 'Đề nhỏ', sections: sections() } });
  assert.equal(r2.code, r.code);
  g.cache.clear();
  const t2 = call('getFullTest', { password: PW, code: r.code });
  assert.equal(t2.test.title, 'Đề nhỏ');
  assert.ok(call('deleteTest', { password: PW, code: r.code }).ok);
  assert.equal(call('getTest', { code: r.code }).ok, false);
});

test('chấm câu trả lời ngắn', () => {
  const { g } = setup();
  const m = (a, b) => g.ctx.KT.shortMatch(a, b);
  assert.ok(m('2,5', '2.5'));
  assert.ok(m('2.50', '2,5'));
  assert.ok(m(' 0,5 ', '1/2; 0,5'));
  assert.ok(m('1/2', '1/2; 0,5'));
  assert.ok(m('Hà Nội', 'hà nội'));
  assert.ok(!m('', '0'));
  assert.ok(!m('3', '2,5'));
  assert.ok(m('-1', '-1'));
});

test('đặt và đổi mật khẩu trên trang, không cần sửa mã', () => {
  const g = makeGas();
  const call = (action, data) => JSON.parse(g.ctx.doPost({ postData: { contents: JSON.stringify(Object.assign({ action }, data || {})) } }).content);
  assert.equal(call('ping').needPassword, true);
  const r = call('listTests', { password: '' });
  assert.equal(r.ok, false);
  assert.match(r.error, /chưa có mật khẩu/);
  assert.equal(call('setPassword', { newPassword: '12' }).ok, false);
  assert.ok(call('setPassword', { newPassword: 'mk-dau-tien' }).ok);
  assert.equal(call('ping').needPassword, false);
  assert.ok(call('login', { password: 'mk-dau-tien' }).ok);
  // Đã có mật khẩu: người khác không đặt đè được
  assert.equal(call('setPassword', { newPassword: 'hack1234' }).ok, false);
  assert.equal(call('setPassword', { password: 'sai', newPassword: 'hack1234' }).ok, false);
  assert.ok(call('setPassword', { password: 'mk-dau-tien', newPassword: 'mk-moi' }).ok);
  assert.equal(call('login', { password: 'mk-dau-tien' }).ok, false);
  assert.ok(call('login', { password: 'mk-moi' }).ok);
  // Quên mật khẩu: chạy xoaMatKhau trong Apps Script
  g.ctx.xoaMatKhau();
  assert.equal(call('ping').needPassword, true);
});

test('phương án cùng dòng có nội dung giống nhãn ("B. C.") vẫn tách đúng 4 phương án', () => {
  const opts = (src) => X.parseExam(src).sections[0].units[0].question.options.map((o) => o.text);
  const want = ['3.', 'C.', 'c.', 'III.'];
  assert.deepEqual(opts('Câu 1. Mục thứ ba?\nA. 3.    B. C.    C. c.    D. III.'), want);
  assert.deepEqual(opts('Câu 1. Mục thứ ba?\nA. 3.\tB. C.\tC. c.\tD. III.'), want);
  assert.deepEqual(opts('Câu 1. Mục thứ ba?\nA. 3. B. C. C. c. D. III.'), want);
  assert.deepEqual(opts('Câu 1. Hỏi?\nA. 1   B. 2\nC. 3   D. 4'), ['1', '2', '3', '4']);
});

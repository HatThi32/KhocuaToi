/*
 * Giả lập tối thiểu Google Apps Script (SpreadsheetApp, CacheService, LockService, ContentService)
 * để chạy server.js bằng Node.js khi kiểm thử.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

function makeSheet(name) {
  const data = []; // mảng hàng, mỗi hàng là mảng ô
  const sh = {
    name, data, frozen: 0,
    getLastRow() { let n = data.length; while (n > 0 && data[n - 1].every((v) => v === '' || v == null)) n--; return n; },
    getLastColumn() { return data.reduce((m, r) => { let n = r.length; while (n > 0 && (r[n - 1] === '' || r[n - 1] == null)) n--; return Math.max(m, n); }, 0); },
    setFrozenRows(n) { this.frozen = n; },
    deleteRow(r) { data.splice(r - 1, 1); },
    appendRow(row) { const r = this.getLastRow() + 1; this.getRange(r, 1, 1, row.length).setValues([row]); },
    getRange(r, c, nr, nc) {
      nr = nr || 1; nc = nc || 1;
      const cellVal = (v) => (v instanceof Date ? new Date(v.getTime()) : v);
      return {
        setValues(vals) {
          if (vals.length !== nr || vals.some((x) => x.length !== nc)) throw new Error('Kích thước setValues không khớp');
          vals.forEach((row, i) => {
            while (data.length < r + i) data.push([]);
            const R = data[r + i - 1];
            row.forEach((v, j) => {
              if (typeof v === 'string' && v.length > 50000) throw new Error('Ô vượt quá 50000 ký tự');
              while (R.length < c + j) R.push('');
              R[c + j - 1] = v;
            });
          });
          return this;
        },
        getValues() {
          const out = [];
          for (let i = 0; i < nr; i++) {
            const R = data[r + i - 1] || [];
            const row = [];
            for (let j = 0; j < nc; j++) { const v = R[c + j - 1]; row.push(v == null ? '' : cellVal(v)); }
            out.push(row);
          }
          return out;
        },
        clearContent() { for (let i = 0; i < nr; i++) { const R = data[r + i - 1]; if (R) for (let j = 0; j < nc; j++) if (R.length >= c + j) R[c + j - 1] = ''; } return this; },
        setFontWeight() { return this; },
        setNote() { return this; },
        createTextFinder(text) {
          let exact = false;
          return {
            matchEntireCell(b) { exact = b; return this; },
            findNext() {
              for (let i = 0; i < nr; i++) for (let j = 0; j < nc; j++) {
                const v = String(((data[r + i - 1] || [])[c + j - 1]) ?? '');
                if (exact ? v === String(text) : v.includes(String(text))) return { getRow: () => r + i, getColumn: () => c + j };
              }
              return null;
            },
          };
        },
      };
    },
  };
  return sh;
}

function makeGas() {
  const sheets = [];
  const ss = {
    getSheetByName(n) { return sheets.find((s) => s.name === n) || null; },
    insertSheet(n) { const s = makeSheet(n); sheets.push(s); return s; },
    deleteSheet(s) { sheets.splice(sheets.indexOf(s), 1); },
    sheets,
  };
  const cache = new Map();
  const props = new Map();
  let lockHeld = false;
  const ctx = {
    SpreadsheetApp: { getActiveSpreadsheet: () => ss },
    CacheService: {
      getScriptCache: () => ({
        get: (k) => (cache.has(k) ? cache.get(k) : null),
        put: (k, v) => { if (String(v).length > 100000) throw new Error('cache quá lớn'); cache.set(k, v); },
        remove: (k) => cache.delete(k),
      }),
    },
    LockService: {
      getScriptLock: () => ({
        tryLock() { if (lockHeld) return false; lockHeld = true; return true; },
        releaseLock() { lockHeld = false; },
      }),
    },
    ContentService: {
      MimeType: { JSON: 'json' },
      createTextOutput: (s) => ({ content: s, setMimeType() { return this; } }),
    },
    PropertiesService: {
      getScriptProperties: () => ({
        getProperty: (k) => (props.has(k) ? props.get(k) : null),
        setProperty: (k, v) => { props.set(k, String(v)); },
        deleteProperty: (k) => props.delete(k),
      }),
    },
    HtmlService: { createHtmlOutput: (s) => ({ content: s }) },
    Logger: { log: () => {} },
    console,
  };
  vm.createContext(ctx);
  const code = fs.readFileSync(path.join(__dirname, '..', 'server.js'), 'utf8');
  vm.runInContext(code, ctx, { filename: 'server.js' });
  return { ctx, ss, cache };
}

module.exports = { makeGas };

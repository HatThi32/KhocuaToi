/* Đọc đề kiểm tra từ file PDF (dùng pdf.js có sẵn trong app, không cần Internet).
   Kết quả là “văn bản đề gốc” giống khi đọc file Word, để bộ phân tích XaoDe.parseExam dùng chung.
   Nhận diện đáp án đúng trong PDF: chữ cái/phương án được tô màu (highlight) hoặc gạch chân → thêm dấu * */
const ExamPdf = (() => {
  let lib = null;
  async function load() {
    if (!lib) {
      lib = await import('/vendor/pdfjs/pdf.min.mjs');
      lib.GlobalWorkerOptions.workerSrc = '/vendor/pdfjs/pdf.worker.min.mjs';
    }
    return lib;
  }

  const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3],
    m[1] * n[2] + m[3] * n[3], m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
  const apply = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];

  function rgbOf(args) {
    if (!args) return null;
    if (typeof args[0] === 'string' && /^#?[0-9a-f]{6}$/i.test(args[0])) {
      const h = args[0].replace('#', '');
      return [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16));
    }
    if (args.length >= 3 && [0, 1, 2].every(i => typeof args[i] === 'number')) {
      const v = [args[0], args[1], args[2]];
      return v.every(x => x <= 1) && v.some(x => x > 0 && x < 1) ? v.map(x => x * 255) : v;
    }
    return null;
  }
  // màu tô đáp án: có sắc (vàng, xanh…), không phải trắng/đen/xám
  const colorful = c => c && Math.max(...c) - Math.min(...c) > 60 && Math.max(...c) > 120;

  /* Hình chữ nhật tô màu (highlight) và đường kẻ ngang mảnh (gạch chân) trên trang */
  async function shapes(page, OPS) {
    const ops = await page.getOperatorList();
    const fills = [], hlines = [], vlines = [];
    let ctm = [1, 0, 0, 1, 0, 0], fill = [0, 0, 0], stroke = [0, 0, 0], lw = 1, path = [], images = 0;
    const stack = [];
    const addSeg = (a, b, w, col) => {
      if (Math.abs(a[1] - b[1]) < 0.8 && Math.abs(a[0] - b[0]) > 2) hlines.push({ x1: Math.min(a[0], b[0]), x2: Math.max(a[0], b[0]), y: a[1], col });
      else if (Math.abs(a[0] - b[0]) < 0.8 && Math.abs(a[1] - b[1]) > 2) vlines.push({ x: a[0], y1: Math.min(a[1], b[1]), y2: Math.max(a[1], b[1]) });
    };
    const flush = (kind) => {
      for (const p of path) {
        if (p.rect) {
          const [x, y, w, h] = p.rect;
          const pts = [apply(ctm, x, y), apply(ctm, x + w, y + h)];
          const r = { x1: Math.min(pts[0][0], pts[1][0]), x2: Math.max(pts[0][0], pts[1][0]), y1: Math.min(pts[0][1], pts[1][1]), y2: Math.max(pts[0][1], pts[1][1]) };
          const col = kind === 'fill' ? fill : stroke;
          if (r.y2 - r.y1 < 2.2 && r.x2 - r.x1 > 2) hlines.push({ x1: r.x1, x2: r.x2, y: (r.y1 + r.y2) / 2, col });
          else if (r.x2 - r.x1 < 2.2 && r.y2 - r.y1 > 2) vlines.push({ x: (r.x1 + r.x2) / 2, y1: r.y1, y2: r.y2 });
          else if (kind === 'fill') fills.push({ ...r, col });
        } else if (p.seg && kind === 'stroke') addSeg(apply(ctm, ...p.seg[0]), apply(ctm, ...p.seg[1]), lw, stroke);
      }
      path = [];
    };
    for (let i = 0; i < ops.fnArray.length; i++) {
      const fn = ops.fnArray[i], a = ops.argsArray[i];
      if (fn === OPS.save) stack.push({ ctm, fill, stroke, lw });
      else if (fn === OPS.restore) { const s = stack.pop(); if (s) ({ ctm, fill, stroke, lw } = s); }
      else if (fn === OPS.transform) ctm = mul(ctm, a);
      else if (fn === OPS.setFillRGBColor || fn === OPS.setFillColor || fn === OPS.setFillGray) fill = rgbOf(fn === OPS.setFillGray ? [a[0], a[0], a[0]] : a) || fill;
      else if (fn === OPS.setStrokeRGBColor || fn === OPS.setStrokeColor) stroke = rgbOf(a) || stroke;
      else if (fn === OPS.setLineWidth) lw = a[0];
      else if (fn === OPS.paintImageXObject || fn === OPS.paintInlineImageXObject || fn === OPS.paintImageMaskXObject) images++;
      else if (fn === OPS.constructPath) {
        const sub = a[0], co = a[1];
        if (Array.isArray(sub) || ArrayBuffer.isView(sub)) {
          let k = 0, cur = null, start = null;
          for (const op of sub) {
            if (op === OPS.rectangle) { path.push({ rect: [co[k], co[k + 1], co[k + 2], co[k + 3]] }); k += 4; }
            else if (op === OPS.moveTo) { cur = start = [co[k], co[k + 1]]; k += 2; }
            else if (op === OPS.lineTo) { const nx = [co[k], co[k + 1]]; if (cur) path.push({ seg: [cur, nx] }); cur = nx; k += 2; }
            else if (op === OPS.curveTo) { cur = [co[k + 4], co[k + 5]]; k += 6; }
            else if (op === OPS.curveTo2 || op === OPS.curveTo3) { cur = [co[k + 2], co[k + 3]]; k += 4; }
            else if (op === OPS.closePath) { if (cur && start) path.push({ seg: [cur, start] }); cur = start; }
          }
          // đường gấp khúc kín 4 cạnh (Word hay vẽ nền tô màu bằng moveTo/lineTo)
          const segs = path.filter(p => p.seg);
          if (segs.length >= 3 && segs.length <= 5 && !path.some(p => p.rect)) {
            const xs = segs.flatMap(p => [p.seg[0][0], p.seg[1][0]]), ys = segs.flatMap(p => [p.seg[0][1], p.seg[1][1]]);
            const axis = segs.every(p => Math.abs(p.seg[0][0] - p.seg[1][0]) < 0.01 || Math.abs(p.seg[0][1] - p.seg[1][1]) < 0.01);
            if (axis) path.push({ rect: [Math.min(...xs), Math.min(...ys), Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)], poly: true });
          }
        }
        // pdf.js mới: đường vẽ kèm luôn thao tác tô/kẻ ở a[0] dạng số
        if (typeof sub === 'number') flush(sub === OPS.stroke || sub === OPS.closeStroke ? 'stroke' : 'fill');
      } else if (fn === OPS.fill || fn === OPS.eoFill) { path = path.filter(p => p.rect); flush('fill'); }
      else if (fn === OPS.fillStroke || fn === OPS.eoFillStroke || fn === OPS.closeFillStroke || fn === OPS.closeEOFillStroke) { const keep = path; path = keep.filter(p => p.rect); flush('fill'); path = keep.filter(p => p.seg); flush('stroke'); }
      else if (fn === OPS.stroke || fn === OPS.closeStroke) { path = path.filter(p => !p.poly); flush('stroke'); }
      else if (fn === OPS.endPath) path = [];
    }
    // đường kẻ bảng: có đường dọc chạm đầu mút → không phải gạch chân
    const isBorder = h => vlines.some(v => (Math.abs(v.x - h.x1) < 1.5 || Math.abs(v.x - h.x2) < 1.5) && h.y >= v.y1 - 1.5 && h.y <= v.y2 + 1.5);
    return { fills: fills.filter(f => colorful(f.col)), unders: hlines.filter(h => !isBorder(h)), images };
  }

  /* Ghép các mẩu chữ thành dòng, mỗi ký tự kèm cờ “được đánh dấu” */
  function lines(items, sh) {
    const glyphs = [];
    for (const it of items) {
      if (!it.str) { continue; }
      const [a, b, , d, e, f] = it.transform;
      const size = Math.hypot(a, b) || Math.abs(d) || 10;
      const chars = Array.from(it.str);
      const w = it.width || size * 0.5 * chars.length;
      chars.forEach((c, i) => {
        const x1 = e + (w * i) / chars.length, x2 = e + (w * (i + 1)) / chars.length, cx = (x1 + x2) / 2;
        const hl = sh.fills.some(r => cx >= r.x1 - 0.5 && cx <= r.x2 + 0.5 && f + size * 0.3 >= r.y1 && f + size * 0.3 <= r.y2);
        const ul = /\S/.test(c) && sh.unders.some(u => cx >= u.x1 - 0.3 && cx <= u.x2 + 0.3 && u.y <= f + size * 0.05 && u.y >= f - size * 0.24);
        glyphs.push({ c, x1, x2, y: f, size, m: hl || ul });
      });
      if (it.hasEOL) glyphs.push({ eol: true, y: f });
    }
    // gom theo hàng (y gần nhau)
    const rows = [];
    for (const g of glyphs) {
      if (g.eol) continue;
      let r = rows.find(r => Math.abs(r.y - g.y) < Math.min(r.size, g.size) * 0.45);
      if (!r) rows.push(r = { y: g.y, size: g.size, gs: [] });
      r.gs.push(g);
    }
    rows.sort((p, q) => q.y - p.y);
    const out = [];
    let lastY = null, lastSize = 12;
    for (const r of rows) {
      r.gs.sort((p, q) => p.x1 - q.x1);
      const chars = [];
      // khoảng trắng tính theo vị trí chữ (pdf.js hay gộp nhiều dấu cách làm một)
      let prev = null, sp = false;
      for (const g of r.gs) {
        if (/\s/.test(g.c)) { sp = true; continue; }
        if (prev) {
          const gap = g.x1 - prev.x2;
          if (gap > g.size * 1.2) chars.push({ c: '   ', m: false });
          else if (sp || gap > g.size * 0.18) chars.push({ c: ' ', m: prev.m && g.m });
          else if (gap < -g.size * 0.5) chars.push({ c: ' ', m: false }); // cột chữ chồng nhau
        }
        chars.push(g);
        prev = g; sp = false;
      }
      if (lastY != null && lastY - r.y > lastSize * 3.2) out.push([]); // khoảng trống lớn → dòng trống
      out.push(chars);
      lastY = r.y; lastSize = r.size;
    }
    return out;
  }

  /* Thêm * trước chữ cái phương án/ý được đánh dấu (giống cách đọc file Word) */
  function finish(chars) {
    const flat = [];
    chars.forEach(x => Array.from(x.c).forEach(c => flat.push({ c, m: x.m })));
    const s = flat.map(x => x.c).join('');
    const marks = new Set();
    const re = /(^|\s)([A-Da-d])(\s*[.)])/g;
    let m;
    while ((m = re.exec(s))) {
      const at = m.index + m[1].length;
      let k = at + 1 + m[3].length;
      while (k < flat.length && /\s/.test(flat[k].c)) k++;
      const letterU = flat[at].m;
      const textU = k < flat.length && flat[k].m && flat[Math.min(flat.length - 1, k + 3)].m;
      if ((letterU || textU) && !(at > 0 && s[at - 1] === '*')) marks.add(at);
    }
    let out = '';
    flat.forEach((x, i) => { if (marks.has(i)) out += '*'; out += x.c; });
    // Câu trả lời ngắn được tô màu ở cuối câu hỏi: “… Đáp án: 12”
    return { text: out.replace(/\s+$/, ''), tail: tailMarked(flat) };
  }
  function tailMarked(flat) {
    let e = flat.length;
    while (e > 0 && /\s/.test(flat[e - 1].c)) e--;
    let b = e;
    while (b > 0 && (flat[b - 1].m || (/\s/.test(flat[b - 1].c) && b > 1 && flat[b - 2].m))) b--;
    const t = flat.slice(b, e).map(x => x.c).join('').trim();
    return t && b > 0 && t.length <= 20 ? t : '';
  }

  async function toSource(buf) {
    const pdfjs = await load();
    const doc = await pdfjs.getDocument({ data: new Uint8Array(buf), isEvalSupported: false }).promise;
    const warnings = [];
    const all = [];
    let images = 0, marked = 0, chars = 0;
    for (let p = 1; p <= doc.numPages; p++) {
      const page = await doc.getPage(p);
      const tc = await page.getTextContent();
      const sh = await shapes(page, pdfjs.OPS);
      images += sh.images;
      for (const ln of lines(tc.items, sh)) {
        chars += ln.length;
        const r = finish(ln);
        if (r.text.includes('*')) marked++;
        all.push(r);
      }
    }
    if (chars < 20) throw new Error('File PDF không có chữ (có thể là bản scan/ảnh chụp). Hãy dùng file Word hoặc PDF xuất từ Word.');
    if (images) warnings.push(`PDF có ${images} hình ảnh — app chưa lấy được hình từ PDF. Nếu câu hỏi cần hình, hãy dùng file Word (.docx) của đề.`);
    // Câu trả lời ngắn tô màu: thêm dòng “Đáp án: …” ngay sau câu đó (chỉ trong PHẦN III / trả lời ngắn)
    const text = [];
    let inShort = false;
    all.forEach(r => {
      if (/^\s*\[?\s*PH[ẦA]N\s+/i.test(r.text)) inShort = /PH[ẦA]N\s+(III|3)\b|TR[ẢA]\s*L[ỜO]I\s*NG[ẮA]N/i.test(r.text);
      text.push(r.text);
      if (inShort && r.tail && !/^\s*(Đáp\s*án|ĐA)\s*:/i.test(r.text)) text.push('Đáp án: ' + r.tail);
    });
    return { text: text.join('\n').replace(/\n{3,}/g, '\n\n').trim(), warnings, marked };
  }

  return { toSource };
})();

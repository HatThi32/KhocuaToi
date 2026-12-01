# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w5a';B='CSS 5A'
BX='<div class="a">Hộp A</div><div class="b">Hộp B</div>'
CX='.a{background:#BBDEFB;margin-bottom:30px}.b{background:#C8E6C9;margin-top:20px}'
r=WCHECK(BX,CX,rects=['.a','.b']);
dist=WCHECK('<div id="x" style="margin-bottom:30px;height:40px"></div><div id="y" style="margin-top:20px;height:40px"></div>','body{margin:0}',rects=['#x'])
gap=WCHECK('<div id="x" style="margin-bottom:30px;height:40px"></div><div id="y" style="margin-top:20px;height:40px"></div><script></script>','body{margin:0}',styles=[('#y','marginTop')])
# đo khoảng cách thật
import subprocess,json
js="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setContent('<body style="margin:0"><div id=x style="margin-bottom:30px;height:40px"></div><div id=y style="margin-top:20px;height:40px"></div></body>');const r=await p.evaluate(()=>document.getElementById('y').getBoundingClientRect().top-document.getElementById('x').getBoundingClientRect().bottom);console.log(r);const q=await p.evaluate(()=>{const e=document.createElement('div');e.style.cssText='width:200px;padding:20px;border:5px solid red;box-sizing:content-box';document.body.appendChild(e);const a=e.getBoundingClientRect().width;e.style.boxSizing='border-box';return [a,e.getBoundingClientRect().width]});console.log(JSON.stringify(q));await b.close()})()"""
out=subprocess.run(['node','-e',js],capture_output=True,text=True).stdout.split('\n')
GAP=out[0];WID=json.loads(out[1]);print(GAP,WID)
S=[]
S.append(TITLE('TIN HỌC · WEB 5A','MÔ HÌNH HỘP CSS<br>VÀ KIỂU HIỂN THỊ','Content – padding – border – margin, viền, kích thước, content-box và border-box, gộp lề (margin collapsing), khối – nội tuyến, display: none.',['content','padding','border','margin','display']))
S.append(goals(c,B,['Gọi tên và <b>sắp thứ tự</b> các lớp của mô hình hộp.','Dùng <b>margin, padding, border</b> và viết tắt 1–4 giá trị.','Tính <b>kích thước thực</b> với <b>content-box</b> và <b>border-box</b>.','Hiểu <b>gộp lề dọc</b> (margin collapsing).','Phân biệt <b>block / inline / inline-block / none</b>.'],['Các lớp của hộp','Viền, lề, đệm','Kích thước','Gộp lề','display']))
SVG='<svg viewBox="0 0 520 340" style="width:100%"><g font-family="sans-serif" font-weight="800" font-size="22"><rect x="10" y="10" width="500" height="320" fill="#FFE0B2" stroke="#E65100" stroke-width="3"/><text x="260" y="40" text-anchor="middle" fill="#BF360C">margin</text><rect x="60" y="60" width="400" height="220" fill="#FFF59D" stroke="#0B2545" stroke-width="5"/><text x="260" y="88" text-anchor="middle" fill="#0B2545">border</text><rect x="100" y="100" width="320" height="140" fill="#C8E6C9" stroke="#2E7D32" stroke-width="3"/><text x="260" y="128" text-anchor="middle" fill="#1B5E20">padding</text><rect x="150" y="140" width="220" height="60" fill="#BBDEFB" stroke="#1565C0" stroke-width="3"/><text x="260" y="178" text-anchor="middle" fill="#0D47A1">content</text></g></svg>'
S.append(LT(c,B+' · 1','Mô hình hộp (box model)',
 '<b>Mô hình hộp</b> coi mỗi phần tử HTML là một <b>hình chữ nhật</b> gồm bốn lớp lồng nhau, từ trong ra ngoài: <b>content</b> (nội dung), <b>padding</b> (đệm), <b>border</b> (viền) và <b>margin</b> (lề ngoài).',
 ['<b>Content</b> chứa chữ hoặc hình ảnh, kích thước do <code>width</code> và <code>height</code> quy định. <b>Padding</b> là khoảng cách từ nội dung tới viền, màu nền của phần tử được tô cả vùng này. <b>Border</b> là đường viền bao quanh phần đệm.',
  '<b>Margin</b> là khoảng trống nằm <b>ngoài viền</b>, ngăn cách phần tử với phần tử khác và luôn trong suốt (không có màu nền). Hiểu đúng vị trí các lớp là điều kiện để tính kích thước và khoảng cách trên trang.'],
 SVG,'Sơ đồ bốn lớp','',
 'Thứ tự từ trong ra: <b>content → padding → border → margin</b>; nền tô tới hết <b>padding</b>, margin trong suốt.',fs=20,corepos='left'))
S.append(LT(c,B+' · 1','Thuộc tính border',
 '<b>border</b> là thuộc tính tạo <b>đường viền</b> quanh phần tử, được xác định bởi ba yếu tố: <b>độ dày</b>, <b>kiểu</b> và <b>màu</b>.',
 ['Cú pháp viết tắt <code>border: 2px solid blue;</code> gồm độ dày, kiểu, màu. Kiểu viền thường dùng: <code>solid</code> (liền), <code>dashed</code> (nét đứt), <code>dotted</code> (chấm), <code>double</code> (đôi), <code>none</code> (không viền).',
  'Có thể đặt viền cho <b>từng cạnh</b> bằng <code>border-top</code>, <code>border-right</code>, <code>border-bottom</code>, <code>border-left</code>, và bo tròn góc bằng <code>border-radius</code>. Lưu ý: nếu chỉ viết độ dày và màu mà <b>thiếu kiểu</b> thì viền không hiện.'],
 None,'',
 CODE('td {\n  border: 2px solid blue;\n}\n\n.hop {\n  border-radius: 12px;\n  border-bottom: 3px dashed red;\n}',20)+BROWSER('<div class="h1">Viền liền xanh 2px</div><br><div class="h2">Bo góc, đáy đứt</div>','.h1{border:2px solid blue;padding:6px}.h2{border:2px solid #333;border-radius:12px;border-bottom:3px dashed red;padding:6px}',h=130),
 'Viền liền 2px xanh dương mọi ô: <b>td { border: 2px solid blue; }</b>; thiếu <b>kiểu</b> thì không có viền.'))
S.append(LT(c,B+' · 2','padding và margin: cách viết tắt',
 '<b>padding</b> và <b>margin</b> cho phép viết <b>một đến bốn giá trị</b> để đặt khoảng cách cho các cạnh; giá trị luôn được hiểu theo <b>chiều kim đồng hồ</b>, bắt đầu từ cạnh trên.',
 ['Một giá trị áp cho <b>cả bốn cạnh</b>. Hai giá trị: số đầu là <b>trên và dưới</b>, số sau là <b>trái và phải</b>. Ba giá trị: <b>trên</b>, <b>trái-phải</b>, <b>dưới</b>. Bốn giá trị: <b>trên, phải, dưới, trái</b>.',
  'Giá trị đặc biệt <code>auto</code> của margin dùng để <b>căn giữa</b>: khối có <code>width</code> cố định và <code>margin: 0 auto</code> sẽ nằm giữa dòng theo chiều ngang vì lề trái và lề phải được chia đều.'],
 T(tr('Cú pháp','Ý nghĩa',h=True)+tr('<code>10px</code>','cả 4 cạnh')+tr('<code>10px 20px</code>','trên-dưới 10, trái-phải 20')+tr('<code>10px 20px 30px</code>','trên 10; trái-phải 20; dưới 30')+tr('<code>10 20 30 40</code>','trên, phải, dưới, trái')),'Bảng viết tắt',
 CODE('.hop {\n  width: 200px;\n  margin: 0 auto;\n  padding: 10px 20px;\n}',20)+BROWSER('<div class="hop">Căn giữa bằng margin: 0 auto</div>','.hop{width:200px;margin:0 auto;padding:10px 20px;background:#BBDEFB;border:2px solid #1565C0}',h=90),
 '<b>margin: 0 auto</b> căn giữa khối có <b>width cố định</b>; bốn giá trị theo thứ tự <b>trên – phải – dưới – trái</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 3','Kích thước hộp: content-box và border-box',
 '<b>box-sizing</b> quy định <b>width</b> và <b>height</b> tính cho phần nào của hộp. Giá trị mặc định <b>content-box</b>: width chỉ là phần nội dung. Giá trị <b>border-box</b>: width gồm cả nội dung, padding và border.',
 ['Với <b>content-box</b>, tổng chiều rộng thực = width + padding trái-phải + border trái-phải. Với <b>border-box</b>, tổng chiều rộng thực <b>bằng đúng width</b>, nội dung tự co lại.',
  'Ví dụ: width 200, padding 20, border 5 (xem bảng).'],
 T(tr('Kiểu','Tổng chiều rộng',h=True)+tr('content-box','200 + 2×20 + 2×5 = <b>%d px</b>'%WID[0])+tr('border-box','<b>%d px</b>, bằng width'%WID[1])),'So sánh',
 CODE('* { box-sizing: border-box; }',20),
 'Số đo bằng trình duyệt thật: content-box <b>%d px</b>, border-box <b>%d px</b>.'%(WID[0],WID[1]),fs=20,corepos='left'))
S.append(LT(c,B+' · 3','Tính kích thước hộp: ví dụ có lời giải',
 'Bài toán tiêu biểu của đề thi: cho <b>width, padding, border, margin</b> và yêu cầu tính <b>tổng chiều rộng</b> của hộp, hoặc <b>tổng chỗ chiếm</b> trên dòng.',
 None,
 STEPS(['<b>Dữ kiện</b>: width 300, padding 10, border 2, margin 15.','<b>content-box</b>: rộng hộp = 300 + 2×10 + 2×2 = <b>324</b>.','Chỗ chiếm cả lề ngang: 324 + 2×15 = <b>354</b>.','<b>border-box</b>: hộp vẫn rộng <b>300</b>; nội dung = 300 − 20 − 4 = <b>276</b>.']),'Các bước giải',
 CODE('.hop {\n  width: 300px;\n  padding: 10px;\n  border: 2px solid red;\n  margin: 15px;\n}',20),
 'Đề hay hỏi: <b>tổng chiều rộng</b> (không tính margin) khác <b>tổng chỗ chiếm</b> (có tính margin).',fs=20))
S.append(LT(c,B+' · 4','Gộp lề dọc (margin collapsing)',
 '<b>Gộp lề</b> là hiện tượng hai lề <b>dọc</b> liền kề (lề dưới của khối trên và lề trên của khối dưới) <b>không cộng dồn</b> mà gộp thành một, bằng <b>giá trị lớn hơn</b>.',
 ['Ví dụ margin-bottom 30px của khối A và margin-top 20px của khối B: khoảng cách thật giữa hai khối là <b>%s px</b> (bằng max(30, 20)), không phải 50 px. Khi hai lề bằng nhau, khoảng cách cũng chỉ bằng một lề.'%GAP.replace('.0',''),
  'Chỉ lề <b>dọc</b> mới gộp; lề <b>ngang</b> (trái-phải) vẫn cộng bình thường. Cần chú ý khi dùng phần tử khối xếp chồng; còn phần tử inline-block hoặc flex không gộp lề.'],
 None,'',
 CODE('.a { margin-bottom: 30px; }\n.b { margin-top: 20px; }',20)+BROWSER(BX,CX,h=140),
 'Khoảng cách đo thật: <b>%s px</b> = max(30, 20), không phải 50.'%GAP.replace('.0','')))
S.append(LT(c,B+' · 5','Kiểu hiển thị: block, inline, inline-block, none',
 '<b>display</b> xác định cách phần tử được bố trí. Bốn giá trị cần nhớ: <b>block</b>, <b>inline</b>, <b>inline-block</b> và <b>none</b>.',
 ['<b>block</b> chiếm trọn một dòng, đặt được width, height và lề dọc. <b>inline</b> nằm cùng dòng với chữ, <b>width và height không có tác dụng</b>. <b>inline-block</b> vừa nằm cùng dòng vừa đặt được kích thước, hay dùng để xếp menu ngang.',
  '<b>display: none</b> làm phần tử <b>biến mất hoàn toàn</b>, không chiếm chỗ. Khác với <code>visibility: hidden</code>: phần tử chỉ ẩn nhưng <b>vẫn giữ chỗ</b> trong trang.'],
 T(tr('Giá trị','Cùng dòng','Đặt width/height',h=True)+tr('block','không','có')+tr('inline','có','không')+tr('inline-block','có','có')+tr('none','ẩn hẳn','không chiếm chỗ')),'So sánh',
 CODE('.k { display: inline-block;\n     width: 80px; }\n.an { display: none; }',20)+BROWSER('<span class="k">1</span><span class="k">2</span><span class="k">3</span><div class="an">ẩn</div><p>Đoạn sau</p>','.k{display:inline-block;width:80px;background:#BBDEFB;margin-right:6px;text-align:center}.an{display:none}',h=90),
 '<b>none</b> không chiếm chỗ; <b>visibility:hidden</b> vẫn chiếm chỗ.',fs=20,corepos='left'))

S.append(TB(c,B+' · 5','Thẻ khối và thẻ nội tuyến mặc định',['Khối (block)','Nội tuyến (inline)'],[['div, p, h1–h6, ul, ol, li, table, form, header, nav, section, footer','span, a, b, i, em, strong, img (inline-block), input, label']],note=KEY('Đổi kiểu bằng <b>display</b>: ví dụ <code>li { display: inline-block; }</code> xếp menu ngang.')))
S+=web_cmds(c,B,'w5a')
S.append(SELF(c,B+' · 6','Tự kiểm tra: gộp lề','Hai div liền nhau, div trên margin-bottom 30px, div dưới margin-top 20px. Khoảng cách giữa chúng?',CX.replace('}','}\n'),P('Gộp lề dọc → giá trị lớn nhất: <b>%s px</b>.'%GAP.replace('.0','')),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra: tổng kích thước','width 200px, padding 20px, border 5px, content-box. Tổng chiều rộng? Nếu border-box?','div { width:200px; padding:20px;\n      border:5px solid red; }',P('content-box: 200 + 2×20 + 2×5 = <b>%d px</b>.'%WID[0],'border-box: <b>%d px</b>.'%WID[1]),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','(a) Thứ tự từ trong ra: content, padding, border, margin. (b) <code>margin: 10px 20px</code> là trên-dưới 10, trái-phải 20. (c) visibility:hidden không chiếm chỗ. (d) inline-block đặt được width. (e) Lề dọc liền kề cộng dồn.','',P('(a) <b>Đúng</b>.','(b) <b>Đúng</b>.','(c) <b>Sai</b>: vẫn chiếm chỗ; <b>display:none</b> mới không.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: gộp lại lấy giá trị lớn nhất.'),20))
S+=END(c,B,['Hộp: <b>content → padding → border → margin</b>.','<b>border: dày kiểu màu</b>; viết tắt 1–4 giá trị (<b>trên phải dưới trái</b>).','<b>content-box</b>: width chỉ nội dung; <b>border-box</b>: gồm padding + border.','<b>Gộp lề dọc</b>: lấy giá trị lớn nhất.','<b>block</b> chiếm dòng; <b>inline</b> cùng dòng; <b>inline-block</b> cùng dòng có kích thước; <b>none</b> ẩn hẳn.'],[('Căn giữa khối','margin: 0 auto'),('Ẩn, không chiếm chỗ','display: none'),('Viền liền 2px xanh','border: 2px solid blue'),('Width gồm viền','border-box')],'Cộng hai lề dọc; quên padding/border khi tính content-box; nhầm visibility:hidden với display:none.',['<b>Lề âm</b> kéo phần tử.','<b>outline</b> không chiếm chỗ.','<b>overflow</b> xử lí nội dung tràn.'],['<b>box-shadow</b>.','<b>calc()</b>.','<b>CSS reset</b>.'],
 [('Lớp trong cùng của hộp?',),('Viết tắt của padding?',),('Tổng chiều rộng content-box: 100 + padding 10 + border 1?',),('Gộp lề 40 và 25 dọc?',),('Làm phần tử không chiếm chỗ?',)],
 [('<b>content</b>.',),('<b>padding</b>.',),('100+20+2 = <b>122</b>.',),('<b>40</b> px.',),('<b>display: none</b>.',)],
 [('Mức 1. Viết quy tắc viền đứt 1px xám cho .hop.',),('Mức 1. Căn giữa khối rộng 400px.',),('Mức 2. Tính tổng chiều rộng content-box: width 150, padding 5, border 3.',),('Mức 2. Đặt border-box cho mọi phần tử.',),('Mức 3 (HSG). Hai khối lề 25 và 35: khoảng cách? Nếu một khối nằm ngang?',),('Mức 3 (HSG). Vì sao span width:100px không đổi?',)],
 [('<code>.hop{border:1px dashed gray}</code>.',),('<code>width:400px; margin:0 auto</code>.',),('150+10+6 = <b>166</b>.',),('<code>*{box-sizing:border-box}</code>.',),('<b>35</b>; lề ngang không gộp.',),('span là inline nên width không có tác dụng.',)],hper=2)
mkdeck('w5a.html','CSS 5A · Mô hình hộp và hiển thị',S)

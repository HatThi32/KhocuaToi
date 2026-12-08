# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w3a';B='CSS 3A'
S=[]
S.append(TITLE('TIN HỌC · WEB 3A','CSS CƠ BẢN:<br>NHÚNG, CÚ PHÁP, VĂN BẢN, MÀU','Vai trò của CSS, ba cách nhúng, cú pháp quy tắc, kế thừa và thứ tự cuối cùng, định dạng văn bản, hệ màu và đơn vị.',['CSS','nhúng','kế thừa','văn bản','màu sắc']))
S.append(goals(c,B,['Nêu <b>vai trò</b> của CSS: tách nội dung và trình bày.','Phân biệt <b>ba cách nhúng</b> CSS; biết cách nào dùng chung nhiều trang.','Viết đúng <b>cú pháp</b> quy tắc CSS.','Giải thích <b>kế thừa</b> và <b>thứ tự cuối cùng</b>.','Dùng thuộc tính <b>văn bản</b> và <b>màu</b> (tên, #RRGGBB, rgb, hsl).'],['Vai trò, nhúng','Cú pháp','Kế thừa, thứ tự','Văn bản','Màu sắc']))
S.append(LT(c,B+' · 1','CSS là gì và để làm gì?',
 '<b>CSS</b> (Cascading Style Sheets – bảng định kiểu theo tầng) là ngôn ngữ dùng để <b>mô tả cách trình bày</b> các phần tử của tài liệu HTML: màu sắc, phông chữ, khoảng cách, kích thước và bố cục.',
 ['HTML chịu trách nhiệm về <b>cấu trúc và nội dung</b> (đây là tiêu đề, đây là đoạn văn, đây là bảng), còn CSS chịu trách nhiệm về <b>hình thức</b> (tiêu đề màu gì, đoạn văn cỡ chữ bao nhiêu). Việc <b>tách nội dung khỏi hình thức</b> là nguyên tắc nền tảng của thiết kế web hiện đại.',
  'Nhờ nguyên tắc này, chỉ cần sửa <b>một tệp CSS</b> là toàn bộ website đổi giao diện; mã HTML gọn hơn, trang nhất quán, dễ bảo trì và tải nhanh hơn vì trình duyệt lưu đệm (cache) tệp CSS dùng chung.'],
 None,'',
 BROWSER('<h1>Tin học 12</h1><p>Cùng một HTML, hai giao diện.</p>','',h=100,lab='Chưa có CSS')+BROWSER('<h1>Tin học 12</h1><p>Cùng một HTML, hai giao diện.</p>','h1{color:#fff;background:#1565C0;padding:8px;text-align:center}p{color:#C62828;font-style:italic}',h=120,lab='Có CSS'),
 'CSS <b>tách nội dung (HTML) khỏi hình thức (CSS)</b>: cùng một HTML có thể có nhiều giao diện.'))
S.append(LT(c,B+' · 1','Ba cách nhúng CSS vào trang HTML',
 '<b>Nhúng CSS</b> là việc đưa các quy tắc CSS vào trang HTML để trình duyệt đọc và áp dụng. Có ba cách: <b>inline</b>, <b>internal</b> và <b>external</b>.',
 ['<b>Inline</b> (trong thẻ): dùng thuộc tính <code>style</code> của chính thẻ, chỉ tác động lên <b>đúng phần tử đó</b>. <b>Internal</b> (nội bộ): đặt các quy tắc trong thẻ <code>&lt;style&gt;</code> nằm trong phần <code>&lt;head&gt;</code>, tác động lên <b>toàn bộ một trang</b>.',
  '<b>External</b> (ngoài): viết các quy tắc trong <b>tệp .css riêng</b> rồi nối vào trang bằng thẻ <code>&lt;link&gt;</code> trong <code>&lt;head&gt;</code>. Một tệp CSS có thể được <b>dùng chung cho nhiều trang</b>, nên đây là cách được khuyến nghị cho website nhiều trang.'],
 None,'',
 CODE('<!-- 1. inline -->\n<p style="color:red">A</p>\n\n<!-- 2. internal -->\n<style> p {color:red} </style>\n\n<!-- 3. external -->\n<link rel="stylesheet" href="style.css">',20),
 'Muốn <b>một tệp CSS dùng chung</b> cho nhiều trang: dùng <b>external</b> bằng thẻ <b>link</b> trong head.'))
S.append(LT(c,B+' · 1','So sánh ba cách nhúng CSS',
 None,
 ['<b>Tiêu chí chọn cách nhúng</b> là phạm vi ảnh hưởng và khả năng bảo trì. Khi cần định dạng riêng cho một phần tử duy nhất hoặc kiểm thử nhanh thì dùng inline; khi trang đơn, độc lập thì internal gọn nhẹ; khi website có nhiều trang cần giao diện đồng nhất thì external là lựa chọn tối ưu.',
  'Lưu ý về <b>vị trí thẻ link</b>: thẻ <code>&lt;link rel="stylesheet" href="style.css"&gt;</code> phải nằm trong <b>head</b>, thuộc tính <code>href</code> chứa đường dẫn tới tệp CSS, thuộc tính <code>rel="stylesheet"</code> cho biết đó là bảng định kiểu.'],
 T(tr('Cách','Vị trí','Phạm vi',h=True)+tr('<b>Inline</b>','thuộc tính style','một phần tử')+tr('<b>Internal</b>','&lt;style&gt; trong head','một trang')+tr('<b>External</b>','tệp .css + &lt;link&gt;','<b>nhiều trang</b>')),'Bảng so sánh','',
 '<b>External</b> là cách nên dùng: sửa một nơi, đổi cả website; inline khó bảo trì vì trộn nội dung với hình thức.',corepos='left'))
S.append(LT(c,B+' · 2','Cú pháp một quy tắc CSS',
 'Một <b>quy tắc CSS</b> (rule) gồm <b>bộ chọn</b> xác định phần tử cần định dạng và một <b>khối khai báo</b> đặt trong cặp dấu ngoặc nhọn <code>{ }</code>; mỗi khai báo có dạng <code>thuộc tính: giá trị;</code>.',
 ['Trong khai báo, <b>thuộc tính</b> (property) là đặc điểm cần thay đổi như <code>color</code>, <code>font-size</code>; <b>giá trị</b> (value) là mức đặt cho thuộc tính đó như <code>red</code>, <code>18px</code>. Giữa thuộc tính và giá trị là dấu <b>hai chấm</b>; kết thúc mỗi khai báo là dấu <b>chấm phẩy</b>.',
  'Các lỗi cú pháp thường gặp: dùng ngoặc tròn thay cho ngoặc nhọn, dùng dấu <code>=</code> thay cho dấu <code>:</code>, quên dấu <code>;</code> giữa hai khai báo. Chú thích trong CSS viết trong <code>/* … */</code>.'],
 '<p style="margin:0;font-size:calc(22px*var(--z,1))"><b>bộ_chọn {<br>&nbsp;&nbsp;thuộc_tính: giá_trị;<br>&nbsp;&nbsp;thuộc_tính: giá_trị;<br>}</b></p>','Cấu trúc',
 CODE('h1 {\n  color: red;\n  text-align: center;\n}\n\n/* đúng */  p { font-size: 18px; }\n/* sai  */  p ( font-size = 18px )',20),
 'Cú pháp đúng: <b>p { font-size: 18px; }</b>; không dùng ngoặc tròn hay dấu =.'))
S.append(LT(c,B+' · 2','Kế thừa trong CSS',
 '<b>Kế thừa</b> (inheritance) là cơ chế phần tử con tự nhận giá trị của một số thuộc tính từ phần tử cha khi không có quy tắc nào đặt giá trị trực tiếp cho nó.',
 ['Các thuộc tính liên quan đến <b>văn bản</b> như <code>color</code>, <code>font-family</code>, <code>font-size</code>, <code>text-align</code> được kế thừa: định dạng áp cho phần tử cha sẽ truyền xuống con và cháu. Phần tử con có định dạng riêng thì dùng định dạng của chính nó.',
  'Các thuộc tính về <b>hộp</b> như <code>margin</code>, <code>padding</code>, <code>border</code>, <code>background</code> thì <b>không</b> được kế thừa, vì nếu kế thừa thì mỗi phần tử con sẽ mang thêm khung và nền giống cha, gây rối bố cục.'],
 None,'',
 CODE('body { color: blue; }\nh1   { color: red; }',20)+BROWSER('<h1>Tiêu đề h1</h1><h2>Tiêu đề h2</h2><p>Đoạn văn</p>','body{color:blue}h1{color:red}',h=150),
 'h2 và p <b>kế thừa xanh</b> từ body; h1 có quy tắc riêng nên <b>đỏ</b>.'))
S.append(LT(c,B+' · 2','Thứ tự cuối cùng (cascading)',
 '<b>Cascading</b> (xếp tầng) là cách trình duyệt giải quyết xung đột: khi hai quy tắc có <b>cùng bộ chọn</b> (cùng mức ưu tiên) thì quy tắc <b>viết sau</b> được áp dụng.',
 ['Việc ghi đè chỉ xảy ra ở <b>thuộc tính bị xung đột</b>. Những thuộc tính chỉ xuất hiện ở một quy tắc thì vẫn giữ nguyên hiệu lực. Vì thế ta có thể viết quy tắc chung trước, rồi viết quy tắc sau để chỉnh sửa riêng từng chi tiết.',
  'Ở ví dụ: cả hai quy tắc cùng chọn <code>h1</code>. Thuộc tính <code>color</code> chỉ có trong quy tắc đầu nên được giữ (đỏ); thuộc tính <code>text-align</code> có ở cả hai nên quy tắc sau thắng (căn trái).'],
 None,'',
 CODE('h1 { color: red; text-align: center; }\nh1 { text-align: left; }',20)+BROWSER('<h1>Tiêu đề h1</h1>','h1{color:red;text-align:center}h1{text-align:left}',h=80),
 'Kết quả h1: <b>chữ đỏ</b> (color giữ) và <b>căn trái</b> (text-align bị ghi đè).'))
S.append(LT(c,B+' · 3','Các thuộc tính định dạng văn bản',
 None,
 ['Nhóm thuộc tính <b>văn bản</b> điều khiển <b>phông chữ</b> (<code>font-family</code>, <code>font-size</code>, <code>font-weight</code>, <code>font-style</code>) và <b>cách trình bày đoạn</b> (<code>text-align</code>, <code>text-indent</code>, <code>line-height</code>, <code>text-decoration</code>).',
  'Cần phân biệt: <code>text-align</code> căn lề <b>nội dung trong khối</b> (trái, giữa, phải, đều hai bên); <code>text-indent</code> <b>thụt vào dòng đầu tiên</b> của đoạn; <code>line-height</code> điều chỉnh <b>khoảng cách giữa các dòng</b>, giá trị không đơn vị như 1.5 nghĩa là 1,5 lần cỡ chữ.'],
 T(tr('Thuộc tính','Tác dụng','Ví dụ',h=True)+tr('<code>font-family</code>','phông chữ','Arial, sans-serif')+tr('<code>font-size</code>','cỡ chữ','16px, 1.2em')+tr('<code>font-weight</code>','độ đậm','bold, 700')+tr('<code>font-style</code>','kiểu chữ','italic')+tr('<code>text-align</code>','căn lề đoạn','left, center, right, justify')+tr('<code>text-indent</code>','thụt dòng đầu','2em')+tr('<code>line-height</code>','khoảng cách dòng','1.5')+tr('<code>text-decoration</code>','gạch chân','none, underline')),'Bảng thuộc tính','',
 '<b>text-indent: 2em</b> thụt dòng đầu <b>bằng 2 lần cỡ chữ</b>; <b>text-align</b> căn lề cả đoạn.',fs=20,corepos='left'))
S.append(LT(c,B+' · 3','Ví dụ: text-align, text-indent, line-height',
 'Ba thuộc tính này thường dùng cùng nhau để định dạng <b>đoạn văn bản</b> dài sao cho dễ đọc, giống cách trình bày trong sách giáo khoa.',
 ['<code>text-align: justify</code> căn đều hai bên làm lề phải thẳng hàng; <code>text-indent: 2em</code> thụt dòng đầu tiên của mỗi đoạn; <code>line-height: 1.8</code> tăng khoảng cách giữa các dòng, giúp mắt dễ theo dõi.','Với cỡ chữ 16px thì <code>2em</code> = 32px; nếu đổi cỡ chữ thành 20px thì độ thụt tự động thành 40px. Đây là lí do đơn vị <b>em</b> được ưa dùng cho thụt đầu dòng.'],
 None,'',
 CODE('p {\n  text-align: justify;\n  text-indent: 2em;\n  line-height: 1.8;\n}',20)+BROWSER('<p>HTML là ngôn ngữ đánh dấu siêu văn bản dùng để tạo trang web. CSS dùng để trình bày trang web đó một cách đẹp mắt và nhất quán trên nhiều thiết bị.</p>','p{text-align:justify;text-indent:2em;line-height:1.8}',h=150),
 'Thụt dòng đầu theo <b>em</b> thì tự điều chỉnh theo cỡ chữ.'))
S.append(LT(c,B+' · 3','Đơn vị độ dài trong CSS',
 'Đơn vị độ dài trong CSS chia làm hai nhóm: <b>tuyệt đối</b> (như <code>px</code>, có kích thước cố định) và <b>tương đối</b> (như <code>em</code>, <code>rem</code>, <code>%</code>, kích thước phụ thuộc vào một giá trị khác).',
 ['<b>px</b> (pixel) là điểm ảnh trên màn hình, kích thước cố định. <b>em</b> bằng cỡ chữ hiện tại của phần tử; <b>rem</b> bằng cỡ chữ của phần tử gốc <code>html</code> nên không bị cộng dồn khi lồng nhau; <b>%</b> tính theo kích thước tương ứng của phần tử cha.',
  'Đơn vị tương đối giúp trang <b>co giãn</b> theo thiết bị và theo cỡ chữ người dùng chọn, nên được khuyến khích dùng cho cỡ chữ và khoảng cách trong thiết kế đáp ứng.'],
 T(tr('Đơn vị','Loại','Ghi chú',h=True)+tr('px','tuyệt đối','điểm ảnh, cố định')+tr('em','tương đối','theo cỡ chữ phần tử')+tr('rem','tương đối','theo cỡ chữ gốc (html)')+tr('%','tương đối','theo phần tử cha')),'Bảng đơn vị','',
 'Ví dụ tính: <code>text-indent: 2em</code> với chữ 16px thụt <b>32px</b>.',corepos='left'))
S.append(LT(c,B+' · 4','Biểu diễn màu trong CSS',
 'CSS biểu diễn màu theo mô hình <b>RGB</b> (Red – Green – Blue): mỗi màu được tạo bằng cách trộn ba kênh đỏ, lục, lam với cường độ từ <b>0</b> đến <b>255</b>.',
 ['Có bốn cách viết: <b>tên màu</b> (<code>red</code>, <code>blue</code>…); <b>thập lục phân</b> <code>#RRGGBB</code> trong đó mỗi cặp chữ số hệ 16 (00 đến FF) là cường độ một kênh; hàm <code>rgb(r, g, b)</code> viết trực tiếp bằng số thập phân; và hàm <code>hsl(h, s, l)</code> theo sắc độ, độ bão hoà, độ sáng.',
  'Quy đổi: <code>FF</code> trong hệ 16 bằng 255 trong hệ 10 (15×16 + 15), còn <code>00</code> bằng 0. Vì vậy <code>#FF0000</code> là đỏ thuần, tương ứng <code>rgb(255, 0, 0)</code>; <code>#FFFFFF</code> là trắng vì ba kênh đều cực đại.'],
 T(tr('Màu','Tên','Hex','rgb',h=True)+tr('đỏ','red','#FF0000','rgb(255,0,0)')+tr('xanh lá','lime','#00FF00','rgb(0,255,0)')+tr('xanh dương','blue','#0000FF','rgb(0,0,255)')+tr('trắng','white','#FFFFFF','rgb(255,255,255)')+tr('đen','black','#000000','rgb(0,0,0)')),'Bảng màu cơ bản',BROWSER('<div style="display:flex;gap:10px"><div style="background:#FF0000;color:#fff;padding:14px">#FF0000</div><div style="background:#00FF00;padding:14px">#00FF00</div><div style="background:#0000FF;color:#fff;padding:14px">#0000FF</div><div style="background:#FFFFFF;border:1px solid #333;padding:14px">#FFFFFF</div><div style="background:#000;color:#fff;padding:14px">#000000</div></div>','',h=80),
 'Đỏ = <b>#FF0000</b> = <b>rgb(255,0,0)</b>; xanh lá = #00FF00; xanh dương = #0000FF.',fs=20,corepos='left'))
S.append(LT(c,B+' · 4','Màu chữ và màu nền',
 '<code>color</code> đặt <b>màu chữ</b>; <code>background-color</code> đặt <b>màu nền</b> của phần tử; <code>background-image: url(…)</code> đặt <b>ảnh nền</b>.',
 ['Khi chọn màu cần bảo đảm <b>độ tương phản</b> giữa chữ và nền đủ lớn để người đọc, kể cả người kém thị lực, đọc được dễ dàng; chữ trắng trên nền xanh đậm, hoặc chữ đen trên nền vàng nhạt là các cặp màu tương phản tốt.','Thuộc tính <code>padding</code> tạo khoảng đệm giữa chữ và mép nền, giúp khối chữ có nền nhìn thoáng hơn; thuộc tính này thuộc mô hình hộp sẽ học ở bài sau.'],
 None,'',
 CODE('h2 {\n  color: #FFFFFF;\n  background-color: #1565C0;\n  padding: 8px;\n}',20)+BROWSER('<h2>Tiêu đề có nền</h2><p style="color:#222;background:#FFF9C4;padding:6px">Đoạn nền vàng nhạt</p>','h2{color:#fff;background-color:#1565C0;padding:8px}',h=150),
 'Chọn màu chữ và màu nền <b>tương phản</b> để dễ đọc.'))
S+=web_cmds(c,B,'w3a')
S.append(SELF(c,B+' · 5','Tự kiểm tra: kế thừa','Với CSS dưới đây, thẻ h2 và p trong body có màu chữ gì? Vì sao?','body { color: blue; }\nh1 { color: red; }',P('h2 và p <b>không có quy tắc riêng</b> nên <b>kế thừa</b> màu <b>xanh</b> từ body.','Chỉ <b>h1</b> được chọn trực tiếp nên màu <b>đỏ</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra: thứ tự cuối cùng','Kết quả hiển thị của h1 (màu, căn lề)?','h1 { color: red; text-align: center; }\nh1 { text-align: left; }',P('Cùng bộ chọn → quy tắc <b>sau</b> thắng với thuộc tính trùng: <b>text-align: left</b>.','<b>color: red</b> không bị ghi đè nên giữ nguyên: <b>chữ đỏ, căn trái</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Tệp CSS ngoài dùng chung cho nhiều trang. (b) <code>p ( color = red )</code> là cú pháp đúng. (c) rgb(255,0,0) là đỏ. (d) text-indent: 2em thụt dòng đầu của đoạn. (e) margin được kế thừa từ phần tử cha.','',P('(a) <b>Đúng</b>.','(b) <b>Sai</b>: phải là <b>p { color: red; }</b>.','(c) <b>Đúng</b>.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: margin không kế thừa.'),20))
S+=END(c,B,['CSS <b>tách</b> nội dung và trình bày.','Ba cách nhúng: <b>inline, internal, external</b>; external dùng chung nhiều trang.','Cú pháp: <b>bộ chọn { thuộc tính: giá trị; }</b>.','<b>Kế thừa</b>: con nhận từ cha; <b>thứ tự cuối cùng</b>: cùng trọng số, sau thắng.','Văn bản: font-*, color, <b>text-align</b>, <b>text-indent</b>, <b>line-height</b>.','Màu: tên, <b>#RRGGBB</b>, <b>rgb()</b>, <b>hsl()</b>.'],[('Nối tệp CSS','link trong head'),('Thụt dòng đầu','text-indent'),('Đỏ','#FF0000'),('Nền','background-color')],'Dùng ( ) hoặc = trong CSS; quên dấu ; ; nghĩ margin được kế thừa; nhầm xanh lá và xanh dương.',['Đơn vị <b>em</b> theo cỡ chữ.','<b>/* */</b> là chú thích.','Nhiều thuộc tính <b>không</b> kế thừa.'],['<b>CSS biến</b> (--ten).','<b>Phông web</b> (Google Fonts).','<b>@import</b>.'],
 [('Cách nhúng nào dùng chung nhiều trang?',),('Thuộc tính màu nền?',),('Thuộc tính thụt dòng đầu?',),('Mã thập lục phân màu đỏ?',),('Dấu kết thúc một khai báo?',)],
 [('<b>External</b> (link).',),('<b>background-color</b>.',),('<b>text-indent</b>.',),('<b>#FF0000</b>.',),('Dấu <b>;</b>.',)],
 [('Mức 1. Viết quy tắc cho h1 chữ xanh dương, căn giữa.',),('Mức 1. Viết thẻ link nối tệp style.css.',),('Mức 2. Đoạn văn căn đều, thụt 2em, giãn dòng 1.6.',),('Mức 2. Tiêu đề nền #1565C0, chữ trắng, đệm 8px.',),('Mức 3 (HSG). Cho body {color:blue} p {color:green} h1 {color:red}: màu của h1, p, h2, em trong p?',),('Mức 3 (HSG). Hai quy tắc h1 cùng bộ chọn (đỏ, căn giữa) rồi (căn trái): kết quả?',)],
 [('<code>h1{color:blue;text-align:center}</code>.',),('<code>&lt;link rel="stylesheet" href="style.css"&gt;</code>.',),('<code>text-align:justify; text-indent:2em; line-height:1.6</code>.',),('<code>background-color; color; padding</code>.',),('h1 đỏ; p xanh lá; h2 xanh dương (kế thừa); em xanh lá (kế thừa từ p).',),('Đỏ, căn trái.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Ba cách nhúng CSS vào trang HTML',EXW(c,T,'Ví dụ: ba cách nhúng cho kết quả giống nhau',
 'Ba cách nhúng: thuộc tính <b>style</b> trong thẻ, thẻ <b>&lt;style&gt;</b> trong head, tệp <b>.css</b> ngoài dùng thẻ link.',
 '<p style="color:red">Cách 1: style trong thẻ</p>\n<style>p.b{color:red}</style>\n<p class="b">Cách 2: thẻ style trong head</p>\n<!-- Cách 3: <link rel="stylesheet" href="s.css"> -->','',
 'Hai dòng đầu đều đỏ. Cách 1 chỉ tác động một thẻ; cách 2 tác động cả trang; cách 3 dùng chung cho nhiều trang (sửa một nơi, cả website đổi).',h=110))
after(S,'Cú pháp một quy tắc CSS',EXW(c,T,'Ví dụ: đọc một quy tắc CSS',
 'Quy tắc: <b>bộ chọn { thuộc tính: giá trị; }</b>. Bộ chọn trả lời "áp dụng cho phần tử nào?", trong { } trả lời "áp dụng kiểu gì?".',
 '<h2>Tiêu đề</h2>\n<p>Đoạn văn một.</p>\n<p>Đoạn văn hai.</p>',
 'p {\n  color: blue;\n  font-size: 24px;\n}',
 'Bộ chọn <b>p</b> chọn mọi thẻ p, nên cả hai đoạn đổi sang xanh và cỡ 24px; h2 không bị ảnh hưởng.',h=160))
after(S,'Kế thừa trong CSS',EXW(c,T,'Ví dụ: màu chữ được kế thừa, khung thì không',
 'Thuộc tính về chữ (color, font…) được phần tử con <b>kế thừa</b>; thuộc tính khung (border, margin…) thì <b>không</b>.',
 '<div>Chữ trong div <span>và chữ trong span</span></div>',
 'div{color:green;border:2px solid #333;padding:6px}',
 'Chữ trong span cũng xanh lá (kế thừa color từ div). Nhưng span không có khung riêng: border không truyền xuống con.',h=90))
after(S,'Thứ tự cuối cùng (cascading)',EXW(c,T,'Ví dụ: hai quy tắc cùng chọn p, viết sau thắng',
 'Khi hai quy tắc <b>cùng độ mạnh</b> đặt giá trị khác nhau cho một thuộc tính, quy tắc <b>viết sau</b> thắng.',
 '<p>Đoạn này màu gì?</p>',
 'p{color:red}\np{color:blue}',
 'Kết quả xanh vì quy tắc xanh nằm dưới. Đổi thứ tự hai dòng thì kết quả đổi thành đỏ.',h=80))
after(S,'Các thuộc tính định dạng văn bản',EXW(c,T,'Ví dụ: thuộc tính định dạng văn bản',
 '<b>font-family</b> phông chữ, <b>font-size</b> cỡ chữ, <b>font-weight</b> đậm, <b>text-align</b> căn lề, <b>text-decoration</b> gạch chân/gạch ngang.',
 '<p class="a">Căn giữa, in đậm, cỡ 26px</p>\n<p class="b">Gạch ngang, nghiêng</p>',
 '.a{text-align:center;font-weight:bold;font-size:26px}\n.b{text-decoration:line-through;font-style:italic}',
 'Mỗi thuộc tính tác động một khía cạnh của chữ; thêm nhiều thuộc tính cách nhau bằng dấu chấm phẩy.',h=120))
after(S,'Đơn vị độ dài trong CSS',EXW(c,T,'Ví dụ: px, em và %',
 '<b>px</b> là cỡ tuyệt đối; <b>em</b> tính theo cỡ chữ của phần tử cha; <b>%</b> tính theo kích thước phần tử cha.',
 '<div class="cha">Cha 20px\n  <p class="a">con 2em = 40px</p>\n  <p class="b">con 50% chiều rộng cha</p>\n</div>',
 '.cha{font-size:20px;width:300px;border:1px solid #333}\n.a{font-size:2em;margin:0}\n.b{width:50%;background:#BBDEFB;margin:0}',
 'Chữ con 1 to gấp đôi cỡ cha (2em); nền xanh con 2 chỉ rộng bằng nửa khung cha. Cùng giá trị nhưng đơn vị khác nhau cho kết quả khác nhau.',h=190))
after(S,'Biểu diễn màu trong CSS',EXW(c,T,'Ví dụ: ba cách viết cùng một màu đỏ',
 'Màu viết bằng <b>tên</b> (red), <b>mã hex</b> (#FF0000) hoặc <b>rgb(255,0,0)</b>.',
 '<p class="a">Tên: red</p>\n<p class="b">Hex: #FF0000</p>\n<p class="c">RGB: rgb(255,0,0)</p>',
 '.a{color:red}\n.b{color:#FF0000}\n.c{color:rgb(255,0,0)}',
 'Ba dòng đỏ giống hệt nhau: ba cách viết khác nhau của cùng một màu. Hex gồm 3 cặp (R, G, B) từ 00 đến FF.',h=140))
after(S,'Màu chữ và màu nền',EXW(c,T,'Ví dụ: color và background-color',
 '<b>color</b> đổi màu <b>chữ</b>; <b>background-color</b> đổi màu <b>nền</b> của phần tử.',
 '<p class="a">Chữ trắng, nền xanh đậm</p>\n<p class="b">Chữ đỏ, nền vàng nhạt</p>',
 '.a{color:white;background-color:#1565C0;padding:6px}\n.b{color:#C62828;background-color:#FFF9C4;padding:6px}',
 'Hai thuộc tính độc lập: đổi color không đổi nền và ngược lại. Cần giữ tương phản để dễ đọc.',h=120))

mkdeck('w3a.html','CSS 3A · Nhúng, cú pháp, văn bản, màu',S)

# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w1b';B='WEB 1B'
TCSS='table{border-collapse:collapse}td,th{border:2px solid #1565C0;padding:5px 12px}th{background:#BBDEFB}'
T1='<table border="1">\n  <tr><th rowspan="2">Môn</th><th colspan="2">Điểm</th></tr>\n  <tr><th>GK</th><th>CK</th></tr>\n  <tr><td>Tin</td><td>9</td><td>8</td></tr>\n  <tr><td>Toán</td><td>7</td><td>8</td></tr>\n</table>'
S=[]
S.append(TITLE('TIN HỌC · WEB 1B','DANH SÁCH VÀ BẢNG<br>TRONG HTML','ul – ol – li, danh sách lồng nhau, table – tr – th – td, caption, colspan và rowspan, cách đếm thẻ td, trình bày bảng bằng CSS.',['ul','ol','table','colspan','rowspan']))
S.append(goals(c,B,['Viết <b>danh sách không thứ tự, có thứ tự, danh sách lồng nhau</b>.','Viết bảng đủ <b>table, tr, th, td, caption</b>.','Dùng <b>colspan</b> (gộp cột) và <b>rowspan</b> (gộp hàng).','<b>Vẽ lưới</b> để đếm đúng số thẻ td mỗi hàng và kích thước bảng.','Định dạng bảng bằng <b>CSS</b> (viền, border-collapse, đệm).'],['Danh sách','Bảng cơ bản','Ô gộp','Đếm thẻ td','Tự kiểm tra']))
S.append(LT(c,B+' · 1','Danh sách không thứ tự: ul – li',
 '<b>&lt;ul&gt;</b> (unordered list) là danh sách <b>không có thứ tự</b>, mỗi mục là một thẻ <b>&lt;li&gt;</b> (list item); trình duyệt hiển thị <b>dấu chấm đầu dòng</b>.',
 ['Dùng ul khi các mục <b>ngang hàng, thứ tự không quan trọng</b> như danh sách đồ dùng. Thẻ li <b>chỉ nằm trong</b> ul hoặc ol, không đặt li đứng riêng.',
  'Kiểu dấu đầu dòng đổi bằng CSS <code>list-style-type</code> (disc, circle, square, none). Giá trị <code>none</code> bỏ dấu, thường dùng khi làm menu.'],
 None,'',
 CODE('<ul>\n  <li>Bút</li>\n  <li>Thước</li>\n  <li>Vở</li>\n</ul>',20)+BROWSER('<ul><li>Bút</li><li>Thước</li><li>Vở</li></ul>','',h=110),
 'Thứ tự <b>không</b> quan trọng → <b>ul</b>; mỗi mục là <b>li</b>.',fs=20))
S.append(LT(c,B+' · 1','Danh sách có thứ tự: ol – li',
 '<b>&lt;ol&gt;</b> (ordered list) là danh sách <b>có thứ tự</b>: các mục li được <b>đánh số tự động</b> 1, 2, 3…',
 ['Thuộc tính <code>type</code> đổi kiểu đánh số: <code>1</code> (số), <code>a</code>, <code>A</code> (chữ cái), <code>i</code>, <code>I</code> (số La Mã). Thuộc tính <code>start</code> chọn số bắt đầu, ví dụ <code>start="5"</code> bắt đầu từ 5.',
  'Dùng ol khi <b>thứ tự quan trọng</b>: các bước thực hiện, bảng xếp hạng. Muốn chấm tròn thì dùng ul.'],
 T(tr('Thuộc tính','Tác dụng',h=True)+tr('type="1"','1, 2, 3 (mặc định)')+tr('type="a"','a, b, c')+tr('type="I"','I, II, III')+tr('start="5"','bắt đầu từ 5')),'Thuộc tính của ol',
 BROWSER('<ol type="a" start="3"><li>Mục c</li><li>Mục d</li></ol>','',h=100),
 '<b>ol</b> khi thứ tự quan trọng; <b>type</b> đổi kiểu số, <b>start</b> chọn số bắt đầu.',fs=20,corepos='left'))
S.append(LT(c,B+' · 1','Danh sách lồng nhau',
 '<b>Danh sách lồng nhau</b> là danh sách có mục con: đặt <b>một ul hoặc ol bên trong thẻ li</b> của mục cha.',
 ['Quy tắc quan trọng: danh sách con nằm <b>trong li</b> của mục cha, <b>không</b> đặt trực tiếp trong ul cha. Viết sai sẽ làm cây HTML không hợp lệ dù trình duyệt vẫn hiển thị.',
  'Mỗi cấp thụt vào và đổi kiểu dấu đầu dòng tự động. Có thể lồng nhiều cấp và trộn ul với ol.'],
 None,'',
 CODE('<ul>\n  <li>Web\n    <ul>\n      <li>HTML</li>\n      <li>CSS</li>\n    </ul>\n  </li>\n  <li>Python</li>\n</ul>',17),
 'Danh sách con đặt <b>trong thẻ li</b> của mục cha, không đặt thẳng trong ul cha.',fs=20))
S.append(LT(c,B+' · 1','Danh sách làm menu điều hướng',
 'Menu của website thường được viết dưới dạng <b>ul</b>, mỗi <b>li</b> chứa một <b>liên kết a</b>, đặt trong thẻ ngữ nghĩa <b>nav</b>.',
 ['Cách làm này đúng ngữ nghĩa: menu thực chất là một danh sách các liên kết. Sau đó CSS bỏ dấu chấm bằng <code>list-style: none</code> và xếp ngang bằng <code>display: flex</code> hoặc <code>inline-block</code>.',
  'Lợi ích: mã HTML rõ ràng, trình đọc màn hình đọc đúng là “danh sách 3 mục”, và đổi giao diện chỉ cần sửa CSS.'],
 None,'',
 CODE('<nav>\n  <ul>\n    <li><a href="a.html">Trang chủ</a></li>\n    <li><a href="b.html">Giới thiệu</a></li>\n  </ul>\n</nav>',17),
 'Menu = <b>nav &gt; ul &gt; li &gt; a</b>; CSS biến thành thanh ngang.',fs=20))
# bảng
S.append(LT(c,B+' · 2','Bảng: table, tr, th, td',
 '<b>Bảng</b> trong HTML được dựng theo <b>từng hàng</b>: <b>table</b> bao toàn bộ, mỗi hàng là <b>tr</b> (table row), trong hàng có các ô <b>th</b> (ô tiêu đề) hoặc <b>td</b> (ô dữ liệu).',
 ['Thẻ <b>th</b> mặc định in đậm và căn giữa, dùng cho tiêu đề cột hoặc hàng. Thẻ <b>td</b> chứa dữ liệu. HTML <b>không có thẻ cột</b>: số cột được suy ra từ số ô trong hàng.',
  'Bảng chỉ dùng để trình bày <b>dữ liệu dạng bảng</b>, không dùng để dàn trang. Có thể thêm <code>caption</code> để đặt tên bảng, <code>thead</code>, <code>tbody</code> để nhóm các hàng.'],
 None,'',
 CODE('<table>\n  <tr><th>Môn</th><th>Điểm</th></tr>\n  <tr><td>Tin</td><td>9</td></tr>\n  <tr><td>Toán</td><td>8</td></tr>\n</table>',19)+BROWSER('<table border="1" cellpadding="6" style="border-collapse:collapse"><tr><th>Môn</th><th>Điểm</th></tr><tr><td>Tin</td><td>9</td></tr><tr><td>Toán</td><td>8</td></tr></table>','',h=110),
 'Bảng dựng <b>theo hàng</b>: <b>tr</b> chứa <b>th</b>/<b>td</b>; số cột = số ô trong hàng.',fs=20))
S.append(TB(c,B+' · 2','Các thẻ của bảng',['Thẻ','Ý nghĩa','Ghi chú'],[['<code>&lt;table&gt;</code>','bảng','thuộc tính border chỉ để minh hoạ'],['<code>&lt;caption&gt;</code>','tiêu đề của bảng','đặt ngay sau table'],['<code>&lt;tr&gt;</code>','một <b>hàng</b>','chứa các th, td'],['<code>&lt;th&gt;</code>','ô <b>tiêu đề</b>','đậm, căn giữa mặc định'],['<code>&lt;td&gt;</code>','ô <b>dữ liệu</b>','nội dung của bảng'],['<code>&lt;thead&gt; &lt;tbody&gt; &lt;tfoot&gt;</code>','nhóm hàng đầu, thân, cuối','giúp cấu trúc rõ ràng']],note=KEY('Ô <b>tiêu đề</b> dùng <b>th</b>; ô <b>dữ liệu</b> dùng <b>td</b>; <b>hàng</b> là <b>tr</b>; <b>tiêu đề bảng</b> là <b>caption</b>.')))
S.append(LT(c,B+' · 2','Định dạng bảng bằng CSS',
 'Bảng HTML mặc định không có viền. Ta dùng CSS để đặt <b>viền</b>, <b>khoảng đệm</b> và <b>gộp viền</b> cho gọn.',
 ['Đặt <code>border: 1px solid #888</code> cho <b>td, th</b> để mỗi ô có viền; nhưng viền của các ô kề nhau tạo thành <b>viền đôi</b>. Thuộc tính <code>border-collapse: collapse</code> đặt cho <b>table</b> sẽ gộp hai viền thành một.',
  '<code>padding</code> tạo khoảng đệm trong ô cho dễ đọc; <code>text-align</code> căn chữ trong ô; <code>background-color</code> tô nền hàng tiêu đề.'],
 None,'',
 CODE('table { border-collapse: collapse; }\nth, td {\n  border: 1px solid #888;\n  padding: 8px;\n}',19),
 '<b>border-collapse: collapse</b> gộp viền ô thành <b>một đường</b>; viền đặt cho <b>td, th</b>.',fs=20))
# ô gộp
S.append(LT(c,B+' · 3','colspan: gộp ô theo chiều ngang',
 '<b>colspan="n"</b> làm một ô <b>chiếm n cột</b> liên tiếp trên cùng hàng.',
 ['Khi một ô dùng colspan="2" thì <b>hàng đó phải viết ít thẻ hơn</b>: ô gộp tính là một thẻ nhưng chiếm hai cột, nên tổng (số ô + phần gộp thêm) bằng số cột của bảng.',
  'Ví dụ hàng tiêu đề chung cho cả bảng 3 cột chỉ cần <b>một</b> thẻ th với <code>colspan="3"</code>.'],
 None,'',
 CODE('<tr><th colspan="3">BẢNG ĐIỂM</th></tr>\n<tr><td>A</td><td>B</td><td>C</td></tr>',19)+BROWSER('<table border="1" cellpadding="6" style="border-collapse:collapse"><tr><th colspan="3">BẢNG ĐIỂM</th></tr><tr><td>A</td><td>B</td><td>C</td></tr></table>','',h=100),
 '<b>colspan="2"</b> chiếm <b>2 cột</b>; hàng đó cần <b>ít thẻ hơn</b> số cột.',fs=20))
S.append(LT(c,B+' · 3','rowspan: gộp ô theo chiều dọc',
 '<b>rowspan="n"</b> làm một ô <b>chiếm n hàng</b> liên tiếp trong cùng cột.',
 ['Ô dùng rowspan <b>chiếm chỗ ở hàng dưới</b>, vì vậy ở các hàng bị chiếm ta <b>không viết thẻ cho vị trí đó</b>. Quên điều này làm các ô bị đẩy sang phải và bảng lệch cột.',
  'Mẹo: <b>vẽ lưới</b> số hàng × số cột, tô các ô bị gộp rồi mới đếm số thẻ cần viết ở mỗi hàng.'],
 None,'',
 CODE('<tr><td rowspan="2">A</td><td>B</td><td>C</td></tr>\n<tr><td>D</td><td>E</td></tr>',19)+BROWSER('<table border="1" cellpadding="6" style="border-collapse:collapse"><tr><td rowspan="2">A</td><td>B</td><td>C</td></tr><tr><td>D</td><td>E</td></tr></table>','',h=100),
 'Ô <b>rowspan</b> chiếm chỗ hàng dưới → hàng dưới <b>viết ít thẻ hơn</b>.',fs=20))
S.append(S2(c,B+' · 3','Bảng kết hợp rowspan và colspan',card('Đọc đoạn mã',CODE(T1,17)),BROWSER(T1,TCSS,h=250)+KEY('Ô <b>“Môn”</b> gộp <b>2 hàng</b>; ô <b>“Điểm”</b> gộp <b>2 cột</b>.')))
S.append(TB(c,B+' · 3','Vẽ lưới để đếm: bảng trên là 3 cột × 4 hàng',['','cột 1','cột 2','cột 3'],[['<b>hàng 1</b>','<b>Môn</b> (rowspan 2)','<b>Điểm</b> (colspan 2)','← (thuộc Điểm)'],['<b>hàng 2</b>','↑ (thuộc Môn)','GK','CK'],['<b>hàng 3</b>','Tin','9','8'],['<b>hàng 4</b>','Toán','7','8']],note=KEY('Hàng 1 có <b>2</b> thẻ (Môn, Điểm); hàng 2 có <b>2</b> thẻ (GK, CK); hàng 3 và 4 có <b>3</b> thẻ td. Tổng diện tích = <b>12 ô lưới</b> = 3 × 4.')))
S.append(S2(c,B+' · 3','Cách đếm số thẻ td: ba bước',card('Quy trình chắc chắn',STEPS(['<b>Xác định số cột</b>: hàng có tổng (số ô + phần colspan) lớn nhất.','<b>Vẽ lưới</b> hàng × cột, tô các ô bị <b>colspan / rowspan</b> chiếm.','Với <b>mỗi hàng</b>, số thẻ cần viết = số ô lưới <b>chưa bị chiếm</b> từ trái sang phải, trừ các ô gộp tính một thẻ.'])+WARN('Đừng đếm số thẻ theo “số ô nhìn thấy”: ô gộp tính <b>một thẻ</b> nhưng chiếm nhiều ô lưới.')),CODE('<!-- Bảng 3 cột, 3 hàng -->\n<tr><th colspan="3">Tiêu đề</th></tr>      <!-- 1 thẻ -->\n<tr><td rowspan="2">A</td><td>B</td><td>C</td></tr> <!-- 3 thẻ -->\n<tr><td>D</td><td>E</td></tr>              <!-- 2 thẻ -->',17)+KEY('Hàng 3 chỉ cần <b>2</b> thẻ td vì cột 1 đã bị ô “A” (rowspan) chiếm.')))
S.append(S2(c,B+' · 3','Kết quả của bảng trên',card('Hiển thị thật',P('Hàng 1: ô “Tiêu đề” trải cả 3 cột.','Ô “A” trải hai hàng nên D, E nằm ở <b>cột 2 và 3</b> của hàng 3.')),BROWSER('<table><tr><th colspan="3">Tiêu đề</th></tr><tr><td rowspan="2">A</td><td>B</td><td>C</td></tr><tr><td>D</td><td>E</td></tr></table>',TCSS,h=190)+KEY('Số cột 3; hàng 1: <b>1</b> thẻ; hàng 2: <b>3</b> thẻ; hàng 3: <b>2</b> thẻ.')))
S.append(S2(c,B+' · 3','Bảng lịch học: ví dụ thực tế',card('Bảng phức hợp',P('Thời khoá biểu: ô “Sáng” gộp 2 hàng, ô “Tin học” gộp 2 cột.')),CODE('<table>\n <tr><th></th><th>Thứ 2</th><th>Thứ 3</th></tr>\n <tr><th rowspan="2">Sáng</th>\n     <td>Toán</td><td>Văn</td></tr>\n <tr><td colspan="2">Tin học</td></tr>\n</table>',19)+BROWSER('<table><tr><th></th><th>Thứ 2</th><th>Thứ 3</th></tr><tr><th rowspan="2">Sáng</th><td>Toán</td><td>Văn</td></tr><tr><td colspan="2">Tin học</td></tr></table>',TCSS,h=160)))
S.append(S2(c,B+' · 3','Các lỗi hay gặp với bảng',card('Cần tránh',ul(['<b>Thiếu</b> thẻ đóng <code>&lt;/tr&gt;</code> hoặc <code>&lt;/td&gt;</code>.','Viết <b>td ngoài tr</b>.','Quên giảm số thẻ ở hàng dưới khi dùng <b>rowspan</b>.','Dùng bảng để <b>bố cục trang</b> (nên dùng CSS).','Quên <b>border-collapse</b> nên viền bị kép.'],7)),CODE('<table>\n  <tr><td rowspan="2">A</td><td>B</td></tr>\n  <tr><td>C</td><td>D</td></tr>  <!-- dư 1 ô -->\n</table>',21)+BROWSER('<table><tr><td rowspan="2">A</td><td>B</td></tr><tr><td>C</td><td>D</td></tr></table>',TCSS,h=130,lab='Bảng bị lệch: thêm một cột ngoài ý muốn')))
S+=web_cmds(c,B,'w1b')
S.append(SELF(c,B+' · 4','Tự kiểm tra: số cột và số hàng','Bảng sau có bao nhiêu hàng, bao nhiêu cột? Ô tiêu đề “Điểm” chiếm mấy cột? Hàng đầu cần thêm td không?','<table>\n  <tr><th colspan="2">Điểm</th></tr>\n  <tr><td>Toán</td><td>9</td></tr>\n  <tr><td>Tin</td><td>10</td></tr>\n</table>',P('Có <b>3</b> thẻ tr → <b>3 hàng</b>.','Hàng 2 có 2 ô nên bảng có <b>2 cột</b> (không phải 3).','“Điểm” có <code>colspan="2"</code> → chiếm <b>2 cột</b>; hàng đầu <b>không cần thêm td</b>.'),21))
S.append(SELF(c,B+' · 4','Tự kiểm tra (HSG): rowspan – colspan','Bảng dưới đây có cấu trúc lưới nào? Hàng thứ ba có mấy thẻ td? Tổng diện tích các ô?',T1,P('Hàng 1: Môn (rowspan 2) + Điểm (colspan 2) → <b>3 cột</b>. Số hàng: 4 → lưới <b>3 cột × 4 hàng</b>.','Hàng 3 (Tin): có <b>3 thẻ td</b> (Tin, 9, 8): ô “Môn” chỉ chiếm 2 hàng đầu.','Tổng diện tích = 3 × 4 = <b>12 ô lưới</b> (Môn 2 + Điểm 2 + GK 1 + CK 1 + 6 ô dữ liệu).'),17))
S.append(SELF(c,B+' · 4','Tự kiểm tra (HSG): rowspan và số thẻ ở hàng dưới','Bảng 3 cột, 3 hàng. Hàng 1 có một ô colspan="3"; hàng 2 có ô cột 1 với rowspan="2". Hàng 1, hàng 2, hàng 3 lần lượt cần mấy thẻ td/th?','<tr><th colspan="3">T</th></tr>\n<tr><td rowspan="2">A</td><td>B</td><td>C</td></tr>\n<tr><td>D</td><td>E</td></tr>',P('Hàng 1: một ô trải cả 3 cột → <b>1</b> thẻ.','Hàng 2: A (rowspan 2), B, C → <b>3</b> thẻ.','Hàng 3: cột 1 bị A chiếm → chỉ viết D, E → <b>2</b> thẻ.'),19))
S+=END(c,B,['<b>ul</b>: chấm đầu dòng; <b>ol</b>: đánh số; mục là <b>li</b>; danh sách con đặt <b>trong li</b>.','Bảng: <b>table → tr → th / td</b>; <b>caption</b> là tiêu đề bảng.','<b>colspan</b> gộp cột; <b>rowspan</b> gộp hàng.','Đếm thẻ: <b>vẽ lưới</b> rồi trừ các ô đã bị chiếm.','Định dạng bảng bằng <b>CSS</b>: border, border-collapse, padding.','Menu website thực chất là <b>ul chứa liên kết</b>.'],[('Đánh số 1, 2, 3','ol'),('Ô tiêu đề','th'),('Gộp 2 cột','colspan="2"'),('Gộp 2 hàng','rowspan="2"')],'Thiếu giảm số thẻ ở hàng dưới khi rowspan; td ngoài tr; ul con ngoài li.',['Cột <b>không có thẻ riêng</b>.','<b>rowspan</b> làm hàng dưới ít thẻ hơn.','Ô gộp tính <b>1 thẻ</b> nhưng nhiều ô lưới.','Danh sách lồng: ul <b>trong</b> li.'],['<b>Bảng đáp ứng</b> (cuộn ngang trên điện thoại).','<b>CSS Grid</b> thay bảng cho bố cục.','<b>aria</b> cho bảng dễ tiếp cận.'],
 [('Thẻ nào tạo ô tiêu đề?',),('Thẻ nào tạo danh sách đánh số?',),('Thẻ tạo tiêu đề của bảng?',),('Thuộc tính gộp hai ô liên tiếp trên cùng một hàng?',),('Bảng 3 cột, hàng 1 có ô colspan="3": hàng 1 cần mấy thẻ?',)],
 [('<b>th</b>.',),('<b>ol</b>.',),('<b>caption</b>.',),('<b>colspan</b>.',),('<b>1</b> thẻ.',)],
 [('Mức 1. Viết danh sách các bước nấu mì (4 bước) bằng ol.',),('Mức 1. Viết bảng 3 hàng × 2 cột điểm Toán, Văn, Anh.',),('Mức 2. Danh sách lồng: Phần cứng (CPU, RAM) và Phần mềm (Hệ điều hành, Ứng dụng).',),('Mức 2. Bảng thời khoá biểu 3 cột, có một ô colspan="3" làm tiêu đề.',),('Mức 3 (HSG). Viết bảng 4 hàng × 3 cột có ô A rowspan="3" ở cột 1 và ô B colspan="2" ở hàng 4.',),('Mức 3 (HSG). Cho đoạn mã bảng cho trước, tính diện tích lưới và số thẻ mỗi hàng; chỉ ra thẻ td dư thừa.',)],
 [('<code>&lt;ol&gt;&lt;li&gt;…&lt;/li&gt;&lt;/ol&gt;</code> (4 thẻ li).',),('3 tr, mỗi tr 2 td.',),('<code>ul &gt; li &gt; ul &gt; li</code>.',),('<code>&lt;tr&gt;&lt;th colspan="3"&gt;…&lt;/th&gt;&lt;/tr&gt;</code>.',),('Hàng 1: A + 2 ô; hàng 2, 3: 2 ô mỗi hàng; hàng 4: A đã chiếm nên chỉ viết B (colspan 2).',),('Vẽ lưới 3 bước như slide “Cách đếm số thẻ td”.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'
after(S,'Danh sách không thứ tự: ul – li',EXW(c,T,'Ví dụ: danh sách không thứ tự',
 '<b>ul</b> là danh sách <b>không thứ tự</b>; mỗi mục viết trong một thẻ <b>li</b> và có dấu chấm đầu dòng.',
 '<ul>\n  <li>Python</li>\n  <li>HTML</li>\n  <li>SQL</li>\n</ul>','',
 'Ba thẻ li cho ba dòng, mỗi dòng có dấu chấm tròn. Đổi thứ tự các li thì danh sách vẫn đúng nghĩa vì không có số thứ tự.',h=150))
after(S,'Danh sách có thứ tự: ol – li',EXW(c,T,'Ví dụ: danh sách có thứ tự',
 '<b>ol</b> đánh số tự động 1, 2, 3…; thuộc tính <b>type</b> đổi kiểu đánh số (a, A, i, I).',
 '<ol>\n  <li>Mở trình duyệt</li>\n  <li>Gõ địa chỉ</li>\n  <li>Nhấn Enter</li>\n</ol>\n<ol type="A">\n  <li>Mục A</li>\n  <li>Mục B</li>\n</ol>','',
 'Danh sách đầu tự đánh số 1, 2, 3; danh sách sau có type="A" nên đánh A, B. Không phải gõ số bằng tay.',h=200))
after(S,'Danh sách lồng nhau',EXW(c,T,'Ví dụ: danh sách lồng nhau',
 'Muốn tạo danh sách con, đặt một <b>ul hoặc ol bên TRONG một thẻ li</b>.',
 '<ul>\n  <li>Ngôn ngữ\n    <ul>\n      <li>Python</li>\n      <li>HTML</li>\n    </ul>\n  </li>\n  <li>Phần mềm</li>\n</ul>','',
 'Python và HTML thụt vào và có dấu chấm khác (hình tròn rỗng) vì chúng nằm trong ul con, ul con nằm trong li "Ngôn ngữ".',h=170))
after(S,'Danh sách làm menu điều hướng',EXW(c,T,'Ví dụ: danh sách thành menu ngang',
 'Menu của website thường là một <b>ul</b> các liên kết, dùng CSS để xếp <b>ngang</b>.',
 '<ul>\n  <li><a href="#">Trang chủ</a></li>\n  <li><a href="#">Bài học</a></li>\n  <li><a href="#">Liên hệ</a></li>\n</ul>',
 'ul{list-style:none;padding:0;margin:0}\nli{display:inline-block;margin-right:14px}',
 'Nhờ <b>list-style:none</b> mất dấu chấm và <b>display:inline-block</b> các li nằm trên một hàng: cùng thẻ ul/li nhưng giao diện thành menu.',h=110))
after(S,'Bảng: table, tr, th, td',EXW(c,T,'Ví dụ: bảng hai hàng ba cột',
 'Bảng xây từng <b>hàng</b>: <b>table</b> › <b>tr</b> (hàng) › <b>th</b> (ô tiêu đề) hoặc <b>td</b> (ô dữ liệu).',
 '<table border="1">\n  <tr><th>Tên</th><th>Toán</th><th>Tin</th></tr>\n  <tr><td>An</td><td>8</td><td>9</td></tr>\n</table>','',
 'Có 2 thẻ tr nên 2 hàng; mỗi hàng 3 ô nên 3 cột. Ô th (tiêu đề) mặc định đậm và căn giữa, ô td bình thường.',h=120))
after(S,'Các thẻ của bảng',EXW(c,T,'Ví dụ: caption và không có thẻ "cột"',
 '<b>caption</b> là tiêu đề của bảng. HTML <b>không có thẻ cột</b>: cột chỉ là các ô cùng vị trí ở các hàng.',
 '<table border="1">\n  <caption>Điểm kiểm tra</caption>\n  <tr><th>Tên</th><th>Điểm</th></tr>\n  <tr><td>An</td><td>9</td></tr>\n  <tr><td>Bình</td><td>8</td></tr>\n</table>','',
 'Dòng "Điểm kiểm tra" nằm trên bảng nhờ caption. Cột "Điểm" gồm các ô thứ hai của mỗi hàng; số cột do hàng nhiều ô nhất quyết định.',h=160))
after(S,'Định dạng bảng bằng CSS',EXW(c,T,'Ví dụ: kẻ khung và tô màu bằng CSS',
 'Thay thuộc tính cũ border bằng CSS: <b>border</b>, <b>border-collapse</b>, <b>padding</b>, <b>background</b>.',
 '<table>\n  <tr><th>Tên</th><th>Điểm</th></tr>\n  <tr><td>An</td><td>9</td></tr>\n</table>',
 'table{border-collapse:collapse}\nth,td{border:1px solid #333;padding:6px 14px}\nth{background:#BBDEFB}',
 '<b>border-collapse: collapse</b> gộp hai khung liền nhau thành một đường; <b>padding</b> tạo khoảng thở trong ô; th được tô nền xanh.',h=120))
after(S,'colspan: gộp ô theo chiều ngang',EXW(c,T,'Ví dụ: colspan gộp 3 cột',
 '<b>colspan="3"</b> làm một ô chiếm <b>3 cột</b> nằm ngang, nên hàng đó chỉ cần <b>1 thẻ td</b>.',
 '<table border="1">\n  <tr><td colspan="3">Tiêu đề chiếm 3 cột</td></tr>\n  <tr><td>A</td><td>B</td><td>C</td></tr>\n</table>','',
 'Hàng 1 chỉ viết 1 thẻ td mà trải hết 3 cột; hàng 2 cần đủ 3 thẻ td. Tổng "ô lưới" mỗi hàng đều bằng 3.',h=120))
after(S,'rowspan: gộp ô theo chiều dọc',EXW(c,T,'Ví dụ: rowspan gộp 2 hàng',
 '<b>rowspan="2"</b> làm một ô chiếm <b>2 hàng</b>; hàng dưới viết <b>ít thẻ td hơn</b> một thẻ.',
 '<table border="1">\n  <tr><td rowspan="2">Nhóm 1</td><td>An</td></tr>\n  <tr><td>Bình</td></tr>\n</table>','',
 'Ô "Nhóm 1" cao hai hàng. Hàng 2 chỉ có 1 thẻ td (Bình) vì cột 1 của hàng 2 đã bị ô "Nhóm 1" chiếm.',h=110))
after(S,'Bảng kết hợp rowspan và colspan',EXW(c,T,'Ví dụ: vừa rowspan vừa colspan',
 'Khi có cả hai, <b>vẽ lưới hàng × cột</b> rồi tô các ô bị gộp trước khi đếm thẻ td.',
 '<table border="1">\n  <tr><td colspan="3">Lịch</td></tr>\n  <tr><td rowspan="2">Sáng</td><td>Toán</td><td>Tin</td></tr>\n  <tr><td>Văn</td><td>Anh</td></tr>\n</table>','',
 'Bảng có 3 cột, 3 hàng. Số thẻ td: hàng 1 có 1; hàng 2 có 3; hàng 3 chỉ có 2 (cột 1 đã bị "Sáng" chiếm). Tổng 6 thẻ td, dù lưới có 9 ô.',h=150))

mkdeck('w1b.html','Web 1B · Danh sách và bảng',S)

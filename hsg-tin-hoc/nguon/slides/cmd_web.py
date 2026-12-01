exec(open('ex_web.py',encoding='utf-8').read())
# -*- coding: utf-8 -*-
# Slide "LỆNH" cho các bài Web: cú pháp tô màu + thuộc tính + ví dụ + kết quả dựng thật.
def web_cmds(c,B,deck):
    n=[0]
    def tg():
        n[0]+=1; return B+' · Lệnh '+str(n[0])
    L=[]
    if deck=='w1a':
        L.append(CMD(c,tg(),'Lệnh: cấu trúc tài liệu HTML','Khung của một trang HTML',
         '<!DOCTYPE html>\n<html lang="vi">\n  <head> … </head>\n  <body> … </body>\n</html>',
         [('<!DOCTYPE html>','khai báo cho trình duyệt biết đây là tài liệu HTML5 (đặt dòng đầu tiên).'),
          ('html lang="vi"','phần tử gốc chứa toàn bộ trang; lang cho biết ngôn ngữ (vi = tiếng Việt).'),
          ('head','thông tin về trang, KHÔNG hiện ra khung nội dung',['<code>&lt;title&gt;</code>: tiêu đề hiện trên tab','<code>&lt;meta charset="UTF-8"&gt;</code>: bảng mã tiếng Việt']),
          ('body','toàn bộ nội dung nhìn thấy: chữ, ảnh, bảng, liên kết…')],
         '<!DOCTYPE html>\n<html lang="vi">\n<head>\n  <meta charset="UTF-8">\n  <title>Trang của em</title>\n</head>\n<body>\n  <h1>Xin chào</h1>\n</body>\n</html>',
         BROWSER('<h1 style="margin:2px;font-size:22px">Xin chào</h1>','',h=50,url='Trang của em'),'<b>title</b> hiện trên tab; <b>body</b> hiện ở khung trang.'))
        L.append(CMD(c,tg(),'Lệnh: tiêu đề h1–h6 và đoạn văn p','Tiêu đề và đoạn văn',
         '<h1> … </h1>   …   <h6> … </h6>\n<p> … </p>',
         [('h1 … h6','tiêu đề 6 cấp; h1 lớn nhất, quan trọng nhất; h6 nhỏ nhất.',['Mỗi trang nên có <b>một</b> h1']),
          ('p','đoạn văn bản; trình duyệt tự thêm khoảng cách trên và dưới đoạn.'),
          ('Chú ý','nhiều khoảng trắng hoặc xuống dòng trong mã vẫn chỉ hiện <b>một</b> dấu cách.')],
         '<h1>Tin học 12</h1>\n<h3>Bài 1</h3>\n<p>HTML là ngôn ngữ\n   đánh dấu siêu văn bản.</p>',
         BROWSER('<h1 style="margin:4px 0">Tin học 12</h1><h3 style="margin:4px 0">Bài 1</h3><p style="margin:4px 0">HTML là ngôn ngữ đánh dấu siêu văn bản.</p>','',h=150),'Xuống dòng trong mã <b>không</b> làm xuống dòng trên trang.'))
        L.append(CMD(c,tg(),'Lệnh: br, hr và định dạng chữ','Xuống dòng, đường kẻ và định dạng chữ',
         '<br>   <hr>\n<b> … </b>  <i> … </i>  <u> … </u>\n<sub> … </sub>  <sup> … </sup>',
         [('br','xuống dòng (thẻ rỗng, không có thẻ đóng).'),('hr','đường kẻ ngang phân cách nội dung (thẻ rỗng).'),
          ('b / strong','chữ <b>đậm</b>; strong còn mang nghĩa “quan trọng”.'),('i / em','chữ <i>nghiêng</i>; em nhấn mạnh.'),('u','chữ gạch chân.'),
          ('sub / sup','chỉ số dưới (H<sub>2</sub>O) / chỉ số trên (x<sup>2</sup>).')],
         '<p>Dòng 1<br>Dòng 2</p>\n<hr>\n<p>H<sub>2</sub>O và x<sup>2</sup></p>\n<p><b>Đậm</b>, <i>nghiêng</i>, <u>gạch</u></p>',
         BROWSER('<p style="margin:2px 0">Dòng 1<br>Dòng 2</p><hr><p style="margin:2px 0">H<sub>2</sub>O và x<sup>2</sup></p><p style="margin:2px 0"><b>Đậm</b>, <i>nghiêng</i>, <u>gạch</u></p>','',h=200)))
        L.append(CMD(c,tg(),'Lệnh: div, span, id và class','Thẻ khối, thẻ nội tuyến và định danh',
         '<div id="…" class="…"> … </div>\n<span class="…"> … </span>',
         [('div','thẻ KHỐI: chiếm cả dòng, dùng để gom nhóm nhiều phần tử.'),('span','thẻ NỘI TUYẾN: chỉ rộng bằng nội dung, dùng đánh dấu một đoạn chữ.'),
          ('id="…"','tên DUY NHẤT của một phần tử trong trang (CSS chọn bằng #).'),('class="…"','tên NHÓM, nhiều phần tử có thể cùng class (CSS chọn bằng dấu chấm).')],
         '<div id="dau" class="khung">Khối 1</div>\n<div class="khung">Khối 2</div>\n<p>Chữ <span class="do">đỏ</span> trong dòng</p>',
         BROWSER('<div style="border:2px solid #555;margin:3px">Khối 1</div><div style="border:2px solid #555;margin:3px">Khối 2</div><p style="margin:3px">Chữ <span style="color:#d00">đỏ</span> trong dòng</p>','',h=150),'div <b>xuống dòng riêng</b>; span <b>nằm trong dòng</b>.'))
    if deck=='w1b':
        L.append(CMD(c,tg(),'Lệnh: danh sách ul, ol, li','Tạo danh sách',
         '<ul> <li> … </li> </ul>\n<ol type="…" start="…"> <li> … </li> </ol>',
         [('ul','danh sách KHÔNG thứ tự (dấu chấm đầu dòng).'),('ol','danh sách CÓ thứ tự (1, 2, 3…).',['<code>type="A"</code>: đánh A, B, C','<code>start="3"</code>: bắt đầu từ số 3']),('li','một mục của danh sách; luôn nằm trong ul hoặc ol.')],
         '<ul>\n  <li>Web</li>\n  <li>Python</li>\n</ul>\n<ol start="3">\n  <li>CSDL</li>\n  <li>Mạng</li>\n</ol>',
         BROWSER('<ul style="margin:2px"><li>Web</li><li>Python</li></ul><ol start="3" style="margin:2px"><li>CSDL</li><li>Mạng</li></ol>','',h=150)))
        L.append(CMD(c,tg(),'Lệnh: bảng table, tr, th, td','Tạo bảng',
         '<table border="1">\n  <tr> <th> … </th> </tr>\n  <tr> <td> … </td> </tr>\n</table>',
         [('table','bảng; border="1" kẻ viền (hoặc dùng CSS).'),('tr','một HÀNG (table row).'),('th','ô TIÊU ĐỀ: chữ đậm, căn giữa.'),('td','ô DỮ LIỆU thường (table data).'),
          ('Đếm','số cột = số ô (td/th) nhiều nhất trên một hàng.')],
         '<table border="1">\n <tr><th>Tên</th><th>Điểm</th></tr>\n <tr><td>An</td><td>9</td></tr>\n <tr><td>Bình</td><td>8</td></tr>\n</table>',
         BROWSER('<table border="1" style="border-collapse:collapse;margin:4px"><tr><th>Tên</th><th>Điểm</th></tr><tr><td>An</td><td>9</td></tr><tr><td>Bình</td><td>8</td></tr></table>','',h=130)))
        L.append(CMD(c,tg(),'Lệnh: colspan và rowspan','Gộp ô trong bảng',
         '<td colspan="n"> … </td>\n<td rowspan="m"> … </td>',
         [('colspan="n"','ô trải ngang qua n CỘT (gộp các ô cùng hàng).'),('rowspan="m"','ô trải dọc qua m HÀNG; hàng bên dưới phải BỎ bớt ô tương ứng.'),
          ('Quy tắc','tổng số cột mỗi hàng (kể cả ô bị gộp) phải bằng nhau.')],
         '<table border="1">\n <tr><th colspan="2">Điểm</th></tr>\n <tr><td rowspan="2">An</td><td>9</td></tr>\n <tr><td>8</td></tr>\n</table>',
         BROWSER('<table border="1" style="border-collapse:collapse;margin:4px"><tr><th colspan="2">Điểm</th></tr><tr><td rowspan="2">An</td><td>9</td></tr><tr><td>8</td></tr></table>','',h=130),'Ô “An” chiếm 2 hàng nên hàng thứ ba chỉ còn <b>1 ô</b>.'))
    if deck=='w1c':
        L.append(CMD(c,tg(),'Lệnh: liên kết a','Chèn liên kết vào trang web',
         '<a href="…" target="…"> nội dung </a>',
         [('href','địa chỉ đích của liên kết',['Tương đối: href=“thong_tin.html”','Tuyệt đối: href=“https://www.google.com/”','Nội trang: href=“#muc2” (đến phần tử có id=“muc2”)']),
          ('target','nơi mở liên kết',['<code>_self</code>: mở ngay tab hiện tại (mặc định)','<code>_blank</code>: mở tab mới']),
          ('Nội dung','chữ hoặc ảnh nằm giữa hai thẻ; người dùng nhấp vào đó.')],
         '<a href="thong_tin.html">Giới thiệu</a>\n<a href="https://www.google.com"\n   target="_blank">Google</a>',
         BROWSER('<a href="#">Giới thiệu</a><br><a href="#">Google</a>','',h=90),'Liên kết ra ngoài website → <b>tuyệt đối</b>; trong cùng website → <b>tương đối</b>.'))
        L.append(CMD(c,tg(),'Lệnh: chèn ảnh img','Chèn hình ảnh vào trang web',
         '<img src="…" alt="…" width="…" height="…">',
         [('src','đường dẫn đến tệp ảnh',['Tương đối: src=“anh/logo.png”','Tuyệt đối: src=“https://…/logo.png”']),('alt','văn bản thay thế: hiện khi ảnh lỗi, và để máy đọc màn hình đọc cho người khiếm thị.'),
          ('width, height','chiều rộng, chiều cao (px). Chỉ đặt một giá trị thì ảnh giữ nguyên tỉ lệ.'),('Chú ý','img là thẻ RỖNG: không có thẻ đóng.')],
         '<img src="logo.png" alt="Logo trường"\n     width="120">',
         BROWSER('<div style="width:120px;height:80px;background:#9ec5ff;border:2px solid #1565C0;display:flex;align-items:center;justify-content:center;font-weight:700">logo.png</div>','',h=110),'Ảnh lỗi → trình duyệt hiện nội dung <b>alt</b> thay cho ảnh.'))
        L.append(CMD(c,tg(),'Lệnh: âm thanh audio','Chèn âm thanh vào trang web',
         '<audio src="…" controls autoplay loop muted> </audio>',
         [('src','đường dẫn tệp âm thanh (mp3, ogg, wav).'),('controls','hiện thanh điều khiển phát / dừng / âm lượng.'),('autoplay','tự động phát (nhiều trình duyệt chặn nếu có tiếng).'),('loop','phát lặp lại.'),('muted','tắt tiếng.')],
         '<audio src="nhac.mp3" controls>\n</audio>',
         BROWSER('<div style="border:1px solid #888;border-radius:30px;padding:6px 14px;width:260px;background:#f1f3f4">▶ 0:00 / 3:20 ━━━━ 🔊</div>','',h=80),'Thiếu <b>controls</b> thì không thấy thanh điều khiển.'))
        L.append(CMD(c,tg(),'Lệnh: video và source','Chèn video vào trang web',
         '<video src="…" width="…" height="…" poster="…" controls> </video>',
         [('src','đường dẫn tệp video (mp4, webm, ogg).'),('width, height','kích thước khung phát (px).'),('poster','ảnh bìa hiện trước khi phát (CHỈ có ở video).'),('controls','thanh điều khiển.'),
          ('source','thẻ con khai báo NHIỀU định dạng: <code>&lt;source src="v.mp4" type="video/mp4"&gt;</code>; trình duyệt chọn định dạng phù hợp.')],
         '<video width="320" controls poster="bia.jpg">\n  <source src="v.mp4" type="video/mp4">\n  <source src="v.webm" type="video/webm">\n</video>',
         BROWSER('<div style="width:260px;height:110px;background:#222;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px">▶</div>','',h=130),'Poster chỉ ở <b>video</b>, không có ở audio.'))
        L.append(CMD(c,tg(),'Lệnh: khung nội tuyến iframe','Chèn khung nội tuyến vào trang web',
         '<iframe src="…" width="…" height="…"></iframe>',
         [('src','đường dẫn đến nội dung hiển thị trong khung',['Đường dẫn tương đối: src=“thong_tin.html”','Đường dẫn tuyệt đối: src=“https://forlangworld.blogspot.com/”']),('width','chiều rộng khung (px).'),('height','chiều cao khung (px).'),('Dùng để','nhúng video YouTube, bản đồ, biểu mẫu, trang khác.')],
         '<iframe src="thong_tin.html"\n        width="300" height="150">\n</iframe>',
         BROWSER('<div style="width:260px;height:90px;border:2px solid #555;display:flex;align-items:center;justify-content:center;background:#fffbe6">nội dung của thong_tin.html</div>','',h=120),'Khung iframe hiển thị <b>một trang web khác</b> bên trong trang hiện tại.'))
    if deck=='w2':
        L.append(CMD(c,tg(),'Lệnh: biểu mẫu form','Tạo biểu mẫu',
         '<form action="…" method="…"> … </form>',
         [('action','địa chỉ (trang/chương trình) nhận dữ liệu khi gửi.'),('method','cách gửi',['<code>get</code>: dữ liệu hiện trên địa chỉ, dùng tìm kiếm','<code>post</code>: gửi kín trong thân yêu cầu, dùng dữ liệu nhạy cảm']),('Chứa','các phần tử nhập liệu (input, select, textarea) và nút gửi.')],
         '<form action="xuly.php" method="post">\n  <input type="text" name="ten">\n  <button type="submit">Gửi</button>\n</form>',
         BROWSER('<input type="text" placeholder="" style="width:130px"> <button>Gửi</button>','',h=80),'Bấm nút <b>submit</b> → dữ liệu gửi tới <b>action</b> theo <b>method</b>.'))
        L.append(CMD(c,tg(),'Lệnh: ô nhập input','Tạo ô nhập dữ liệu',
         '<input type="…" name="…" id="…" value="…" placeholder="…">',
         [('type','loại ô nhập',['text: chữ · password: che kí tự · number: số','email · date · checkbox · radio · submit']),('name','tên trường gửi lên máy chủ.'),('id','định danh để label for liên kết và CSS chọn.'),('value','giá trị khởi tạo / giá trị gửi đi.'),('placeholder','chữ gợi ý mờ, biến mất khi gõ.')],
         '<input type="text" name="ten"\n       placeholder="Họ tên">\n<input type="password" name="mk">\n<input type="number" name="tuoi">',
         BROWSER('<input type="text" placeholder="Họ tên" style="width:150px"><br><input type="password" value="abc" style="width:150px"><br><input type="number" value="16" style="width:150px">','',h=120)))
        L.append(CMD(c,tg(),'Lệnh: label, radio, checkbox','Nhãn, chọn một, chọn nhiều',
         '<label for="…"> … </label>\n<input type="radio" name="…" value="…">\n<input type="checkbox" name="…" value="…">',
         [('label for','gắn nhãn với ô có id trùng for; bấm nhãn là chọn ô.'),('radio','chọn MỘT: các nút cùng name thì chỉ chọn được một.'),('checkbox','chọn NHIỀU: mỗi ô độc lập.'),('checked','thuộc tính đánh dấu chọn sẵn.')],
         '<input type="radio" name="gt" id="n" checked>\n<label for="n">Nam</label>\n<input type="radio" name="gt" id="u">\n<label for="u">Nữ</label>\n<input type="checkbox" id="c"> <label for="c">Python</label>',
         BROWSER('<input type="radio" name="gt" checked> Nam <input type="radio" name="gt"> Nữ<br><input type="checkbox"> Python','',h=90)))
        L.append(CMD(c,tg(),'Lệnh: select – option và textarea','Danh sách thả xuống và ô nhiều dòng',
         '<select name="…"> <option value="…"> … </option> </select>\n<textarea name="…" rows="…" cols="…"> … </textarea>',
         [('select','hộp thả xuống; mỗi lựa chọn là một option.'),('option value','value là giá trị gửi đi, nội dung giữa hai thẻ là chữ hiển thị.',['<code>selected</code>: chọn sẵn']),('textarea','ô nhập nhiều dòng.',['rows: số dòng hiển thị','cols: số cột (độ rộng)'])],
         '<select name="lop">\n  <option value="12A1">12A1</option>\n  <option value="12A2">12A2</option>\n</select>\n<textarea rows="3" cols="20">\n</textarea>',
         BROWSER('<select><option>12A1</option><option>12A2</option></select><br><textarea rows="3" cols="20"></textarea>','',h=120)))
        L.append(CMD(c,tg(),'Lệnh: required, readonly, disabled','Ba thuộc tính kiểm soát ô nhập',
         '<input type="text" required readonly disabled>',
         [('required','BẮT BUỘC điền; để trống thì không gửi được.'),('readonly','CHỈ ĐỌC: không sửa được nhưng VẪN gửi đi.'),('disabled','VÔ HIỆU: không sửa được và KHÔNG gửi đi.')],
         '<input type="text" name="a" required>\n<input type="text" name="b" value="X" readonly>\n<input type="text" name="c" value="Y" disabled>',
         BROWSER('<input type="text" style="width:120px"><br><input type="text" value="X" readonly style="width:120px"><br><input type="text" value="Y" disabled style="width:120px">','',h=120),'Chỉ readonly và ô thường được gửi; <b>disabled không gửi</b>.'))
    if deck=='w3a':
        L.append(CMD(c,tg(),'Lệnh: nhúng CSS','Ba cách nhúng CSS vào HTML',
         '<link rel="stylesheet" href="…">\n<style> … </style>\n<p style="…"> … </p>',
         [('link','nhúng tệp CSS ngoài (đặt trong head); dùng chung cho nhiều trang — cách tốt nhất.'),('style','CSS nội bộ trong một trang (đặt trong head).'),('style="…"','CSS dòng (inline) cho đúng một phần tử; ưu tiên cao nhất nhưng khó bảo trì.')],
         '<link rel="stylesheet" href="style.css">\n<style>\n  p { color: red; }\n</style>\n<p style="color:blue">Chữ</p>',
         BROWSER('<p style="color:#0000ee;margin:4px">Chữ</p>','',h=70),'Ba cách cùng chọn một thuộc tính: <b>style dòng</b> thắng hai cách còn lại.'))
        L.append(CMD(c,tg(),'Lệnh: quy tắc CSS','Cú pháp một quy tắc CSS',
         '[t:bộ chọn] { [a:thuộc tính]: [v:giá trị]; [a:thuộc tính]: [v:giá trị]; }',
         [('bộ chọn','chọn phần tử cần định dạng: tên thẻ, .class, #id.'),('thuộc tính','tính chất muốn thay đổi (color, font-size…).'),('giá trị','giá trị gán cho thuộc tính; kết thúc bằng dấu <b>;</b>.'),('Chú ý','các khai báo đặt trong cặp ngoặc nhọn { }.')],
         'h1 { color: red; }\n.note { font-size: 20px; }\n#logo { width: 80px; }',
         BROWSER('<h1 style="color:red;margin:4px">Tiêu đề đỏ</h1><p style="font-size:20px;margin:4px">Chữ 20px</p>','',h=110),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: định dạng văn bản','Các thuộc tính chữ thường dùng',
         '[a:font-family]: [v:Arial]; [a:font-size]: [v:20px]; [a:font-weight]: [v:bold];\n[a:text-align]: [v:center]; [a:line-height]: [v:1.5]',
         [('font-family','phông chữ (liệt kê dự phòng, cách nhau dấu phẩy).'),('font-size','cỡ chữ (px, em, rem).'),('font-weight','độ đậm: normal / bold.'),('font-style','italic: chữ nghiêng.'),('text-align','căn lề: left, center, right, justify.'),('line-height','chiều cao dòng (1.5 = 1,5 lần cỡ chữ).')],
         'p {\n  font-family: Arial;\n  font-size: 20px;\n  font-weight: bold;\n  text-align: center;\n}',
         BROWSER('<p style="font-family:Arial;font-size:20px;font-weight:bold;text-align:center;margin:4px">Chữ đậm căn giữa</p>','',h=70),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: màu sắc','Màu chữ và màu nền',
         '[a:color]: [v:red];   [a:background-color]: [v:#FFF3CD];',
         [('color','màu CHỮ.'),('background-color','màu NỀN của phần tử.'),('Cách viết màu','tên: <code>red</code> · hệ 16: <code>#FF0000</code> · <code>rgb(255,0,0)</code>')],
         'p {\n  color: #1565C0;\n  background-color: #FFF3CD;\n}',
         BROWSER('<p style="color:#1565C0;background:#FFF3CD;margin:4px;padding:4px">Chữ xanh nền vàng nhạt</p>','',h=70),kind='css'))
    if deck=='w5a':
        L.append(CMD(c,tg(),'Lệnh: border','Viền của phần tử',
         '[a:border]: [v:độ dày] [v:kiểu] [v:màu];',
         [('độ dày','2px, 3px…'),('kiểu','solid (liền), dashed (nét đứt), dotted (chấm), double (đôi)'),('màu','tên màu hoặc mã hex.'),('Viết riêng','border-width, border-style, border-color; border-radius bo góc.')],
         '.k { border: 3px solid #C62828; }\n.m { border: 2px dashed gray; border-radius: 10px; }',
         BROWSER('<div style="border:3px solid #C62828;margin:4px;padding:4px">solid</div><div style="border:2px dashed gray;border-radius:10px;margin:4px;padding:4px">dashed + bo góc</div>','',h=110),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: padding và margin','Khoảng đệm trong và khoảng cách ngoài',
         '[a:padding]: [v:trên phải dưới trái];\n[a:margin]: [v:trên phải dưới trái];',
         [('padding','khoảng đệm BÊN TRONG, giữa nội dung và viền.'),('margin','khoảng cách BÊN NGOÀI, giữa viền và phần tử khác.'),('Viết tắt','1 giá trị: cả bốn cạnh · 2 giá trị: trên-dưới, trái-phải · 4 giá trị: theo chiều kim đồng hồ (trên, phải, dưới, trái).')],
         '.a { padding: 10px; margin: 5px 20px; }',
         BROWSER('<div style="border:2px solid #555;padding:10px;margin:5px 20px;background:#e8f0fe">padding 10, margin 5px 20px</div>','',h=100),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: display','Kiểu hiển thị của phần tử',
         '[a:display]: [v:block | inline | inline-block | none];',
         [('block','chiếm cả dòng, xuống dòng; đặt được width, height.'),('inline','nằm trong dòng; KHÔNG đặt được width, height.'),('inline-block','nằm trong dòng nhưng ĐẶT được width, height.'),('none','ẩn hoàn toàn, không chiếm chỗ.')],
         'span { display: block; }\nli { display: inline-block; }\n.an { display: none; }',
         BROWSER('<span style="display:block;background:#e8f0fe;margin:2px">span thành block</span><span style="display:inline-block;width:70px;background:#c8e6c9;margin:2px">a</span><span style="display:inline-block;width:70px;background:#c8e6c9;margin:2px">b</span>','',h=90),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: box-sizing','Cách tính kích thước hộp',
         '[a:box-sizing]: [v:content-box | border-box];',
         [('content-box','(mặc định) width chỉ là phần NỘI DUNG; tổng = width + padding + border.'),('border-box','width đã GỒM padding và border; tổng = width.')],
         '.a { width: 200px; padding: 10px;\n      border: 2px solid; }          /* tổng 224px */\n.b { box-sizing: border-box; ... }   /* tổng 200px */',
         '','Công thức content-box: <b>200 + 2×10 + 2×2 = 224px</b>.',kind='css'))
    if deck=='w5b':
        L.append(CMD(c,tg(),'Lệnh: Flexbox','Bố cục linh hoạt với flex',
         '[t:.cha] { [a:display]: [v:flex];\n  [a:flex-direction]: [v:row | column];\n  [a:justify-content]: [v:center | space-between | …];\n  [a:align-items]: [v:center | stretch | …]; }',
         [('display: flex','biến phần tử thành container; các con xếp thành hàng.'),('flex-direction','hướng trục chính: row (ngang), column (dọc).'),('justify-content','căn theo TRỤC CHÍNH.'),('align-items','căn theo TRỤC PHỤ.'),('flex-wrap','wrap: cho xuống dòng khi hết chỗ.')],
         '.cha {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n}',
         BROWSER('<div style="display:flex;justify-content:space-between;align-items:center;border:2px solid #555;height:70px"><div style="background:#ffd54f;padding:6px">1</div><div style="background:#ffd54f;padding:14px">2</div><div style="background:#ffd54f;padding:6px">3</div></div>','',h=100),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: position','Định vị phần tử',
         '[a:position]: [v:static | relative | absolute | fixed | sticky];\n[a:top] [a:left] [a:right] [a:bottom]: [v:độ lệch];',
         [('static','(mặc định) theo luồng bình thường.'),('relative','lệch so với CHỖ CŨ của chính nó.'),('absolute','lệch so với tổ tiên gần nhất đã định vị (không phải static).'),('fixed','cố định theo cửa sổ trình duyệt.'),('sticky','dính khi cuộn tới ngưỡng.')],
         '.cha { position: relative; }\n.con { position: absolute;\n        top: 10px; right: 10px; }',
         BROWSER('<div style="position:relative;border:2px solid #555;height:80px"><div style="position:absolute;top:10px;right:10px;background:#ffd54f;padding:6px">con</div></div>','',h=110),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: @media','Giao diện đáp ứng theo màn hình',
         '@media ([a:max-width]: [v:600px]) {\n  [t:bộ chọn] { … }\n}',
         [('@media','khối quy tắc chỉ áp dụng khi điều kiện đúng.'),('max-width: 600px','áp dụng khi chiều rộng màn hình ≤ 600px (điện thoại).'),('min-width','áp dụng khi chiều rộng ≥ giá trị.')],
         '.menu { display: flex; }\n@media (max-width: 600px) {\n  .menu { display: block; }\n}',
         '','Màn rộng: menu <b>ngang</b>; màn ≤ 600px: menu chuyển <b>dọc</b>.',kind='css'))
    if deck=='w3b':
        L.append(CMD(c,tg(),'Lệnh: bộ chọn CSS','Các loại bộ chọn',
         '[t:p] { … }   [t:.lớp] { … }   [t:#id] { … }\n[t:A B] { … }   [t:A > B] { … }   [t:A, B] { … }   [t:*] { … }',
         [('p','chọn theo TÊN THẺ: mọi thẻ p.'),('.lớp','chọn theo class (dấu chấm).'),('#id','chọn theo id (dấu #), duy nhất.'),('A B','hậu duệ: B nằm trong A ở bất kì cấp nào.'),('A > B','con trực tiếp: B là con ngay của A.'),('A, B','nhóm: áp dụng cho cả A lẫn B.'),('*','chọn mọi phần tử.')],
         'div p { color: blue; }\ndiv > p { font-weight: bold; }\nh1, h2 { color: red; }',
         BROWSER('<div><p style="margin:2px;color:blue;font-weight:bold">p con trực tiếp</p><section><p style="margin:2px;color:blue">p cháu</p></section></div><h1 style="color:red;font-size:20px;margin:2px">h1 đỏ</h1>','',h=130),kind='css'))
        L.append(CMD(c,tg(),'Lệnh: lớp giả và phần tử giả','Trạng thái và phần tử đặc biệt',
         '[t:bộ_chọn]:[a:hover] { … }   [t:li]:[a:first-child] { … }\n[t:p]::[a:first-line] { … }   [t:p]::[a:before] { [a:content]: [v:"…"]; }',
         [(':hover','khi rê chuột lên.'),(':first-child / :last-child','phần tử con đầu / cuối.'),(':nth-child(n)','con thứ n (odd, even, 2n…).'),('::first-line','dòng đầu của đoạn.'),('::before / ::after','chèn nội dung trước / sau (cần content).'),('Phân biệt','lớp giả dùng MỘT dấu hai chấm; phần tử giả dùng HAI.')],
         'a:hover { color: red; }\nli:first-child { font-weight: bold; }\np::before { content: "» "; }',
         BROWSER('<ul style="margin:2px"><li style="font-weight:bold">đầu</li><li>sau</li></ul><p style="margin:2px">» đoạn có phần tử giả</p>','',h=120),kind='css'))
    if deck=='w4':
        L.append(CMD(c,tg(),'Lệnh: trọng số và !important','Quy tắc nào thắng khi xung đột',
         '[t:selector] { [a:thuộc_tính]: [v:giá_trị] [t:!important]; }\n[t:Trọng số] = [a:id]×100 + [a:class]×10 + [a:thẻ]×1',
         [('Trọng số','id = 100, class / lớp giả / thuộc tính = 10, thẻ / phần tử giả = 1.'),('Lớn hơn thắng','so sánh tổng trọng số; bằng nhau thì quy tắc viết SAU thắng.'),('style="…"','inline thắng mọi bộ chọn thường.'),('!important','đè mọi thứ (trừ !important khác trọng số cao hơn); nên hạn chế dùng.')],
         '#a { color: red; }        /* 100 */\n.b { color: blue; }       /* 10  */\np  { color: green !important; }',
         '','Chữ ra màu <b>xanh lá</b> nhờ !important, dù #a có trọng số cao hơn.',kind='css'))
    return with_ex(c,B,L,XM_WEB)

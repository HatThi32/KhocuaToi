from lib import *
# ================= w1 =================
put('w1',0,
 txt('Gõ địa chỉ https://truong.edu.vn/lop12/tin.html: trình duyệt làm gì, từng bước?',
  ['Địa chỉ này gồm 3 phần mà đề thi hay hỏi. Hãy tách ra trước khi làm bất cứ việc gì khác.'],
  code='https://truong.edu.vn/lop12/tin.html\n└─┬──┘   └────┬──────┘└─────┬──────┘\n giao thức  tên miền      đường dẫn tới tệp',lang='text',
  steps=['Giao thức https: cách trò chuyện giữa trình duyệt và máy chủ (có mã hoá).','Tên miền truong.edu.vn: tên dễ nhớ của máy chủ. Máy tính chỉ hiểu địa chỉ IP nên trình duyệt hỏi máy chủ DNS: "truong.edu.vn có IP là gì?". DNS trả lời, ví dụ 203.0.113.10.','Trình duyệt gửi yêu cầu (request) tới IP đó: "cho tôi tệp /lop12/tin.html".','Máy chủ web tìm tệp rồi trả về (response) nội dung HTML.','Trình duyệt đọc HTML, thấy thẻ link tới CSS, ảnh thì gửi thêm yêu cầu để tải, rồi dựng trang và vẽ lên màn hình.'],
  why='Thứ tự cố định là: URL → DNS (tìm IP) → yêu cầu HTTP/HTTPS → máy chủ trả HTML → trình duyệt dựng trang. Đề hay hỏi "bước nào xảy ra trước": DNS luôn trước khi gửi yêu cầu.',
  err='Nhầm DNS với máy chủ web. DNS chỉ đổi tên miền ra IP, không chứa trang web.'),
 txt('HTTP và HTTPS khác nhau ở đâu, khi nào bắt buộc dùng HTTPS?',
  ['Cả hai đều là giao thức gửi trang web. Điểm khác duy nhất ở mức cần nhớ: HTTPS có mã hoá dữ liệu trên đường truyền.'],
  code='Người dùng ──(mật khẩu 123456)──▶ máy chủ\nHTTP : kẻ nghe lén thấy rõ  "123456"\nHTTPS: kẻ nghe lén thấy      "x9Fq#2…" (đã mã hoá)',lang='text',
  steps=['Trang chỉ đọc tin tức: HTTP cũng chạy được, nhưng HTTPS vẫn tốt hơn.','Trang đăng nhập, thanh toán, nhập thông tin cá nhân: phải dùng HTTPS.','Trình duyệt hiện biểu tượng ổ khoá khi trang dùng HTTPS.'],
  err='Nghĩ "có ổ khoá nghĩa là trang chắc chắn an toàn". HTTPS chỉ bảo vệ đường truyền, không bảo đảm chủ website đáng tin.'),
 txt('Máy chủ web và trình duyệt: ai là bên gửi yêu cầu, ai là bên trả lời?',
  ['Mô hình khách – chủ (client – server). Hãy gắn mỗi vai với một việc cụ thể để khỏi nhầm.'],
  code='Trình duyệt (khách)  ── yêu cầu: GET /index.html ──▶  Máy chủ web\nTrình duyệt (khách)  ◀── trả lời: nội dung HTML ───────  Máy chủ web',lang='text',
  steps=['Trình duyệt là phần mềm trên máy của em: nhập URL, hiển thị trang.','Máy chủ web là máy tính (phần mềm) luôn bật, lưu các tệp của website và trả lời yêu cầu.','Một lần mở trang có thể có nhiều yêu cầu: 1 cho HTML, thêm mỗi tệp CSS, ảnh, script.'],
  why='Máy chủ không tự gửi trang; luôn là trình duyệt hỏi trước, máy chủ trả lời sau.'))
put('w1',1,
 html('Trang HTML tối thiểu: phần nào hiển thị, phần nào không?',
  '''<!DOCTYPE html>
<html>
<head>
  <title>Trang của em</title>
</head>
<body>
  <h1>Xin chào</h1>
  <p>Đây là đoạn văn.</p>
</body>
</html>''',
  p=['Em hãy nhìn riêng từng phần: head chứa thông tin về trang, body chứa nội dung người dùng nhìn thấy.'],
  steps=['<!DOCTYPE html> báo cho trình duyệt đây là HTML5.','<html> bao toàn bộ trang.','<head>: <title> hiện trên tab trình duyệt, không hiện trong khung trang.','<body>: mọi thứ trong này mới hiển thị: tiêu đề h1 và đoạn p.'],
  err='Đặt h1, p vào trong head. Trình duyệt thường vẫn hiển thị nhưng sai chuẩn và đề thi coi là sai.'),
 html('Các thẻ định dạng văn bản và xuống dòng',
  '''<h1>Tiêu đề lớn nhất</h1>
<h3>Tiêu đề nhỏ hơn</h3>
<p>Chữ <b>đậm</b>, chữ <i>nghiêng</i>, chữ <b><i>vừa đậm vừa nghiêng</i></b>.</p>
<p>Dòng một<br>Dòng hai (br xuống dòng, không cần thẻ đóng)</p>
<hr>
<p>Đoạn sau đường kẻ ngang.</p>''',
  p=['h1 đến h6: số càng lớn chữ càng nhỏ. br và hr là thẻ rỗng, không có nội dung nên không có thẻ đóng.'],
  steps=['Mỗi p là một đoạn, trình duyệt tự cách đoạn với nhau.','br chỉ xuống dòng trong cùng một đoạn.','hr vẽ đường kẻ ngang.'],
  err='Muốn xuống dòng mà gõ Enter nhiều lần trong mã HTML. Trình duyệt gộp mọi khoảng trắng và dòng trống thành MỘT dấu cách.'),
 html('Khoảng trắng thừa bị gộp lại',
  '''<p>Một     hai
ba


bốn</p>
<p>Một<br>hai<br>ba</p>''',
  p=['Đoạn p đầu có nhiều dấu cách và nhiều dòng trống trong mã nguồn. Hãy xem kết quả.'],
  why='HTML gộp mọi dãy khoảng trắng, Enter, Tab thành đúng 1 dấu cách. Muốn xuống dòng phải dùng br hoặc tách bằng thẻ p.'),
 txt('Thẻ lồng nhau: đóng đúng thứ tự',
  ['Quy tắc: thẻ mở sau cùng phải đóng trước tiên, giống như mở rồi đóng các lớp áo.'],
  code='ĐÚNG : <b><i>Chữ</i></b>\nSAI  : <b><i>Chữ</b></i>\nĐÚNG : <ul><li>Mục</li></ul>\nSAI  : <ul><li>Mục</ul></li>',lang='html',
  steps=['Với <b><i>Chữ</b></i>: thẻ i mở sau b nên phải đóng trước b.','Khi gặp câu hỏi "đoạn mã nào đúng", gạch nối từng thẻ mở với thẻ đóng; nếu các đường nối cắt nhau là sai.']))
put('w1',2,
 html('Liên kết: ba kiểu href',
  '''<p><a href="https://www.moet.gov.vn" target="_blank">Liên kết ra website khác</a></p>
<p><a href="bai2.html">Liên kết tới trang cùng website</a></p>
<p><a href="#muc2">Nhảy xuống mục 2 trong cùng trang</a></p>
<h3 id="muc2">Mục 2</h3>''',
  steps=['Địa chỉ tuyệt đối (có https://…) dùng khi trỏ ra website khác.','Địa chỉ tương đối (bai2.html) dùng cho tệp trong cùng website, ngắn gọn và không hỏng khi đổi tên miền.','href="#muc2" nhảy tới phần tử có id="muc2" trong cùng trang.','target="_blank" mở liên kết ở tab mới.'],
  err='Viết href="#muc2" nhưng quên đặt id="muc2" cho phần tử đích, hoặc đặt id trùng nhau.'),
 txt('Đường dẫn tương đối: đọc từ vị trí của trang hiện tại',
  ['Giả sử website có cấu trúc thư mục như bên dưới, và em đang viết trong tệp lop12/bai1.html.'],
  code='website/\n├── index.html\n├── images/\n│   └── logo.png\n└── lop12/\n    ├── bai1.html   <-- đang viết ở đây\n    └── bai2.html',lang='text',
  steps=['Tới bai2.html cùng thư mục: href="bai2.html".','Tới index.html ở thư mục cha: href="../index.html" (.. nghĩa là lên một cấp).','Tới logo: src="../images/logo.png" (lên một cấp rồi vào images).'],
  err='Viết src="images/logo.png" trong bai1.html: trình duyệt tìm lop12/images/logo.png nên ảnh lỗi.'),
 html('Ảnh và thuộc tính alt',
  '''<img src="khong-co-anh.png" alt="Logo trường (ảnh bị lỗi nên hiện chữ thay thế)" width="260">''',
  p=['Ở đây tệp ảnh không tồn tại, nên trình duyệt hiện văn bản trong alt. alt cũng được trình đọc màn hình đọc cho người khiếm thị.'],
  why='img là thẻ rỗng, bắt buộc có src, nên có alt; width/height chỉnh kích thước.'),
 html('Âm thanh và video',
  '''<video controls width="260" poster="khong-co.png">
  <source src="phim.mp4" type="video/mp4">
  Trình duyệt không hỗ trợ video.
</video>
<audio controls>
  <source src="nhac.mp3" type="audio/mpeg">
</audio>''',
  steps=['controls hiện nút phát, tạm dừng, âm lượng; thiếu controls thì không có nút điều khiển.','poster là ảnh bìa, CHỈ có ở video; audio không có poster.','Chữ nằm giữa thẻ mở và thẻ đóng chỉ hiện khi trình duyệt không hỗ trợ thẻ.','autoplay tự chạy, loop lặp lại.']))

# ================= w2 =================
put('w2',0,
 html('Bảng đơn giản: tr, th, td',
  '''<table border="1">
  <caption>Điểm học kì</caption>
  <tr><th>Môn</th><th>Điểm</th></tr>
  <tr><td>Tin học</td><td>9</td></tr>
  <tr><td>Toán</td><td>8</td></tr>
</table>''',
  steps=['table bao cả bảng, caption là tiêu đề bảng.','Mỗi tr là một hàng, đọc từ trên xuống.','Trong hàng, th là ô tiêu đề (đậm, căn giữa), td là ô dữ liệu.','Số cột bằng số ô của hàng nhiều ô nhất. Ở đây mỗi hàng 2 ô nên có 2 cột.'],
  err='Viết td ngoài tr, hoặc đóng thiếu </tr>.'),
 html('Danh sách có thứ tự, không thứ tự và danh sách lồng nhau',
  '''<ol type="A">
  <li>Mở bài</li>
  <li>Thân bài
    <ul>
      <li>Ý 1</li>
      <li>Ý 2</li>
    </ul>
  </li>
  <li>Kết bài</li>
</ol>''',
  steps=['ol là danh sách có thứ tự: 1, 2, 3; thuộc tính type đổi thành A, a, I, i.','ul là danh sách không thứ tự: chấm tròn.','Danh sách lồng: đặt ul bên TRONG thẻ li của mục cha, không đặt cạnh li.'],
  err='Đặt ul lồng nằm ngoài li (giữa hai li). Đó là sai cấu trúc.'),
 txt('Đếm số thẻ: một bảng có 3 hàng và 3 cột, cần bao nhiêu thẻ tr và td?',
  ['Bảng đủ (không gộp ô) có tr = số hàng; td = số hàng × số cột (th cũng tính là một ô).'],
  code='3 hàng × 3 cột:\n  số thẻ tr = 3\n  số ô (td + th) = 3 × 3 = 9',lang='text',
  why='Nếu hàng đầu dùng th cho 3 tiêu đề thì có 3 th + 6 td. Câu hỏi nói "td" hay "td và th" khác nhau, đọc kĩ.'))
put('w2',1,
 html('Gộp cột colspan: tiêu đề chiếm 3 cột',
  '''<table border="1">
  <tr><th colspan="3">Lịch học</th></tr>
  <tr><td>Thứ 2</td><td>Thứ 3</td><td>Thứ 4</td></tr>
</table>''',
  steps=['Bảng có 3 cột (hàng 2 có 3 ô).','Hàng 1 chỉ có 1 ô nhưng colspan="3" nên ô đó chiếm đủ 3 cột.','Vì vậy hàng 1 chỉ viết MỘT thẻ, không phải ba.']),
 html('Gộp hàng rowspan: ô chiếm chỗ ở hàng dưới',
  '''<table border="1">
  <tr><td rowspan="2">Lớp 12A</td><td>Toán</td><td>Tin</td></tr>
  <tr><td>8</td><td>9</td></tr>
</table>''',
  steps=['Vẽ lưới 2 hàng × 3 cột.','Ô "Lớp 12A" có rowspan="2": chiếm cột 1 ở hàng 1 VÀ hàng 2.','Hàng 2 vì thế chỉ cần 2 thẻ td cho cột 2 và cột 3.'],
  err='Hàng 2 viết đủ 3 td, làm bảng thừa một cột lệch.'),
 txt('Cách làm chắc chắn: vẽ lưới rồi đếm thẻ td',
  ['Đề cho: bảng 3 cột, hàng 1 có ô colspan="3", hàng 2 có ô rowspan="2" ở cột 1, hàng 3 còn lại. Hỏi tổng số thẻ td.'],
  code='      cột1   cột2  cột3\nhàng1 [ colspan=3      ]   -> 1 thẻ\nhàng2 [r]    [ ]   [ ]    -> 3 thẻ (r = rowspan 2)\nhàng3 [r]    [ ]   [ ]    -> 2 thẻ (cột 1 đã bị r chiếm)',lang='text',
  steps=['Vẽ lưới 3 × 3, tô các ô bị chiếm.','Đếm từng hàng: 1 + 3 + 2.','Tổng = 6 thẻ td.']))
put('w2',2,
 html('Biểu mẫu đủ các loại ô nhập',
  '''<form action="/gui" method="post">
  <label for="u">Họ tên:</label>
  <input type="text" id="u" name="hoten" required><br>
  <label for="p">Mật khẩu:</label>
  <input type="password" id="p" name="mk"><br>
  Giới tính:
  <input type="radio" name="gt" value="nam"> Nam
  <input type="radio" name="gt" value="nu"> Nữ<br>
  Sở thích:
  <input type="checkbox" name="st" value="doc"> Đọc sách
  <input type="checkbox" name="st" value="bong"> Bóng đá<br>
  <input type="submit" value="Gửi">
</form>''',
  steps=['label for="u" gắn với input id="u": bấm nhãn thì con trỏ nhảy vào ô.','password che kí tự bằng chấm.','radio cùng name="gt" thành một nhóm, chỉ chọn một; checkbox chọn được nhiều.','required: không điền thì không gửi được.'],
  err='Cho các radio khác name nhau nên chọn được nhiều nút cùng lúc.'),
 txt('id và name: khi nào dùng cái nào?',
  ['Hai thuộc tính này hay bị nhầm.'],
  code='<input type="text" id="u" name="hoten">\n   id   -> để CSS, JavaScript và label for gọi tới ô này\n   name -> tên dữ liệu gửi lên máy chủ: hoten=Nguyễn Văn A',lang='html',
  why='Thiếu name thì dữ liệu của ô đó KHÔNG được gửi đi, dù có id.'),
 txt('readonly và disabled khác nhau thế nào?',
  ['Cả hai đều không cho sửa, nhưng khác ở chỗ dữ liệu có được gửi hay không.'],
  code='<input name="ma" value="HS01" readonly>   -> không sửa được, VẪN gửi ma=HS01\n<input name="ma" value="HS01" disabled>   -> không sửa được, KHÔNG gửi',lang='html',
  why='Cách nhớ: disabled = "vô hiệu hoá hoàn toàn", nên bị bỏ khi gửi.'),
 txt('GET và POST',
  ['method chỉ cách gửi dữ liệu, action chỉ nơi nhận.'],
  code='GET : https://web.vn/tim?tu=tin+hoc     (dữ liệu hiện trên thanh địa chỉ)\nPOST: dữ liệu đi trong phần thân yêu cầu    (không hiện trên địa chỉ)',lang='text',
  steps=['Tìm kiếm: dùng GET, vì người dùng có thể lưu hoặc chia sẻ đường dẫn.','Đăng nhập, mật khẩu: dùng POST, không để lộ trên địa chỉ.'],
  err='Cho rằng POST "mã hoá" dữ liệu. POST chỉ giấu khỏi thanh địa chỉ; muốn an toàn phải dùng HTTPS.'))

# ================= w3 =================
put('w3',0,
 html('Cách 1: thuộc tính style trong thẻ',
  '<p style="color:green;font-size:20px">Chỉ đoạn này có chữ xanh, cỡ 20px.</p>\n<p>Đoạn này không bị ảnh hưởng.</p>',
  why='Chỉ ảnh hưởng đúng thẻ đó. Phù hợp sửa nhanh một chỗ, nhưng khó bảo trì nếu dùng nhiều.'),
 html('Cách 2: thẻ <style> trong head',
  '<h2>Tiêu đề</h2>\n<p>Đoạn 1</p>\n<p>Đoạn 2</p>',
  css='h2{color:#b00020} p{background:#eef;padding:4px}',
  p=['Trong trang thật, đoạn CSS nằm giữa <style> và </style> ở trong <head>. Quy tắc áp dụng cho mọi h2 và p của trang này.'],
  why='Dùng cho một trang riêng lẻ. Muốn dùng cho nhiều trang phải sao chép, nên người ta chuyển sang tệp ngoài.'),
 txt('Cách 3: tệp .css ngoài, nhúng bằng link',
  ['Đây là cách được dùng nhiều nhất trong website thật.'],
  code='<!-- trong head của mọi trang -->\n<link rel="stylesheet" href="css/style.css">\n\n/* tệp css/style.css */\nbody { font-family: Arial; }\nh1   { color: navy; }',lang='html',
  steps=['Tạo tệp style.css chỉ chứa quy tắc CSS (không có thẻ style).','Ở mỗi trang HTML, thêm một dòng link trong head.','Sửa style.css một lần, mọi trang đổi theo.'],
  err='Đặt link trong body, hoặc viết thiếu rel="stylesheet".'))
put('w3',1,
 html('Bộ chọn thẻ, lớp (.), id (#)',
  '<p>Đoạn thường</p>\n<p class="nho">Đoạn có lớp nho</p>\n<p id="dau">Đoạn có id dau</p>',
  css='p{color:#333} .nho{font-size:12px;color:green} #dau{color:red;font-weight:bold}',
  steps=['p chọn mọi thẻ p.','.nho chọn mọi phần tử có class="nho" (dấu chấm).','#dau chọn phần tử có id="dau" (dấu thăng), chỉ một phần tử trong trang.'],
  why='Lớp dùng cho nhiều phần tử, id dùng cho một phần tử duy nhất.'),
 html('Bộ chọn con cháu (dấu cách) và con trực tiếp (>)',
  '<div>\n  <p>Con trực tiếp của div</p>\n  <span><p>Nằm trong span, là CHÁU của div</p></span>\n</div>',
  css='div p{border-left:4px solid green;padding-left:6px} div > p{background:#ffe9a8}',
  steps=['div p: mọi p ở bất kì cấp nào trong div, nên cả hai đoạn có viền xanh.','div > p: chỉ p là con trực tiếp, nên chỉ đoạn 1 có nền vàng.'],
  err='Dùng ">" khi muốn chọn cả cháu chắt: cần dùng dấu cách.'),
 html('Bộ chọn liền kề (+) và cùng cấp (~)',
  '<h3>Tiêu đề</h3>\n<p>Đoạn A (ngay sau h3)</p>\n<p>Đoạn B</p>\n<p>Đoạn C</p>',
  css='h3 + p{color:red} h3 ~ p{border-bottom:1px solid #999}',
  steps=['h3 + p: chỉ đoạn p NGAY SAU h3 (đoạn A) chữ đỏ.','h3 ~ p: mọi p cùng cấp đứng sau h3 (A, B, C) có gạch chân.']),
 html('Lớp giả :hover, :first-child và phần tử giả ::first-letter',
  '<ul><li>Mục 1</li><li>Mục 2</li><li>Mục 3</li></ul>\n<p>Chữ cái đầu của đoạn này được tô màu.</p>',
  css='li:first-child{font-weight:bold;color:#b00020} li:hover{background:#cff} p::first-letter{font-size:28px;color:green}',
  steps=['Một dấu hai chấm: lớp giả (trạng thái hoặc vị trí). :first-child chọn li đầu tiên; :hover áp khi rê chuột.','Hai dấu hai chấm: phần tử giả (một phần của phần tử). ::first-letter chọn chữ cái đầu.'],
  err='Viết p:first-letter hoặc li::hover. Số dấu hai chấm không phải tuỳ ý: lớp giả một dấu, phần tử giả hai dấu.'),
 txt('Chọn nhiều bộ chọn cùng lúc và chọn theo thuộc tính',
  ['Dùng dấu phẩy để áp cùng quy tắc cho nhiều bộ chọn; dùng [ ] để chọn theo thuộc tính.'],
  code='h1, h2, h3 { color: navy; }          /* ba loại tiêu đề cùng màu */\ninput[type="text"] { border: 1px solid gray; }   /* chỉ ô nhập kiểu text */\n.a.b { color: red; }   /* phần tử có CẢ hai lớp a và b */\n.a .b { color: red; }  /* .b nằm TRONG .a (có dấu cách) */',lang='css',
  err='Nhầm ".a.b" (viền liền, cùng một phần tử có hai lớp) với ".a .b" (có dấu cách, con cháu).'))
put('w3',2,
 html('Đọc kết quả: vì sao chỉ đoạn 1 đổi màu?',
  '<div>\n  <p>Đoạn 1</p>\n  <span><p>Đoạn 2</p></span>\n</div>',
  css='div > p{color:red}',
  steps=['div > p chỉ chọn p là con TRỰC TIẾP của div.','Đoạn 1 là con trực tiếp nên đỏ.','Đoạn 2 nằm trong span nên là cháu, không được chọn.','Muốn chọn cả hai, viết div p.']),
 html('Hai quy tắc ghi đè nhau chỉ ở thuộc tính trùng',
  '<h2>Tiêu đề thử</h2>',
  css='h2{color:red;text-align:center} h2{text-align:left}',
  why='Quy tắc thứ hai chỉ đổi text-align. Màu đỏ vẫn còn vì không bị ghi đè.'))
put('w3',3,
 html('Kế thừa: thuộc tính chữ truyền xuống phần tử con',
  '<div class="cha">Chữ trong div <b>chữ đậm bên trong</b> <a href="#">liên kết</a></div>',
  css='.cha{color:green;font-family:Georgia;border:2px solid green;padding:6px}',
  steps=['color, font-family được con kế thừa: chữ b hiện xanh, Georgia.','border không kế thừa: chỉ div có khung, b không có khung riêng.','Liên kết a có màu riêng của trình duyệt nên không theo màu cha (quy tắc mặc định riêng).']),
 txt('Danh sách thuộc tính có và không kế thừa',
  ['Cách nhớ: thuộc tính về CHỮ thì kế thừa, thuộc tính về KHUNG và bố cục thì không.'],
  code='Có kế thừa : color, font-family, font-size, font-weight, text-align, line-height\nKhông thừa  : border, margin, padding, background, width, height',lang='text',
  err='Cho rằng đặt background cho body thì mọi phần tử con có cùng nền. Thực ra nền mặc định của con là trong suốt nên nhìn thấy nền cha, không phải do kế thừa.'),
 html('Ép kế thừa bằng inherit',
  '<div class="cha">Cha có viền đỏ<p>Con dùng inherit nên cũng có viền đỏ</p></div>',
  css='.cha{border:2px solid red;padding:6px} .cha p{border:inherit}'))

# ================= w4 =================
put('w4',0,
 txt('Thang bậc ưu tiên đầy đủ, xét từ trên xuống',
  ['Khi nhiều quy tắc cùng đặt một thuộc tính cho một phần tử, trình duyệt xét lần lượt các tầng sau và DỪNG ở tầng đầu tiên phân được thắng bại.'],
  code='1. !important                (thắng tất cả)\n2. style trong thẻ            (style="…")\n3. Trọng số bộ chọn lớn hơn   (id > lớp > thẻ)\n4. Bằng điểm: quy tắc viết SAU thắng\n5. Kế thừa từ cha\n6. Giá trị mặc định của trình duyệt',lang='text',
  err='Cho rằng quy tắc viết sau luôn thắng. Nó chỉ thắng khi trọng số bằng nhau.'),
 html('Tầng 4: bằng điểm thì viết sau thắng',
  '<p class="a b">Chữ này màu gì?</p>',
  css='.a{color:red} .b{color:blue}',
  steps=['Hai quy tắc đều là một lớp: mỗi quy tắc 10 điểm.','Bằng điểm nên xét thứ tự: .b viết sau nên thắng.','Chữ màu xanh. Thứ tự trong thuộc tính class (a b) không quan trọng, chỉ thứ tự VIẾT trong CSS.'],
  err='Cho rằng class="a b" thì a hoặc b ưu tiên theo thứ tự trong thẻ.'),
 html('Tầng 2: style trong thẻ thắng id, nhưng thua !important',
  '<p id="x" style="color:green">Chữ này màu gì?</p>',
  css='#x{color:red}',
  steps=['#x có 100 điểm nhưng style trong thẻ ở tầng cao hơn.','Chữ xanh.','Nếu viết #x{color:red !important} thì chữ đỏ, vì !important ở tầng cao nhất (thắng cả style trong thẻ thường).']))
put('w4',1,
 txt('Bảng điểm trọng số',
  ['Đếm ba loại thành phần trong bộ chọn rồi tính 100a + 10b + c.'],
  code='a = số id (#)                         → 100 điểm mỗi cái\nb = số lớp (.) + thuộc tính ([ ]) + lớp giả (:) → 10 điểm mỗi cái\nc = số tên thẻ + phần tử giả (::)      → 1 điểm mỗi cái\nKí hiệu *, >, +, ~ và dấu cách: 0 điểm',lang='text'),
 txt('Tính 5 bộ chọn mẫu',
  ['Hãy tự làm trước, rồi đối chiếu.'],
  code='p                    → c=1                  = 1\n.nho                 → b=1                  = 10\n#menu                → a=1                  = 100\ndiv > ul li.item     → thẻ div,ul,li (3) + lớp (1) = 10 + 3 = 13\n#menu a:hover        → a=1, b=1 (:hover), c=1 = 100+10+1 = 111\nul#nav li.on a       → a=1, b=1, c=3        = 100+10+3 = 113',lang='text',
  err='Quên tính lớp giả (:hover, :first-child) là 10 điểm, hoặc tính > và + là 1 điểm.'),
 txt('So sánh hai bộ chọn: ai thắng?',
  ['Ví dụ: quy tắc A là "#menu li" và quy tắc B là ".nav .item.on a".'],
  code='A: #menu li          = 100 + 1            = 101\nB: .nav .item.on a   = 10+10+10 + 1       = 31\n→ A thắng (101 > 31), dù B dài hơn.',lang='text',
  why='Điểm CỘNG DỒN nhưng id luôn vượt xa lớp: 10 lớp = 100 bằng đúng 1 id; 9 lớp (90) thì thua. Bộ chọn dài chưa chắc mạnh hơn.'))
put('w4',2,
 html('Ba quy tắc cùng chọn một thẻ p',
  '<p id="b" class="a">Xin chào</p>',
  css='p{color:blue} .a{color:green} #b{color:red}',
  steps=['p = 1 điểm, .a = 10 điểm, #b = 100 điểm.','Quy tắc #b có điểm cao nhất nên thắng: chữ đỏ.','Dù .a viết sau, nó chỉ có 10 điểm nên không thắng được.'],
  err='Chọn xanh lá vì "viết sau". Thứ tự viết chỉ dùng khi bằng điểm.'),
 html('Thêm !important vào quy tắc điểm thấp',
  '<p id="b" class="a">Xin chào</p>',
  css='p{color:blue} .a{color:black !important} #b{color:red}',
  steps=['.a có !important nên ở tầng cao nhất.','Chữ đen, dù #b có 100 điểm.'],
  why='!important vượt mọi bộ chọn. Chỉ dùng khi thật cần vì khó bảo trì.'),
 html('Con cũng có quy tắc riêng: kế thừa thua quy tắc trực tiếp',
  '<div class="box">Chữ trong div <span>chữ trong span</span></div>',
  css='.box{color:red} span{color:blue}',
  steps=['span nhận quy tắc trực tiếp span{color:blue}.','Kế thừa từ .box (đỏ) ở tầng thấp hơn nên bị bỏ qua.','Chữ trong span xanh, chữ còn lại đỏ.']))

# ================= w5 =================
put('w5',0,
 html('Bốn vùng của mô hình hộp',
  '<div class="hop">Nội dung</div>',
  css='.hop{width:200px;padding:20px;border:5px solid navy;margin:15px;background:#cde}',
  steps=['content: vùng chữ rộng 200px.','padding: đệm 20px mỗi bên, có màu nền #cde.','border: viền 5px.','margin: 15px, vùng ngoài viền, trong suốt.'],
  why='Từ trong ra ngoài: content → padding → border → margin.'),
 txt('Tính tổng chiều rộng chiếm chỗ (content-box mặc định)',
  ['Đề: width 300px, padding 20px, border 5px, margin 10px. Hộp chiếm bao nhiêu px theo chiều ngang?'],
  code='Chiều rộng hộp (trừ margin) = 300 + 2×20 + 2×5 = 350px\nCộng margin hai bên           = 350 + 2×10   = 370px',lang='text',
  steps=['Mỗi bên có padding và border, nên nhân 2.','Hỏi "chiều rộng hộp": 350px. Hỏi "chỗ chiếm trên trang": cộng cả margin: 370px.'],
  err='Chỉ cộng một bên padding/border, hoặc quên margin khi đề hỏi chỗ chiếm.'),
 txt('box-sizing: border-box thay đổi cách tính',
  ['Với border-box, width là tổng của content + padding + border.'],
  code='* { box-sizing: border-box; }\n.hop { width: 300px; padding: 20px; border: 5px solid; }\n→ hộp rộng đúng 300px (content chỉ còn 300 − 2×20 − 2×5 = 250px)',lang='css',
  why='Nhờ vậy đặt width: 50% cùng padding không làm tràn bố cục. Đây là lí do hầu hết trang đặt border-box cho mọi phần tử.'),
 html('Margin dọc của hai khối liền kề bị gộp',
  '<div class="a">Khối A (margin dưới 40px)</div>\n<div class="b">Khối B (margin trên 25px)</div>',
  css='.a{margin-bottom:40px;background:#cfc;padding:6px} .b{margin-top:25px;background:#fcc;padding:6px}',
  steps=['Không phải 40 + 25 = 65px.','Hai lề dọc liền kề gộp thành một, lấy giá trị LỚN hơn: khoảng cách là 40px.'],
  err='Cộng hai margin dọc với nhau. Margin trái/phải thì không gộp, và trong Flexbox cũng không gộp.'))
put('w5',1,
 txt('Viết tắt padding và margin: 1, 2, 3, 4 giá trị',
  ['Nhớ chiều kim đồng hồ: Trên – Phải – Dưới – Trái.'],
  code='padding: 10px;                 → cả 4 phía 10px\npadding: 10px 20px;            → trên/dưới 10, trái/phải 20\npadding: 10px 20px 30px;       → trên 10, trái/phải 20, dưới 30\npadding: 10px 20px 30px 40px;  → trên 10, phải 20, dưới 30, trái 40',lang='css',
  err='Đọc 2 giá trị là "trên, phải" thay vì "trên/dưới, trái/phải".'),
 html('margin: 0 auto căn khối ra giữa',
  '<div class="giua">Khối rộng 200px nằm giữa</div>',
  css='.giua{width:200px;margin:0 auto;background:#cde;padding:8px;text-align:center}',
  steps=['Khối phải có width cố định (nhỏ hơn vùng chứa).','margin trái/phải auto chia đều chỗ trống hai bên.','Thiếu width thì khối đã rộng hết dòng, không còn chỗ để căn.']),
 txt('Đọc thuộc tính từng cạnh',
  ['Có thể đặt riêng từng cạnh.'],
  code='margin-left: 30px;  margin-top: 0;\npadding-bottom: 12px;\nborder-right: 3px dashed red;',lang='css'))
put('w5',2,
 html('Flexbox cơ bản: xếp ngang, căn đều',
  '<div class="c"><div class="i">1</div><div class="i">2</div><div class="i">3</div></div>',
  css='.c{display:flex;justify-content:space-between;background:#eee;padding:6px} .i{background:#9cf;padding:10px 20px}',
  steps=['display:flex biến div ngoài thành vùng chứa; ba div con thành mục.','Mặc định xếp theo hàng ngang (row).','space-between: mục đầu sát mép trái, mục cuối sát mép phải, khoảng còn lại chia đều giữa các mục.']),
 html('justify-content và align-items: trục chính, trục phụ',
  '<div class="c"><div class="i">A</div><div class="i">B</div></div>',
  css='.c{display:flex;justify-content:center;align-items:center;height:120px;background:#eee} .i{background:#fc9;padding:10px 20px;margin:4px}',
  steps=['flex-direction: row: trục chính nằm ngang, trục phụ dọc.','justify-content: center căn giữa theo trục chính (ngang).','align-items: center căn giữa theo trục phụ (dọc).'],
  why='Cách nhớ: justify (căn đều) = trục chính; align = trục phụ.'),
 html('flex-direction: column đảo vai trò hai trục',
  '<div class="c"><div class="i">A</div><div class="i">B</div><div class="i">C</div></div>',
  css='.c{display:flex;flex-direction:column;align-items:flex-start;background:#eee;padding:6px} .i{background:#9fc;padding:8px 20px;margin:3px}',
  steps=['column: trục chính thành dọc; các mục xếp từ trên xuống.','Lúc này justify-content căn theo chiều dọc, align-items căn theo chiều ngang.','align-items: flex-start đưa các mục về phía trái (đầu trục phụ).'],
  err='Đổi sang column mà vẫn nghĩ justify-content căn ngang.'),
 html('flex-wrap và flex-grow',
  '<div class="c"><div class="i">Rộng 1 phần</div><div class="i g">Giãn chiếm phần còn lại</div><div class="i">Rộng 1 phần</div></div>',
  css='.c{display:flex;background:#eee;padding:6px;gap:6px} .i{background:#cdf;padding:8px} .g{flex-grow:1;background:#fdc}',
  why='flex-grow:1 cho mục đó chiếm hết chỗ trống còn lại; flex-wrap:wrap cho phép mục xuống dòng khi hết chỗ.'))
put('w5',3,
 html('position: relative dịch khỏi chỗ gốc, vẫn chiếm chỗ cũ',
  '<p>Trước</p><p class="r">Đoạn relative</p><p>Sau</p>',
  css='.r{position:relative;left:30px;top:10px;background:#fd9}',
  steps=['relative dịch phần tử so với vị trí bình thường của chính nó.','Chỗ cũ vẫn được giữ, nên đoạn "Sau" không nhảy lên.']),
 html('position: absolute theo tổ tiên có position',
  '<div class="cha">Khung cha (position: relative)<span class="con">Góc phải trên</span></div>',
  css='.cha{position:relative;height:90px;background:#eee;padding:6px} .con{position:absolute;top:6px;right:6px;background:#9cf;padding:4px}',
  steps=['absolute lấy phần tử ra khỏi dòng chảy: các phần tử khác coi như nó không tồn tại.','Nó định vị theo tổ tiên gần nhất có position khác static, ở đây là .cha.','Nếu .cha không có position, nó sẽ định vị theo cả trang.'],
  err='Quên đặt position: relative cho khung cha nên phần tử absolute bay ra mép trang.'),
 txt('Đơn vị: px, em, rem, %',
  ['Chọn đơn vị theo việc cần làm.'],
  code='px   : cố định theo điểm ảnh\nem   : theo cỡ chữ của phần tử CHA (2em = gấp đôi cỡ chữ cha)\nrem  : theo cỡ chữ của phần tử gốc html (dễ kiểm soát)\n%    : theo kích thước phần tử cha\n\nVí dụ: cha có font-size:20px; con font-size:1.5em → con 30px',lang='text'),
 html('Thiết kế đáp ứng bằng @media',
  '<p class="t">Thu hẹp cửa sổ dưới 600px thì chữ đổi màu.</p>',
  css='.t{color:green;font-size:18px} @media (max-width:600px){.t{color:red;font-size:14px}}',
  why='@media (max-width: 600px) chỉ áp dụng khi khung nhìn rộng không quá 600px (điện thoại). Rộng hơn thì quy tắc ngoài @media được dùng.'))

# ================= w6 =================
put('w6',0,
 txt('Quy trình 6 bước và việc cụ thể ở mỗi bước',
  ['Ví dụ: làm website lớp 12A.'],
  steps=['Xác định mục đích và đối tượng: để chia sẻ tài liệu cho 40 bạn trong lớp, người dùng là học sinh.','Phác thảo cấu trúc: trang chủ, tài liệu, thành viên, liên hệ; vẽ sơ đồ trang và menu.','Thiết kế giao diện: chọn bảng màu, phông chữ, bố cục chung.','Tạo nội dung bằng HTML/CSS hoặc trình tạo trang (Google Sites).','Kiểm thử: liên kết, chính tả, hiển thị trên điện thoại và máy tính.','Xuất bản và bảo trì: đưa lên máy chủ, cập nhật nội dung, sửa liên kết hỏng.'],
  why='Đề hay hỏi "bước nào làm trước": mục đích và đối tượng luôn đầu tiên; kiểm thử trước xuất bản.'),
 txt('Sơ đồ trang và menu thống nhất',
  ['Mọi trang dùng chung một tệp CSS và cùng đầu trang (menu) để giao diện thống nhất.'],
  code='Trang chủ ─┬─ Tài liệu\n           ├─ Thành viên\n           └─ Liên hệ\n\n<head> mọi trang: <link rel="stylesheet" href="css/style.css">',lang='text',
  why='Sửa một tệp CSS thì cả website đổi, đỡ mất công và tránh mỗi trang một kiểu.'))
put('w6',1,
 txt('Danh sách kiểm tra trước khi xuất bản',
  ['Hãy duyệt từng mục. Thiếu mục nào là còn lỗi.'],
  steps=['Liên kết: bấm thử từng liên kết, không còn trang lỗi.','Chính tả và nội dung đã được người khác đọc.','Biểu mẫu: gửi thử, ô required hoạt động.','Hiển thị đúng trên nhiều trình duyệt.','Hiển thị tốt trên điện thoại (thiết kế đáp ứng).','Tốc độ: ảnh không quá nặng.']),
 txt('Xuất bản và bảo trì',
  ['Xuất bản là đưa các tệp lên máy chủ web có tên miền để mọi người truy cập.'],
  steps=['Chọn dịch vụ lưu trữ (hosting) và tên miền.','Tải các tệp HTML, CSS, ảnh lên máy chủ.','Mở bằng URL thật, kiểm tra lại.','Bảo trì: cập nhật nội dung, sửa liên kết hỏng, sao lưu, cập nhật bảo mật.'],
  err='Cho rằng làm xong và đưa lên là kết thúc; website cần bảo trì định kỳ.'),
 txt('Thiết kế đáp ứng (responsive) là gì và làm thế nào?',
  ['Thiết kế đáp ứng giúp một trang hiển thị tốt trên cả màn hình điện thoại lẫn máy tính.'],
  code='/* đơn vị tương đối */\n.khung { width: 90%; max-width: 900px; }\n/* khi màn hình nhỏ */\n@media (max-width: 600px) { .menu { flex-direction: column; } }',lang='css',
  steps=['Dùng đơn vị tương đối (%, rem) thay vì px cố định.','Dùng Flexbox để các mục tự xếp lại.','Dùng @media để đổi bố cục theo độ rộng màn hình.']))
if __name__=='__main__':
    save()

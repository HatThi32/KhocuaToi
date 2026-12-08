# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
c='q_w6a';B='WEB 6A'
S=[]
S.append(TITLE('TIN HỌC · WEB 6A','QUY TRÌNH THIẾT KẾ<br>VÀ XUẤT BẢN WEBSITE','Các bước làm website, cấu trúc thư mục, dùng chung một tệp CSS, kiểm thử, xuất bản và công cụ tạo trang như Google Sites.',['quy trình','thư mục','CSS chung','kiểm thử','xuất bản']))
S.append(goals(c,B,['Sắp xếp đúng <b>quy trình</b> xây dựng website.','Tổ chức <b>thư mục</b> và dùng <b>một CSS chung</b> cho nhiều trang.','Biết <b>kiểm thử</b> trên nhiều trình duyệt và thiết bị.','Nêu cách <b>xuất bản</b> và công cụ tạo trang (Google Sites).'],['Quy trình','Thư mục, CSS chung','Kiểm thử','Xuất bản']))
S.append(LT(c,B+' · 1','Quy trình xây dựng website',
 '<b>Quy trình xây dựng website</b> gồm các bước nối tiếp: <b>xác định mục tiêu → thiết kế → xây dựng → kiểm thử → xuất bản → bảo trì</b>.',
 None,
 STEPS(['<b>Xác định mục tiêu</b>, đối tượng người dùng, nội dung.','<b>Thiết kế</b>: sơ đồ trang, bố cục, màu sắc, phông chữ.','<b>Xây dựng</b>: viết HTML, CSS (và JavaScript).','<b>Kiểm thử</b>: lỗi, liên kết, thiết bị.','<b>Xuất bản</b> lên Internet và <b>bảo trì</b>, cập nhật.']),'Các bước',
 '',
 'Thứ tự: <b>mục tiêu → thiết kế → xây dựng → kiểm thử → xuất bản</b>.',fs=21))
S.append(LT(c,B+' · 1','Sơ đồ website và tổ chức thư mục',
 '<b>Sơ đồ website</b> là bản vẽ các trang và liên kết giữa chúng, thường bắt đầu từ trang chủ <b>index.html</b> tới các trang con.',
 ['Nên tổ chức tệp theo loại: thư mục <code>css/</code> chứa tệp định dạng, <code>anh/</code> chứa hình, <code>js/</code> chứa mã script; các trang HTML đặt ở thư mục gốc hoặc thư mục con theo chủ đề.',
  'Dùng <b>đường dẫn tương đối</b> để toàn bộ website chuyển sang máy chủ khác vẫn hoạt động. Đặt tên tệp <b>không dấu, không khoảng trắng</b> và nhất quán chữ thường để tránh lỗi trên máy chủ.'],
 None,'',
 CODE('web/\n├── index.html\n├── gioithieu.html\n├── css/\n│   └── style.css\n└── anh/\n    └── logo.png',19),
 'Trang chủ <b>index.html</b>; tệp chia theo <b>css/, anh/, js/</b>; dùng đường dẫn <b>tương đối</b>.',fs=20))
S.append(LT(c,B+' · 2','Một tệp CSS dùng chung',
 'Mọi trang cùng nối <b>một tệp CSS ngoài</b> (style.css) bằng thẻ <b>link</b> đặt trong <b>head</b>, để toàn website có giao diện thống nhất.',
 ['Khi cần đổi màu hay phông chữ, ta <b>sửa một nơi, cả website đổi theo</b>. Cách này giảm lặp mã, tiết kiệm công bảo trì so với viết CSS riêng trong từng trang.',
  'Thứ tự ưu tiên nếu có nhiều nguồn: style trong thẻ mạnh hơn CSS nội bộ, CSS nội bộ và CSS ngoài ngang nhau nên rule viết sau sẽ thắng.'],
 None,'',
 CODE('<head>\n  <link rel="stylesheet" href="css/style.css">\n</head>',20),
 'Thẻ <b>link</b> nằm trong <b>head</b>; <b>sửa một tệp</b> đổi cả website.',fs=20))
S.append(LT(c,B+' · 2','Bố cục trang phổ biến',
 'Bố cục trang phổ biến chia thành các vùng bằng <b>thẻ ngữ nghĩa</b>: <b>header</b> (đầu trang), <b>nav</b> (menu), <b>main</b> (nội dung), <b>aside</b> (thanh bên), <b>footer</b> (chân trang).',
 ['Muốn chia nội dung thành hai cột (main và aside) dùng <b>Flexbox</b> với <code>display: flex</code> trên phần tử bao. Để trang dùng tốt trên điện thoại, dùng <b>@media</b> chuyển các cột thành xếp dọc khi màn hình hẹp.',
  'Việc dùng thẻ ngữ nghĩa giúp mã dễ đọc, hỗ trợ tìm kiếm và người dùng trình đọc màn hình.'],
 None,'',
 CODE('<header>…</header>\n<nav>…</nav>\n<div class="khung">\n  <main>…</main>\n  <aside>…</aside>\n</div>\n<footer>…</footer>',18),
 'Chia cột bằng <b>Flexbox</b>; đáp ứng điện thoại bằng <b>@media</b>.',fs=20))
S.append(LT(c,B+' · 3','Kiểm thử website',
 '<b>Kiểm thử</b> là bước rà soát website để phát hiện và sửa lỗi trước khi xuất bản.',
 ['Các nội dung cần kiểm tra: <b>liên kết</b> không hỏng (không có lỗi 404); <b>hiển thị</b> đúng trên nhiều trình duyệt (Chrome, Firefox, Edge); đúng trên nhiều <b>thiết bị</b> (máy tính, máy tính bảng, điện thoại); <b>chính tả</b>; ảnh tải được; tốc độ tải trang.',
  'Công cụ dành cho nhà phát triển (DevTools, mở bằng phím <b>F12</b>) cho phép xem cấu trúc HTML, CSS, thông báo lỗi và mô phỏng màn hình điện thoại.'],
 T(tr('Nội dung','Kiểm tra gì',h=True)+tr('Liên kết','không bị 404')+tr('Trình duyệt','hiển thị đúng')+tr('Thiết bị','đáp ứng màn hình')+tr('Tốc độ','ảnh nhẹ, tải nhanh')),'Danh sách kiểm tra',
 '',
 'DevTools mở bằng <b>F12</b>; kiểm thử trên <b>nhiều trình duyệt và thiết bị</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 4','Xuất bản website',
 '<b>Xuất bản</b> là đưa website lên <b>máy chủ</b> để mọi người truy cập qua Internet bằng URL.',
 ['Cần có <b>tên miền</b> và <b>dịch vụ lưu trữ</b> (hosting): thuê máy chủ hoặc dùng dịch vụ miễn phí. Sau khi tải các tệp lên máy chủ, người dùng gõ URL và trình duyệt tải trang.',
  'Người không rành lập trình có thể dùng công cụ tạo trang như <b>Google Sites</b>: kéo thả, không cần viết mã, nhưng ít tuỳ biến hơn tự viết HTML, CSS. Sau xuất bản vẫn phải kiểm tra lại và bảo trì.'],
 None,'',
 '',
 'Xuất bản cần <b>tên miền + hosting</b>; Google Sites tạo trang <b>không cần mã</b>.',fs=21))
S.append(SELF(c,B+' · 5','Tự kiểm tra: sắp xếp bước','Sắp xếp theo thứ tự: (1) xuất bản; (2) xác định mục tiêu; (3) kiểm thử; (4) xây dựng bằng HTML, CSS; (5) thiết kế bố cục.','',P('<b>Đúng thứ tự: (2) → (5) → (4) → (3) → (1)</b>: mục tiêu → thiết kế → xây dựng → kiểm thử → xuất bản.'),20))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Nhiều trang nối chung một tệp CSS ngoài. (b) Thẻ link đặt trong body. (c) Cần kiểm thử trên nhiều trình duyệt. (d) Google Sites cần viết mã HTML. (e) Dùng đường dẫn tương đối giúp chuyển thư mục không hỏng.','',P('(a) <b>Đúng</b>.','(b) <b>Sai</b>: link đặt trong <b>head</b>.','(c) <b>Đúng</b>.','(d) <b>Sai</b>: kéo thả, không cần viết mã.','(e) <b>Đúng</b>.'),20))
S+=END(c,B,['Quy trình: <b>mục tiêu → thiết kế → xây dựng → kiểm thử → xuất bản → bảo trì</b>.','Tổ chức thư mục: css/, anh/, index.html; dùng <b>đường dẫn tương đối</b>.','<b>Một CSS chung</b> nối bằng link trong head.','Kiểm thử: liên kết, trình duyệt, thiết bị.','Xuất bản: hosting + tên miền; hoặc <b>Google Sites</b>.'],[('Giao diện thống nhất','CSS chung'),('Không cần mã','Google Sites'),('Gỡ lỗi','F12 DevTools'),('Trang chủ','index.html')],'Đặt link trong body; để liên kết hỏng; không thử trên điện thoại.',['<b>Favicon</b> biểu tượng tab.','<b>SEO</b> cơ bản: title, mô tả.','Sao lưu trước khi cập nhật.'],['<b>Git và GitHub Pages</b>.','<b>HTTPS</b> bắt buộc cho trang đăng nhập.','Hiệu năng: nén ảnh.'],
 [('Bước nào sau xây dựng?',),('Thẻ nối CSS ngoài?',),('Công cụ tạo trang không cần mã?',),('Trang chủ thường tên?',),('Phím mở DevTools?',)],
 [('<b>Kiểm thử</b>.',),('<b>link</b>.',),('<b>Google Sites</b>.',),('<b>index.html</b>.',),('<b>F12</b>.',)],
 [('Mức 1. Vẽ sơ đồ 3 trang và liên kết giữa chúng.',),('Mức 1. Viết dòng nối css/style.css.',),('Mức 2. Lập danh sách kiểm thử 5 mục.',),('Mức 2. So sánh viết mã và dùng Google Sites.',),('Mức 3 (HSG). Giải thích vì sao dùng một CSS chung giảm chi phí bảo trì.',),('Mức 3 (HSG). Tìm 3 lỗi có thể xảy ra khi xuất bản mà không có ở máy cục bộ.',)],
 [('Trang chủ ↔ 2 trang con.',),('<code>&lt;link rel="stylesheet" href="css/style.css"&gt;</code>.',),('Liên kết, trình duyệt, thiết bị, chính tả, tốc độ.',),('Mã linh hoạt; Sites nhanh, ít tuỳ biến.',),('Sửa một tệp đổi cả site.',),('Đường dẫn tuyệt đối, tên tệp hoa/thường, thiếu tệp tải lên.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Sơ đồ website và tổ chức thư mục',EXP(c,T,'Ví dụ: sơ đồ trang và thư mục',
 '<b>Sơ đồ website</b> cho biết có những trang nào và nối với nhau ra sao; mỗi trang một tệp trong thư mục có tổ chức.',
 'cay = {"index.html": ["gioithieu.html", "baihoc.html", "lienhe.html"], "baihoc.html": ["bai1.html", "bai2.html"]}\ndef in_cay(t, thut=0):\n    print("  " * thut + t)\n    for con in cay.get(t, []):\n        in_cay(con, thut + 1)\nin_cay("index.html")',
 'Kết quả đọc như thư mục: trang chủ ở gốc, mỗi trang con thụt vào. Từ sơ đồ này viết menu chung và liên kết (href) cho mỗi trang.'))
after(S,'Một tệp CSS dùng chung',EXW(c,T,'Ví dụ: hai trang dùng chung một CSS',
 'Mọi trang nhúng cùng một tệp <b>style.css</b> bằng thẻ <b>link</b> nên giao diện thống nhất và chỉ sửa một nơi.',
 '<!-- trang1.html và trang2.html đều có: -->\n<link rel="stylesheet" href="style.css">\n<h2>Tiêu đề trang</h2>\n<p>Nội dung</p>',
 'h2{color:#1565C0;border-bottom:3px solid #1565C0}\np{font-size:18px}',
 'Mọi trang có h2 xanh gạch chân giống hệt nhau; nếu đổi màu trong style.css, tất cả các trang đổi theo.',h=110))
after(S,'Bố cục trang phổ biến',EXW(c,T,'Ví dụ: bố cục trang phổ biến',
 'Bố cục phổ biến: đầu trang, menu, nội dung chính, chân trang.',
 '<header>Tên website</header>\n<nav>Menu</nav>\n<main>Nội dung chính</main>\n<footer>Liên hệ</footer>',
 'header,nav,main,footer{display:block;padding:5px;margin:2px}\nheader{background:#1565C0;color:white}\nnav{background:#BBDEFB}\nmain{background:#F5F5F5;height:30px}\nfooter{background:#455A64;color:white}',
 'Bốn vùng xếp từ trên xuống, mỗi vùng một nhiệm vụ rõ ràng; dùng thẻ ngữ nghĩa giúp máy tìm kiếm hiểu cấu trúc.',h=170))

mkdeck('w6a.html','Web 6A · Quy trình thiết kế và xuất bản website',S)

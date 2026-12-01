# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w1c';B='WEB 1C'
S=[]
S.append(TITLE('TIN HỌC · WEB 1C','LIÊN KẾT, HÌNH ẢNH<br>ÂM THANH, VIDEO, IFRAME','Thẻ a và href, đường dẫn tương đối – tuyệt đối, liên kết nội trang #id, target, ảnh với alt, audio, video, source, iframe.',['a href','đường dẫn','img alt','video','iframe']))
S.append(goals(c,B,['Tạo <b>liên kết</b> bằng thẻ a; chọn đúng <b>đường dẫn tương đối / tuyệt đối</b>.','Dùng <b>#id</b>, <b>target="_blank"</b>, liên kết trên <b>hình ảnh</b>.','Chèn <b>ảnh</b> đúng src, alt, width, height.','Dùng <b>audio, video, source, controls, poster, autoplay</b>.','Nhúng trang khác bằng <b>iframe</b>.'],['Thẻ a','Đường dẫn','Ảnh','Audio, video','iframe, tự kiểm tra']))
S.append(LT(c,B+' · 1','Thẻ a và thuộc tính href',
 '<b>&lt;a&gt;</b> (anchor) tạo <b>siêu liên kết</b>; thuộc tính <b>href</b> (hypertext reference) chứa <b>địa chỉ đích</b>, còn nội dung giữa hai thẻ là chữ người dùng nhấp vào.',
 ['Đường dẫn trong href có hai loại: <b>tuyệt đối</b> (đầy đủ, như <code>https://www.tinhoc.edu.vn/a.html</code>, dùng khi liên kết ra website khác) và <b>tương đối</b> (tính từ vị trí tệp hiện tại, như <code>BT/bai1.html</code>, dùng trong cùng website).',
  'Đường dẫn tương đối dễ di chuyển cả website sang nơi khác. Kí hiệu <code>../</code> nghĩa là lên một thư mục cha, <code>./</code> là thư mục hiện tại.'],
 None,'',
 CODE('<a href="BT/bai1.html">Bài 1</a>\n<a href="https://www.google.com">Google</a>',19),
 'Cùng website: đường dẫn <b>tương đối</b>; website khác: <b>tuyệt đối</b> (có https://).',fs=20))
S.append(TB(c,B+' · 1','Đường dẫn tương đối và tuyệt đối',['Loại','Đặc điểm','Ví dụ'],[['<b>Tuyệt đối</b>','đầy đủ <b>giao thức + tên miền</b>; dùng cho website <b>khác</b>','https://vnexpress.net/the-thao.html'],['<b>Tương đối</b>','tính từ <b>vị trí tệp hiện tại</b>; dùng trong <b>cùng website</b>','BT/bai1.html'],['Cùng thư mục','chỉ ghi tên tệp','gioithieu.html'],['Thư mục con','tênthưmục/tệp','BT/bai1.html'],['Lên thư mục cha','<b>../</b> rồi tên tệp','../index.html']],note=KEY('Liên kết <b>ra website khác</b> bắt buộc dùng <b>tuyệt đối</b>; trong cùng website nên dùng <b>tương đối</b> để chuyển thư mục không hỏng.')))
S.append(S2(c,B+' · 1','Ví dụ: tính đường dẫn tương đối',card('Cây thư mục',CODE('web/\n├── index.html\n└── BT/\n    ├── bai1.html\n    └── bai2.html',22)+P('Từ <b>index.html</b> tới <b>bai1.html</b>: <b>BT/bai1.html</b>.','Từ <b>bai1.html</b> tới <b>index.html</b>: <b>../index.html</b>.','Từ <b>bai1.html</b> tới <b>bai2.html</b>: <b>bai2.html</b> (cùng thư mục).')),T(tr('Từ','Đến','href',h=True)+tr('index.html','BT/bai1.html','<b>BT/bai1.html</b>')+tr('bai1.html','index.html','<b>../index.html</b>')+tr('bai1.html','bai2.html','<b>bai2.html</b>'))+WARN('Viết <code>BT.bai1.html</code> (dấu chấm thay /) hoặc <code>/bai1.html</code> (gốc website) đều <b>sai</b> với cấu trúc này.')))
S.append(LT(c,B+' · 1','Liên kết nội trang bằng #id',
 '<b>Liên kết nội trang</b> nhảy tới một vị trí trong <b>cùng trang</b>: đặt <b>id</b> cho phần tử đích và viết <code>href="#tênid"</code>.',
 ['Cách làm phổ biến là tạo <b>mục lục</b> ở đầu trang: mỗi mục lục là một liên kết tới tiêu đề h2 có id tương ứng. Nhấp vào, trang cuộn tới đúng vị trí.',
  'Dấu <code>#</code> đứng trước tên id; id phải <b>trùng khớp chính xác</b> với phần tử đích, và mỗi id là duy nhất trong trang.'],
 None,'',
 CODE('<a href="#m2">Tới mục 2</a>\n...\n<h2 id="m2">Mục 2</h2>',20),
 '<code>href="#m2"</code> nhảy tới phần tử có <b>id="m2"</b>.',fs=20))
S.append(LT(c,B+' · 1','target="_blank" và liên kết trên hình ảnh',
 '<b>target="_blank"</b> mở liên kết trong <b>tab mới</b>. Có thể đặt <b>thẻ img bên trong thẻ a</b> để biến hình ảnh thành liên kết.',
 ['Mặc định liên kết mở ngay trong tab hiện tại. Thêm <code>target="_blank"</code> khi muốn giữ trang cũ, thường dùng cho liên kết ra website khác; nên kèm <code>rel="noopener"</code> để an toàn.',
  'Khi bọc img trong a, nhấp vào ảnh sẽ chuyển trang; nhớ đặt thuộc tính <code>alt</code> mô tả mục đích liên kết.'],
 None,'',
 CODE('<a href="https://vnexpress.net" target="_blank">\n  <img src="logo.png" alt="Báo VnExpress">\n</a>',18),
 '<b>target="_blank"</b> = tab mới; ảnh làm liên kết: <b>img nằm trong a</b>.',fs=20))
S.append(LT(c,B+' · 1','Các loại liên kết khác',
 'Ngoài trang web, thuộc tính href còn dùng để mở <b>thư điện tử</b>, <b>gọi điện</b> hoặc <b>tải tệp</b>.',
 ['<code>href="mailto:abc@mail.com"</code> mở chương trình thư để gửi email; <code>href="tel:0123456789"</code> gọi số điện thoại trên thiết bị di động; liên kết tới tệp (.pdf, .zip) khiến trình duyệt mở hoặc tải về.',
  'Thuộc tính <code>download</code> yêu cầu trình duyệt tải tệp về thay vì mở.'],
 T(tr('Cách viết','Tác dụng',h=True)+tr('mailto:…','gửi email')+tr('tel:…','gọi điện')+tr('#id','nhảy trong trang')+tr('tệp .pdf','mở hoặc tải tệp')),'Các dạng href',
 '',
 'Gửi email: <b>mailto:</b>; gọi điện: <b>tel:</b>; trong trang: <b>#id</b>.',fs=20,corepos='left'))
# ảnh
S.append(LT(c,B+' · 2','Chèn ảnh với img',
 '<b>&lt;img&gt;</b> là <b>thẻ rỗng</b> dùng để chèn ảnh. Hai thuộc tính chính: <b>src</b> (đường dẫn tới tệp ảnh) và <b>alt</b> (văn bản thay thế).',
 ['Có thể đặt <code>width</code> và <code>height</code> để quy định kích thước; chỉ đặt một chiều thì ảnh giữ tỉ lệ. Định dạng thường dùng: JPG (ảnh chụp), PNG (nền trong suốt), GIF (động), SVG (vector).',
  'Thuộc tính <b>alt</b> hiển thị khi ảnh lỗi, được trình đọc màn hình đọc cho người khiếm thị và giúp công cụ tìm kiếm hiểu ảnh. Vì vậy <b>nên luôn có alt</b>.'],
 None,'',
 CODE('<img src="hinh/meo.jpg"\n     alt="Con mèo" width="200">',20),
 '<b>src</b> = đường dẫn ảnh; <b>alt</b> = văn bản thay thế; img là <b>thẻ rỗng</b>.',fs=20))
S.append(LT(c,B+' · 2','Ảnh bị lỗi thì sao?',
 'Khi đường dẫn <b>src sai</b> hoặc tệp ảnh bị mất, trình duyệt hiển thị <b>biểu tượng ảnh hỏng</b> cùng nội dung của <b>alt</b>.',
 ['Nguyên nhân thường gặp: sai tên tệp (phân biệt chữ hoa, chữ thường trên máy chủ), sai thư mục, thiếu phần mở rộng .jpg hay .png, hoặc ảnh chưa được tải lên.',
  'Cách kiểm tra: mở đường dẫn ảnh trực tiếp trong trình duyệt; kiểm tra lại đường dẫn tương đối so với vị trí tệp HTML.'],
 None,'',
 CODE('<img src="anh-khong-co.png"\n     alt="Sơ đồ mạng">',20)+BROWSER('<img src="khong-co.png" alt="Sơ đồ mạng">','',h=100),
 'Ảnh lỗi: hiện <b>alt</b>; kiểm tra <b>đường dẫn</b> và <b>tên tệp</b>.',fs=20))
# media
S.append(LT(c,B+' · 3','Âm thanh với audio',
 '<b>&lt;audio&gt;</b> nhúng âm thanh vào trang. Thuộc tính <b>controls</b> hiện thanh điều khiển phát, dừng, âm lượng.',
 ['Nguồn âm thanh đặt trong <code>src</code>. Định dạng phổ biến: mp3, ogg, wav. Thuộc tính <code>autoplay</code> tự phát, <code>loop</code> lặp lại, <code>muted</code> tắt tiếng.',
  'Trình duyệt hiện đại thường <b>chặn tự phát có tiếng</b>, vì vậy nên để người dùng chủ động bấm phát.'],
 None,'',
 CODE('<audio controls src="nhac.mp3">\n</audio>',20),
 'Có thanh điều khiển: thuộc tính <b>controls</b>.',fs=20))
S.append(LT(c,B+' · 3','Video với video',
 '<b>&lt;video&gt;</b> nhúng video; dùng giống audio, thêm <b>width</b>, <b>height</b> và <b>poster</b> (ảnh bìa hiển thị trước khi phát).',
 ['Định dạng phổ biến: mp4, webm, ogg. Cần <code>controls</code> để có thanh điều khiển. Nếu muốn dự phòng nhiều định dạng, đặt nhiều thẻ <code>&lt;source&gt;</code> bên trong video.',
  'Nội dung văn bản đặt giữa hai thẻ sẽ hiện khi trình duyệt không hỗ trợ video.'],
 None,'',
 CODE('<video controls width="320"\n       poster="bia.jpg" src="phim.mp4">\n</video>',19),
 '<b>poster</b> = ảnh bìa; <b>controls</b> = thanh điều khiển.',fs=20))
S.append(TB(c,B+' · 3','Thẻ source và các thuộc tính phương tiện',['Thuộc tính / thẻ','Ý nghĩa','Áp dụng'],[['<code>controls</code>','hiện bộ điều khiển','audio, video'],['<code>autoplay</code>','tự động phát','audio, video'],['<code>loop</code>','lặp lại','audio, video'],['<code>muted</code>','tắt tiếng','audio, video'],['<code>poster</code>','ảnh bìa','<b>chỉ video</b>'],['<code>width, height</code>','kích thước khung','<b>video</b>'],['<code>&lt;source&gt;</code>','<b>nhiều định dạng</b> để trình duyệt chọn','audio, video']],note=KEY('Thẻ <b>source</b> cho phép khai báo <b>nhiều định dạng</b>; trình duyệt chọn định dạng nó hỗ trợ.')))
S.append(LT(c,B+' · 4','Nhúng trang khác với iframe',
 '<b>&lt;iframe&gt;</b> tạo một <b>khung nội tuyến</b> để hiển thị <b>một trang web khác</b> ngay bên trong trang hiện tại.',
 ['Địa chỉ trang cần nhúng đặt trong <code>src</code>; kích thước đặt bằng <code>width</code> và <code>height</code>. Thường dùng để nhúng video YouTube, bản đồ, biểu mẫu.',
  'Một số website <b>không cho phép nhúng</b>; nhúng nội dung bên ngoài cần cân nhắc <b>an toàn</b> và bản quyền.'],
 None,'',
 CODE('<iframe src="https://example.com"\n        width="400" height="300">\n</iframe>',19),
 '<b>iframe</b> hiển thị <b>trang khác</b> trong khung; địa chỉ ở <b>src</b>.',fs=20))
S+=web_cmds(c,B,'w1c')
S.append(SELF(c,B+' · 5','Tự kiểm tra: đường dẫn tương đối','Trang index.html nằm cùng thư mục với thư mục con BT; trong BT có bai1.html. Giá trị href tương đối đúng từ index.html tới bai1.html?','web/\n├── index.html\n└── BT/\n    └── bai1.html',P('Từ index.html đi <b>vào thư mục BT</b> rồi tới tệp: <b>href="BT/bai1.html"</b>.','Dấu chấm (BT.bai1.html) không phải phân cách thư mục; <b>/bai1.html</b> tính từ gốc website; <b>https://BT/…</b> là tên miền sai.'),21))
S.append(SELF(c,B+' · 5','Tự kiểm tra: thẻ video và audio','Thuộc tính nào chỉ có ở video mà audio không có? Thẻ nào cho phép khai báo nhiều định dạng?','<video controls poster="bia.jpg">\n  <source src="v.mp4">\n  <source src="v.webm">\n</video>',P('<b>poster</b> (ảnh bìa) và <b>width, height</b> chỉ có ở video.','<b>&lt;source&gt;</b> khai báo nhiều định dạng, trình duyệt chọn định dạng phù hợp.'),20))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) alt là văn bản thay thế khi ảnh lỗi. (b) audio có poster. (c) iframe dùng để phát nhạc mp3. (d) Đặt img trong a tạo được liên kết trên ảnh. (e) Liên kết ra website khác bắt buộc dùng đường dẫn tương đối.','',P('(a) <b>Đúng</b>.','(b) <b>Sai</b>: poster chỉ ở video.','(c) <b>Sai</b>: iframe nhúng trang web; nhạc dùng audio.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: dùng đường dẫn tuyệt đối.'),20))
S+=END(c,B,['Thẻ <b>a href</b> tạo liên kết; ra ngoài dùng <b>tuyệt đối</b>, cùng website dùng <b>tương đối</b>.','<b>#id</b> là liên kết nội trang; <b>../</b> lên thư mục cha.','<b>img</b>: src, alt, width, height; <b>alt</b> khi ảnh lỗi.','<b>audio/video</b>: controls, autoplay, loop, muted; <b>source</b> nhiều định dạng; <b>poster</b> chỉ ở video.','<b>iframe</b> nhúng trang khác vào khung.'],[('Neo trong trang','#id'),('Mở tab mới','target="_blank"'),('Ảnh bìa video','poster'),('Nhiều định dạng','source')],'Dùng dấu chấm thay cho / trong đường dẫn; quên alt; cho audio poster; dùng iframe phát mp3.',['<b>download</b> để tải tệp.','<b>mailto:</b> mở thư.','Tên tệp phân biệt <b>hoa thường</b> trên máy chủ.'],['<b>Ảnh responsive</b> max-width:100%.','<b>figure/figcaption</b> cho ảnh có chú thích.','<b>loading="lazy"</b>.'],
 [('Thẻ tạo liên kết?',),('Thuộc tính chứa địa chỉ đích?',),('Thuộc tính văn bản thay thế của ảnh?',),('Thuộc tính hiện nút điều khiển media?',),('Thẻ nhúng trang web khác?',)],
 [('<b>a</b>.',),('<b>href</b>.',),('<b>alt</b>.',),('<b>controls</b>.',),('<b>iframe</b>.',)],
 [('Mức 1. Tạo liên kết mở trang Google trong tab mới.',),('Mức 1. Chèn ảnh logo.png rộng 120px có alt.',),('Mức 2. Viết mục lục 3 liên kết nhảy tới 3 mục trong cùng trang.',),('Mức 2. Chèn video có hai định dạng mp4, webm và poster.',),('Mức 3 (HSG). Cây thư mục có a/x.html, a/b/y.html, z.html; viết href từ y.html tới x.html, z.html.',),('Mức 3 (HSG). Giải thích vì sao ảnh không hiện dù đã viết img và cách kiểm tra.',)],
 [('<code>target="_blank"</code>.',),('<code>&lt;img src="logo.png" alt="…" width="120"&gt;</code>.',),('<code>href="#m1"</code> … <code>id="m1"</code>.',),('Hai <code>source</code> + <code>poster</code>.',),('Từ y.html: <b>../x.html</b>, <b>../../z.html</b>.',),('Sai src, sai hoa thường, tệp thiếu; xem alt.',)],hper=2)
mkdeck('w1c.html','Web 1C · Liên kết, ảnh, âm thanh, video',S)

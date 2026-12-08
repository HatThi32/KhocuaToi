# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w1a';B='WEB 1A'
def svgbox(h,b,lab=None,w=520):
    s='<svg viewBox="0 0 %d %d" style="width:100%%"><g font-family="sans-serif" font-weight="800">%s</g></svg>'%(w,h,b)
    return RES(s,lab) if lab else s
def rc(x,y,w,h,t,f='#BBDEFB',s='#1565C0',fs=22,tc='#0B2545'): return '<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="%s" stroke="%s" stroke-width="3"/><text x="%d" y="%d" text-anchor="middle" font-size="%d" fill="%s">%s</text>'%(x,y,w,h,f,s,x+w//2,y+h//2+fs//3,fs,tc,t)
def ar(x1,y1,x2,y2): return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#0B2545" stroke-width="3" marker-end="url(#ah)"/>'%(x1,y1,x2,y2)
AH='<defs><marker id="ah" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0 0L9 4.5L0 9z" fill="#0B2545"/></marker></defs>'
S=[]
S.append(TITLE('TIN HỌC · WEB 1A','WORLD WIDE WEB<br>VÀ CẤU TRÚC HTML','Web và Internet, URL, DNS, HTTP, trình duyệt dựng trang, phần tử – thẻ – thuộc tính, head và body, thẻ văn bản, thẻ ngữ nghĩa, id và class.',['URL','HTTP','HTML','head – body','id – class']))
S.append(goals(c,B,['Phân biệt <b>Internet</b> và <b>Web</b>; mô tả quy trình <b>từ khi gõ URL đến khi thấy trang</b>.','Đọc được các thành phần của <b>URL</b>; hiểu <b>DNS, HTTP/HTTPS, mã trạng thái</b>.','Nêu vai trò của <b>HTML, CSS, JavaScript</b>.','Viết đúng <b>cấu trúc tài liệu HTML</b>; biết cái gì ở <b>head</b>, cái gì ở <b>body</b>.','Dùng thẻ <b>văn bản</b>, thẻ <b>ngữ nghĩa HTML5</b>; phân biệt <b>id</b> và <b>class</b>.'],['Web, URL, DNS, HTTP','Trình duyệt dựng trang','Cấu trúc HTML','Thẻ văn bản, ngữ nghĩa','Id, class, tự kiểm tra']))
S.append(LT(c,B+' · 1','Internet và World Wide Web',
 '<b>Internet</b> là <b>mạng của các mạng máy tính</b> toàn cầu, nối hàng tỉ thiết bị bằng bộ giao thức TCP/IP. <b>World Wide Web</b> (WWW, gọi tắt là web) là <b>một dịch vụ chạy trên Internet</b>: hệ thống các trang web liên kết với nhau bằng siêu liên kết.',
 ['Có thể ví Internet như <b>hệ thống đường sá</b>, còn web chỉ là một loại phương tiện đi trên đó; thư điện tử, truyền tệp, gọi video cũng dùng Internet nhưng không phải là web. Vì vậy “mất Internet” khác với “không vào được một website”.',
  'Một website được lưu trên <b>máy chủ web</b>. Người dùng dùng <b>trình duyệt</b> (Chrome, Firefox, Edge…) để gửi yêu cầu, nhận tệp HTML, CSS, ảnh và hiển thị thành trang. Mỗi trang có một địa chỉ duy nhất gọi là URL.'],
 T(tr('Khái niệm','Vai trò',h=True)+tr('Internet','hạ tầng mạng toàn cầu')+tr('Web (WWW)','dịch vụ trang web liên kết')+tr('Trình duyệt','phần mềm xem trang')+tr('Máy chủ web','lưu và gửi trang')),'Phân biệt',
 '',
 'Web <b>không phải</b> là Internet: web chỉ là <b>một dịch vụ</b> chạy trên Internet.',fs=20,corepos='left'))
S.append(TB(c,B+' · 1','Các khái niệm cơ bản',['Khái niệm','Ý nghĩa','Ví dụ'],[['<b>Trang web</b>','một tài liệu <b>HTML</b> hiển thị được trên trình duyệt','index.html'],['<b>Website</b>','tập hợp các trang web có chung <b>tên miền</b>','tinhoc.edu.vn'],['<b>Trang chủ</b>','trang đầu tiên, điểm bắt đầu duyệt website','index.html'],['<b>Máy chủ web</b> (web server)','máy tính <b>lưu trữ website</b> và trả lời yêu cầu','—'],['<b>Trình duyệt</b> (browser)','phần mềm <b>yêu cầu, nhận, hiển thị</b> trang web','Chrome, Firefox, Edge'],['<b>Địa chỉ URL</b>','xác định <b>duy nhất</b> một tài nguyên trên web','https://…']],note=KEY('Mô hình <b>khách – chủ</b>: trình duyệt (khách) gửi <b>yêu cầu</b>, máy chủ web trả <b>phản hồi</b>.')))
S.append(S2(c,B+' · 1','Cấu trúc của địa chỉ URL',card('Các thành phần',P('Ví dụ: <b>https://www.tinhoc.edu.vn:443/bai/web.html?id=7#muc2</b>','<b>https</b>: giao thức. <b>www.tinhoc.edu.vn</b>: tên miền. <b>:443</b>: cổng (thường ẩn). <b>/bai/web.html</b>: đường dẫn tới tệp. <b>?id=7</b>: tham số truy vấn. <b>#muc2</b>: mỏ neo (đoạn trong trang).')),TB_ if False else T(tr('Thành phần','Ví dụ','Ý nghĩa',h=True)+tr('giao thức','https','cách trao đổi dữ liệu')+tr('tên miền','www.tinhoc.edu.vn','tên máy chủ')+tr('đường dẫn','/bai/web.html','tệp trên máy chủ')+tr('truy vấn','?id=7','dữ liệu gửi kèm')+tr('mỏ neo','#muc2','vị trí trong trang'))))
S.append(LT(c,B+' · 1','DNS: đổi tên miền thành địa chỉ IP',
 '<b>DNS</b> (Domain Name System – hệ thống tên miền) là dịch vụ <b>chuyển tên miền thành địa chỉ IP</b>, giống một “danh bạ” của Internet.',
 ['Máy tính liên lạc với nhau bằng <b>địa chỉ IP</b> (ví dụ 203.0.113.10), dãy số khó nhớ, trong khi con người dễ nhớ <b>tên miền</b> như tinhoc.edu.vn. Khi bạn gõ tên miền, trình duyệt hỏi máy chủ DNS để biết IP của máy chủ web rồi mới kết nối.',
  'Nếu DNS gặp sự cố, ta vẫn truy cập được website bằng địa chỉ IP nhưng không vào được bằng tên miền. Nhờ DNS, một tên miền có thể trỏ sang máy chủ khác mà người dùng không cần biết.'],
 FLOW([('Tên miền',''),('DNS',''),('Địa chỉ IP','')]) if False else None,'',
 '',
 'DNS: <b>tên miền → địa chỉ IP</b>. Không có DNS ta phải nhớ IP của từng website.',fs=21))
S.append(LT(c,B+' · 1','HTTP và HTTPS',
 '<b>HTTP</b> (HyperText Transfer Protocol) là <b>giao thức</b> quy định cách trình trình duyệt và máy chủ web trao đổi dữ liệu: trình duyệt gửi <b>yêu cầu</b> (request), máy chủ gửi <b>phản hồi</b> (response). <b>HTTPS</b> là HTTP có <b>mã hoá</b> (TLS).',
 ['Với HTTP, dữ liệu truyền đi ở dạng <b>văn bản thô</b>, người nghe lén trên đường truyền đọc được mật khẩu. HTTPS <b>mã hoá</b> nội dung nên bảo vệ được thông tin đăng nhập, thanh toán và xác thực được máy chủ; trình duyệt hiển thị biểu tượng ổ khoá.',
  'Phản hồi luôn kèm <b>mã trạng thái</b> cho biết kết quả: nhóm 2xx là thành công, 3xx là chuyển hướng, 4xx là lỗi từ phía yêu cầu, 5xx là lỗi ở máy chủ.'],
 T(tr('Mã','Ý nghĩa',h=True)+tr('200','OK, thành công')+tr('301','chuyển hướng vĩnh viễn')+tr('404','không tìm thấy')+tr('500','lỗi máy chủ')),'Mã trạng thái thường gặp',
 '',
 'Trang đăng nhập, thanh toán <b>phải dùng HTTPS</b>; <b>404</b> = không tìm thấy, <b>500</b> = lỗi ở máy chủ.',fs=20,corepos='left'))
S.append(S2(c,B+' · 1','Từ khi gõ URL đến khi thấy trang',card('Năm bước',STEPS(['Nhập <b>URL</b> vào thanh địa chỉ.','<b>DNS</b> trả về địa chỉ IP của máy chủ.','Trình duyệt gửi yêu cầu <b>HTTP/HTTPS</b> tới máy chủ.','Máy chủ gửi lại tệp <b>HTML</b>.','Trình duyệt đọc HTML, tiếp tục xin <b>CSS, ảnh, script</b> rồi hiển thị.'])),FLOW([('URL','gõ địa chỉ'),('DNS','→ IP'),('HTTP','yêu cầu'),('HTML','phản hồi')],520,'#1565C0',20)+KEY('Một trang thường cần <b>nhiều yêu cầu</b> (HTML, CSS, ảnh…).')))
S.append(S2(c,B+' · 2','Trình duyệt dựng trang như thế nào?',card('Từ mã đến hình',STEPS(['<b>Phân tích HTML</b> → dựng <b>cây phần tử (DOM)</b>.','Đọc <b>CSS</b>, tính kiểu cho từng phần tử.','<b>Bố trí</b> (layout): tính vị trí, kích thước.','<b>Vẽ</b> lên màn hình; <b>JavaScript</b> có thể thay đổi cây và vẽ lại.'])),svgbox(250,AH+rc(190,10,140,48,'html','#FFF9C4','#F9A825',22)+rc(90,90,130,48,'head','#BBDEFB','#1565C0',22)+rc(300,90,130,48,'body','#C8E6C9','#2E7D32',22)+rc(30,180,100,44,'title','#E3F2FD','#1565C0',20)+rc(230,180,80,44,'h1','#E8F5E9','#2E7D32',20)+rc(330,180,70,44,'p','#E8F5E9','#2E7D32',20)+rc(420,180,80,44,'img','#E8F5E9','#2E7D32',20)+ar(240,58,160,90)+ar(280,58,360,90)+ar(130,138,80,180)+ar(340,138,270,180)+ar(360,138,365,180)+ar(400,138,460,180),'Cây phần tử (DOM) của một trang')))
S.append(TB(c,B+' · 2','Ba ngôn ngữ làm nên trang web',['Ngôn ngữ','Vai trò','Ví dụ'],[['<b>HTML</b>','<b>cấu trúc và nội dung</b>: đâu là tiêu đề, đoạn văn, ảnh, liên kết','&lt;h1&gt;Chào&lt;/h1&gt;'],['<b>CSS</b>','<b>trình bày</b>: màu sắc, phông chữ, bố cục','h1 { color: red; }'],['<b>JavaScript</b>','<b>hành vi</b>: phản ứng với người dùng, thay đổi trang','nút bấm, kiểm tra biểu mẫu']],note=KEY('<b>HTML</b> là ngôn ngữ <b>đánh dấu siêu văn bản</b>, <b>không phải</b> ngôn ngữ lập trình (không có vòng lặp, rẽ nhánh). <b>CSS</b> chỉ định dạng, không truyền trang.')))
S.append(LT(c,B+' · 3','Phần tử, thẻ và thuộc tính',
 'Một <b>phần tử HTML</b> gồm <b>thẻ mở</b>, <b>nội dung</b> và <b>thẻ đóng</b>. <b>Thẻ</b> được đặt trong dấu <code>&lt; &gt;</code>, thẻ đóng có thêm dấu <b>/</b>. <b>Thuộc tính</b> cung cấp thông tin bổ sung và chỉ viết trong <b>thẻ mở</b>.',
 ['Cú pháp thuộc tính: <code>tên="giá trị"</code>, ví dụ <code>href="trang2.html"</code>. Một thẻ có thể có nhiều thuộc tính cách nhau bởi dấu cách. Tên thẻ và tên thuộc tính <b>không phân biệt chữ hoa, chữ thường</b> trong HTML.',
  '<b>Thẻ rỗng</b> (void element) không có nội dung và không có thẻ đóng, như <code>&lt;br&gt;</code>, <code>&lt;hr&gt;</code>, <code>&lt;img&gt;</code>. Các phần tử lồng nhau tạo thành <b>cây phần tử</b> mà trình duyệt gọi là DOM.'],
 None,'',
 CODE('<a href="trang2.html">Trang 2</a>\n<!-- a: thẻ; href: thuộc tính;\n     "Trang 2": nội dung -->\n<img src="anh.png" alt="Ảnh">',20),
 'Phần tử = <b>thẻ mở + nội dung + thẻ đóng</b>; thuộc tính viết trong <b>thẻ mở</b>; thẻ rỗng không có thẻ đóng.',fs=20))
S.append(LT(c,B+' · 3','Cấu trúc tối thiểu của một tài liệu HTML',
 'Một tài liệu HTML5 tối thiểu gồm: khai báo <code>&lt;!DOCTYPE html&gt;</code>, phần tử gốc <code>&lt;html&gt;</code>, phần <code>&lt;head&gt;</code> chứa thông tin về trang và phần <code>&lt;body&gt;</code> chứa nội dung hiển thị.',
 ['<b>DOCTYPE</b> báo cho trình duyệt biết đây là HTML5 để hiển thị theo chuẩn. <b>html</b> bao toàn bộ trang; thuộc tính <code>lang="vi"</code> cho biết ngôn ngữ. <b>head</b> không hiển thị nội dung trên trang nhưng chứa tiêu đề thẻ tab, mã hoá kí tự, liên kết CSS.',
  'Thẻ <code>&lt;meta charset="UTF-8"&gt;</code> trong head giúp hiển thị đúng chữ tiếng Việt có dấu. Mọi thứ người dùng nhìn thấy trong trang nằm trong <b>body</b>.'],
 None,'',
 CODE('<!DOCTYPE html>\n<html lang="vi">\n<head>\n  <meta charset="UTF-8">\n  <title>Trang đầu tiên</title>\n</head>\n<body>\n  <h1>Xin chào</h1>\n</body>\n</html>',18),
 '<b>head</b> = thông tin về trang (không hiển thị); <b>body</b> = nội dung hiển thị.',fs=20))
S.append(LT(c,B+' · 3','Cái gì đặt ở head, cái gì đặt ở body?',
 None,
 ['<b>head</b> chứa các thẻ <b>mô tả trang</b>: <code>title</code> (tên hiện trên thanh tab), <code>meta</code> (mã hoá, mô tả), <code>link</code> (nhúng tệp CSS), <code>style</code> (CSS nội bộ), <code>script</code> (mã JavaScript). Nội dung trong head không xuất hiện trong vùng hiển thị.',
  '<b>body</b> chứa mọi thứ <b>hiển thị cho người dùng</b>: tiêu đề h1–h6, đoạn văn p, danh sách, bảng, ảnh, video, biểu mẫu. Lỗi phổ biến là đặt thẻ h1 hoặc p vào head, khiến trình duyệt xử lí sai thứ tự.'],
 T(tr('head (không hiển thị)','body (hiển thị)',h=True)+tr('title: tên thanh tab','h1…h6, p, ul, table')+tr('meta: mã hoá, mô tả','img, a, video')+tr('link: nhúng CSS','form và ô nhập')+tr('style, script','div, section, footer')),'Bảng phân biệt',
 '',
 '<b>title</b> thuộc <b>head</b> và hiện ở <b>thanh tab</b>; <b>h1, p, img</b> thuộc <b>body</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 3','Lồng thẻ đúng thứ tự',
 'Các thẻ HTML lồng nhau thành <b>cây</b>; nguyên tắc lồng thẻ là <b>mở sau – đóng trước</b>: thẻ nào mở sau cùng thì phải đóng trước tiên.',
 ['Đúng: <code>&lt;b&gt;&lt;i&gt;Tin&lt;/i&gt;&lt;/b&gt;</code>. Sai: <code>&lt;b&gt;&lt;i&gt;Tin&lt;/b&gt;&lt;/i&gt;</code> vì các thẻ đóng chéo nhau. Trình duyệt thường cố “sửa” lỗi nhưng kết quả khó đoán.',
  'Thẻ <b>khối</b> (p, div, h1…) có thể chứa thẻ <b>nội tuyến</b> (b, i, a…); ngược lại <b>không nên</b> đặt thẻ khối trong thẻ nội tuyến, và không lồng p trong p.'],
 None,'',
 CODE('<!-- đúng -->\n<p><b><i>Tin học</i></b></p>\n\n<!-- sai: đóng chéo -->\n<p><b><i>Tin học</b></i></p>',20),
 'Quy tắc: <b>mở sau – đóng trước</b>; không lồng p trong p.',fs=20))
# văn bản
S.append(LT(c,B+' · 4','Tiêu đề h1 – h6 và đoạn văn p',
 '<b>h1 đến h6</b> là sáu cấp <b>tiêu đề</b>, h1 quan trọng và lớn nhất, h6 nhỏ nhất. <b>p</b> (paragraph) là thẻ cho <b>một đoạn văn</b>.',
 ['Tiêu đề thể hiện <b>cấp độ nội dung</b> chứ không dùng chỉ để làm chữ to; công cụ tìm kiếm và trình đọc màn hình dựa vào chúng để hiểu cấu trúc. Thông thường mỗi trang có <b>một h1</b>, các mục con dùng h2, h3 theo thứ tự.',
  'Trình duyệt tự thêm khoảng cách trên và dưới mỗi đoạn p. Muốn đổi cỡ chữ hay khoảng cách thì dùng CSS, không dùng thẻ tiêu đề sai mục đích.'],
 None,'',
 CODE('<h1>Tin học 12</h1>\n<h2>Chương 1</h2>\n<p>Đoạn giới thiệu.</p>',20)+BROWSER('<h1>Tin học 12</h1><h2>Chương 1</h2><p>Đoạn giới thiệu.</p>','',h=150),
 '<b>h1</b> lớn nhất, <b>h6</b> nhỏ nhất; tiêu đề thể hiện <b>cấp độ nội dung</b>.',fs=20))
S.append(LT(c,B+' · 4','Xuống dòng và đường kẻ: br, hr',
 '<b>&lt;br&gt;</b> chèn một lần <b>xuống dòng</b> trong cùng đoạn; <b>&lt;hr&gt;</b> vẽ một <b>đường kẻ ngang</b> phân cách nội dung. Cả hai đều là <b>thẻ rỗng</b>.',
 ['Thẻ br không tạo đoạn mới nên khoảng cách giữa hai dòng nhỏ hơn giữa hai đoạn p. Không dùng nhiều br liên tiếp để tạo khoảng trống; muốn tách đoạn thì dùng thẻ <code>p</code>, muốn khoảng cách thì dùng CSS.',
  'Vì là thẻ rỗng, br và hr không có thẻ đóng; có thể viết <code>&lt;br&gt;</code> hoặc <code>&lt;br /&gt;</code> đều được trình duyệt chấp nhận.'],
 None,'',
 CODE('<p>Dòng 1<br>Dòng 2</p>\n<hr>\n<p>Đoạn mới</p>',20)+BROWSER('<p>Dòng 1<br>Dòng 2</p><hr><p>Đoạn mới</p>','',h=130),
 '<b>br</b> xuống dòng, <b>hr</b> đường kẻ; cả hai là <b>thẻ rỗng</b>.',fs=20))
S.append(TB(c,B+' · 4','Các thẻ định dạng chữ',['Thẻ','Hiệu ứng','Ghi chú'],[['<code>&lt;b&gt;</code> hoặc <code>&lt;strong&gt;</code>','<b>chữ đậm</b>','strong nhấn mạnh <b>ý nghĩa</b>'],['<code>&lt;i&gt;</code> hoặc <code>&lt;em&gt;</code>','<i>chữ nghiêng</i>','em nhấn mạnh'],['<code>&lt;u&gt;</code>','<u>gạch chân</u>','dễ nhầm với liên kết'],['<code>&lt;sub&gt;</code>','H<sub>2</sub>O','chỉ số <b>dưới</b>'],['<code>&lt;sup&gt;</code>','x<sup>2</sup>','chỉ số <b>trên</b>'],['<code>&lt;mark&gt;</code>','<mark>tô sáng</mark>','đánh dấu'],['<code>&lt;del&gt;</code>','<del>gạch ngang</del>','nội dung đã xoá']],note=KEY('Công thức H₂O viết <b>H&lt;sub&gt;2&lt;/sub&gt;O</b>; x² viết <b>x&lt;sup&gt;2&lt;/sup&gt;</b>.')))
S.append(LT(c,B+' · 4','Khoảng trắng và kí tự đặc biệt',
 'Trình duyệt <b>gộp mọi dãy khoảng trắng và xuống dòng</b> trong mã HTML thành <b>một dấu cách</b>. Các kí tự đặc biệt phải viết bằng <b>thực thể HTML</b> (entity) có dạng <code>&amp;tên;</code>.',
 ['Muốn xuống dòng dùng <code>&lt;br&gt;</code> hoặc <code>&lt;p&gt;</code>, muốn giữ nguyên định dạng văn bản dùng <code>&lt;pre&gt;</code>. Việc thụt dòng trong mã nguồn chỉ giúp người viết dễ đọc, không ảnh hưởng hiển thị.',
  'Các dấu <code>&lt;</code> và <code>&gt;</code> được dùng để viết thẻ nên khi muốn hiển thị chúng phải viết thực thể.'],
 T(tr('Thực thể','Hiển thị',h=True)+tr('<code>&amp;lt;</code>','&lt;')+tr('<code>&amp;gt;</code>','&gt;')+tr('<code>&amp;amp;</code>','&amp;')+tr('<code>&amp;nbsp;</code>','dấu cách không ngắt dòng')),'Thực thể thường dùng',
 '',
 'Nhiều dấu cách chỉ hiện <b>một</b>; hiển thị &lt; bằng <b>&amp;lt;</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 5','Thẻ khối và thẻ nội tuyến',
 '<b>Thẻ khối</b> (block) chiếm <b>cả dòng</b>, tự xuống dòng trước và sau; <b>thẻ nội tuyến</b> (inline) chỉ chiếm <b>vừa nội dung</b> và nằm cùng dòng với chữ xung quanh.',
 ['Thẻ khối gồm h1–h6, p, div, ul, ol, table, form. Thẻ nội tuyến gồm a, b, i, em, strong, span, img. <b>div</b> là khối chung để gộp nhóm phần tử, <b>span</b> là nội tuyến chung để định dạng một đoạn chữ.',
  'Phân biệt quan trọng khi dùng CSS: thẻ khối đặt được chiều rộng, chiều cao; thẻ nội tuyến thì không. Kiểu hiển thị có thể đổi bằng thuộc tính <code>display</code>.'],
 T(tr('Khối (block)','Nội tuyến (inline)',h=True)+tr('p, h1–h6, div','a, b, i, span')+tr('ul, ol, li, table','em, strong, img')+tr('form, header, nav','input, label')),'Phân loại',
 '',
 '<b>div</b> là khối chung, <b>span</b> là nội tuyến chung; khối <b>chiếm cả dòng</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 5','Thẻ ngữ nghĩa trong HTML5',
 '<b>Thẻ ngữ nghĩa</b> (semantic) là thẻ có <b>tên cho biết vai trò</b> của vùng nội dung, thay cho việc dùng div chung chung.',
 ['<code>header</code>: phần đầu trang. <code>nav</code>: nhóm liên kết điều hướng chính. <code>main</code>: nội dung chính (mỗi trang một main). <code>section</code> và <code>article</code>: mục và bài viết độc lập. <code>aside</code>: nội dung phụ. <code>footer</code>: chân trang.',
  'Dùng thẻ ngữ nghĩa giúp công cụ tìm kiếm, trình đọc màn hình và lập trình viên hiểu cấu trúc trang; về hiển thị chúng cùng là phần tử khối, chưa có kiểu riêng cho tới khi áp CSS.'],
 None,'',
 CODE('<header>…</header>\n<nav>…</nav>\n<main>\n  <article>…</article>\n  <aside>…</aside>\n</main>\n<footer>…</footer>',18),
 '<b>nav</b> điều hướng chính; <b>main</b> nội dung chính; <b>aside</b> nội dung phụ.',fs=20))
S.append(LT(c,B+' · 5','Thuộc tính id và class',
 '<b>id</b> và <b>class</b> là hai thuộc tính “đặt tên” cho phần tử để CSS và JavaScript tìm đến. <b>id</b> là tên <b>duy nhất</b> trong cả trang; <b>class</b> là tên <b>nhóm</b> có thể dùng cho nhiều phần tử.',
 ['Mỗi giá trị id chỉ dùng <b>một lần</b> trong một trang, giống số căn cước. Id còn là đích của liên kết nội trang <code>&lt;a href="#id"&gt;</code>. Một class có thể gán cho nhiều phần tử, và một phần tử có thể có <b>nhiều class</b> cách nhau bằng dấu cách.',
  'Trong CSS, bộ chọn id viết <code>#tên</code>, bộ chọn class viết <code>.tên</code>. Tên chỉ nên gồm chữ không dấu, chữ số và dấu gạch ngang.'],
 None,'',
 CODE('<h2 id="gt">Giới thiệu</h2>\n<p class="note big">Ghi chú</p>\n<a href="#gt">Tới mục Giới thiệu</a>',19),
 '<b>id</b> duy nhất; <b>class</b> dùng nhiều lần; <code>href="#gt"</code> nhảy tới <b>id="gt"</b>.',fs=20))
S+=web_cmds(c,B,'w1a')
S.append(SELF(c,B+' · 6','Tự kiểm tra: vị trí các thẻ','Dòng nào của đoạn mã dưới đây đặt sai vị trí?','<html>\n<head>\n  <title>Trang chủ</title>\n  <h1>CLB Tin học</h1>\n  <link rel="stylesheet" href="s.css">\n</head>\n<body>\n  <p>Chào mừng</p>\n</body>\n</html>',P('<b>title</b> và <b>link</b> đúng chỗ ở <b>head</b>; <b>p</b> đúng chỗ ở <b>body</b>.','<b>&lt;h1&gt; nằm trong &lt;head&gt;</b> là sai: head chứa <b>thông tin về tài liệu</b>, còn nội dung hiển thị như h1, p phải ở <b>body</b>.'),19))
S.append(SELF(c,B+' · 6','Tự kiểm tra: thẻ cho chỉ số trên, dưới và xuống dòng','Viết HTML hiển thị “H₂O”, “x²” và một đoạn có hai dòng không tạo đoạn mới.','<p>H<sub>2</sub>O và x<sup>2</sup></p>\n<p>Dòng 1<br>Dòng 2</p>',P('Chỉ số dưới: <b>sub</b>; chỉ số trên: <b>sup</b>; xuống dòng trong cùng đoạn: <b>br</b> (thẻ rỗng).')+BROWSER('<p>H<sub>2</sub>O và x<sup>2</sup></p><p>Dòng 1<br>Dòng 2</p>',h=140,lab='Kết quả dựng thật'),21))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','Xét các phát biểu: (a) &lt;a href="#gt"&gt; nhảy tới phần tử có id="gt" trong cùng trang. (b) Hai phần tử trong cùng trang nên có id khác nhau. (c) Liên kết ra website khác chỉ được dùng đường dẫn tương đối. (d) HTML là ngôn ngữ lập trình có vòng lặp và rẽ nhánh.','<a href="#gt">Tới mục</a>\n<h2 id="gt">Giới thiệu</h2>',P('(a) <b>Đúng</b>: <b>#id</b> là liên kết nội trang.','(b) <b>Đúng</b>: id phải duy nhất.','(c) <b>Sai</b>: liên kết ra website khác dùng <b>đường dẫn tuyệt đối</b> (có https://).','(d) <b>Sai</b>: HTML là ngôn ngữ <b>đánh dấu</b> siêu văn bản, không có vòng lặp, rẽ nhánh.'),20))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): mã trạng thái HTTP','Trình duyệt gửi yêu cầu và nhận mã 404. Điều đó có nghĩa gì? Phân biệt với 200, 401, 500.','GET /baitap/khongco.html  → 404',P('<b>404 Not Found</b>: máy chủ <b>hoạt động bình thường nhưng không tìm thấy</b> tài nguyên được yêu cầu (địa chỉ sai hoặc trang bị xoá).','<b>200</b>: thành công. <b>401</b>: cần <b>xác thực</b> (chưa đăng nhập). <b>500</b>: lỗi <b>nội bộ</b> của máy chủ.')+KEY('Nhóm <b>4xx</b>: lỗi từ phía yêu cầu; nhóm <b>5xx</b>: lỗi phía máy chủ.'),21))
S+=END(c,B,['Web là <b>dịch vụ trên Internet</b>; trình duyệt gửi yêu cầu, máy chủ web trả phản hồi.','URL gồm <b>giao thức, tên miền, đường dẫn, truy vấn, mỏ neo</b>; <b>DNS</b> đổi tên miền thành IP.','<b>HTTPS</b> mã hoá; <b>404</b> = không tìm thấy; <b>500</b> = lỗi máy chủ.','HTML (cấu trúc) – CSS (trình bày) – JavaScript (hành vi).','<b>head</b> chứa thông tin (title ở thanh tab); <b>body</b> chứa nội dung hiển thị.','<b>id</b> duy nhất; <b>class</b> dùng chung; thuộc tính chỉ ở <b>thẻ mở</b>.'],[('Tên miền → IP','DNS'),('Điều hướng chính','nav'),('Xuống dòng','br'),('Neo trong trang','href="#id"')],'Đặt h1 trong head; viết thuộc tính ở thẻ đóng; trùng id; lồng thẻ sai thứ tự.',['Nhiều khoảng trắng trong HTML chỉ thành <b>một</b> dấu cách.','<code>&lt;b&gt;&lt;i&gt;…&lt;/b&gt;&lt;/i&gt;</code> là lồng sai.','<b>Chân trang (footer)</b>: bản quyền, liên hệ.','Liên kết ra ngoài: <b>đường dẫn tuyệt đối</b>.'],['<b>Thẻ meta viewport</b> cho điện thoại.','<b>Open Graph</b> khi chia sẻ.','<b>Accessibility</b>: thuộc tính alt, thẻ ngữ nghĩa.'],
 [('Thẻ title hiển thị ở đâu?',),('Thẻ nào chứa nội dung hiển thị của trang?',),('Cặp thẻ viết H₂O?',),('Mã 404 nghĩa là gì?',),('Thẻ nào dùng cho điều hướng chính?',)],
 [('Trên <b>thanh tab</b> của trình duyệt.',),('<b>body</b>.',),('H<b>&lt;sub&gt;</b>2<b>&lt;/sub&gt;</b>O.',),('Không tìm thấy tài nguyên.',),('<b>&lt;nav&gt;</b>.',)],
 [('Mức 1. Viết trang HTML có tiêu đề h1 “Lớp 12A1”, một đoạn giới thiệu và một đường kẻ ngang.',),('Mức 1. Viết đoạn văn có chữ “Tin học” đậm, “Python” nghiêng.',),('Mức 2. Viết bố cục có header, nav, main, aside, footer đúng ngữ nghĩa.',),('Mức 2. Tạo mục lục: ba liên kết nhảy tới ba tiêu đề h2 trong cùng trang.',),('Mức 3 (HSG). Phát hiện 3 lỗi trong đoạn: <code>&lt;html&gt;&lt;body&gt;&lt;h1&gt;A&lt;/h1&gt;&lt;p id="x"&gt;B&lt;b&gt;C&lt;/p&gt;&lt;/b&gt;&lt;p id="x"&gt;D&lt;/p&gt;&lt;/body&gt;&lt;/html&gt;</code>.',),('Mức 3 (HSG). Giải thích vì sao khi gõ tinhoc.edu.vn trình duyệt có thể gửi nhiều yêu cầu HTTP, và vai trò của DNS.',)],
 [('Khung: h1, p, hr.',),('<code>&lt;b&gt;Tin học&lt;/b&gt;, &lt;i&gt;Python&lt;/i&gt;</code>.',),('<code>&lt;header&gt;&lt;nav&gt;&lt;main&gt;&lt;aside&gt;&lt;footer&gt;</code>.',),('<code>&lt;a href="#m1"&gt;</code> … <code>&lt;h2 id="m1"&gt;</code>.',),('Lỗi: thiếu DOCTYPE/head; <b>lồng sai b và p</b>; <b>trùng id="x"</b>.',),('DNS trả IP; trình duyệt xin HTML rồi xin thêm CSS, ảnh, script.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'
after(S,'Internet và World Wide Web',EXP(c,T,'Ví dụ: một địa chỉ web gồm những phần nào?',
 'Mỗi trang web có một <b>địa chỉ URL</b>. Địa chỉ gồm <b>giao thức</b>, <b>tên miền</b> và <b>đường dẫn</b> tới tệp.',
 'from urllib.parse import urlparse\nurl = "https://truong.edu.vn/lop12/tin.html"\nu = urlparse(url)\nprint("giao thức :", u.scheme)\nprint("tên miền  :", u.netloc)\nprint("đường dẫn :", u.path)',
 'Máy tách đúng ba phần: <b>https</b> (cách trao đổi), <b>truong.edu.vn</b> (máy chủ nào), <b>/lop12/tin.html</b> (tệp nào trên máy chủ đó).',
 note=['urlparse tách địa chỉ giống cách trình duyệt đọc nó.']))
after(S,'DNS: đổi tên miền',EXP(c,T,'Ví dụ: DNS tra tên miền ra địa chỉ IP',
 '<b>DNS</b> giống danh bạ: người dùng nhớ <b>tên miền</b>, máy tính cần <b>địa chỉ IP</b>, DNS đổi từ tên sang số.',
 'dns = {"truong.edu.vn": "203.113.10.5", "google.com": "142.250.1.1"}\nfor ten in ["truong.edu.vn", "google.com", "khong-co.vn"]:\n    print(ten, "->", dns.get(ten, "không tìm thấy"))',
 'Tên có trong bảng thì ra địa chỉ IP; tên không có thì <b>không tìm thấy</b> và trình duyệt báo lỗi không mở được trang.',
 note=['Từ điển dns mô phỏng bảng tra của máy chủ DNS.']))
after(S,'HTTP và HTTPS',EXP(c,T,'Ví dụ: yêu cầu và phản hồi HTTP',
 'Trình duyệt gửi <b>yêu cầu</b> (request), máy chủ trả <b>phản hồi</b> (response) kèm <b>mã trạng thái</b>. <b>HTTPS</b> là HTTP có mã hoá.',
 'ma = {200: "OK: thành công", 301: "chuyển hướng", 404: "không tìm thấy trang", 500: "lỗi ở máy chủ"}\nprint("GET /lop12/tin.html HTTP/1.1")\nfor k in (200, 404, 500):\n    print(k, ma[k])\nprint("https://".startswith("https"), "-> mã hoá")',
 'Mã bắt đầu bằng <b>2</b> là thành công, <b>4</b> lỗi do người dùng/địa chỉ sai, <b>5</b> lỗi ở máy chủ. Có chữ <b>s</b> trong https nghĩa là dữ liệu được mã hoá.'))
after(S,'Phần tử, thẻ và thuộc tính',EXW(c,T,'Ví dụ: phần tử, thẻ và thuộc tính',
 'Một <b>phần tử</b> gồm <b>thẻ mở</b>, <b>nội dung</b>, <b>thẻ đóng</b>. <b>Thuộc tính</b> nằm trong thẻ mở, dạng tên="giá trị".',
 '<a href="https://example.com" target="_blank">Trang chủ</a>','',
 'Thẻ <b>a</b> là loại phần tử (liên kết). <b>href</b> cho biết đi đâu, <b>target="_blank"</b> mở tab mới. Chữ "Trang chủ" là <b>nội dung</b> giữa thẻ mở và thẻ đóng; trình duyệt hiển thị nội dung, không hiển thị các thẻ.',h=110))
after(S,'Cấu trúc tối thiểu của một tài liệu HTML',EXW(c,T,'Ví dụ: tài liệu HTML tối thiểu',
 'Một tài liệu gồm <b>&lt;!DOCTYPE html&gt;</b>, thẻ <b>html</b> bao ngoài, trong đó có <b>head</b> và <b>body</b>.',
 '<!DOCTYPE html>\n<html>\n<head><title>Trang của em</title></head>\n<body>\n<h1>Xin chào</h1>\n</body>\n</html>','',
 'Trình duyệt chỉ vẽ phần trong <b>body</b> (chữ "Xin chào"). Chữ trong <b>title</b> không hiện trong trang mà hiện trên <b>thanh tab</b> (tab ở khung trình duyệt).',h=120))
after(S,'Cái gì đặt ở head, cái gì đặt ở body?',EXW(c,T,'Ví dụ: head không hiển thị, body hiển thị',
 '<b>head</b> chứa thông tin <b>về</b> trang; <b>body</b> chứa nội dung người dùng <b>nhìn thấy</b>.',
 '<head><title>Bí mật</title><meta charset="utf-8"></head>\n<body><p>Chỉ đoạn này hiện ra.</p></body>','',
 'Dù viết chữ "Bí mật" trong head nhưng trang không hiện nó. Muốn một dòng chữ hiện ra trong trang thì phải đặt trong body.',h=100))
after(S,'Lồng thẻ đúng thứ tự',EXW(c,T,'Ví dụ: lồng thẻ đúng thứ tự',
 'Thẻ mở sau phải được <b>đóng trước</b>: &lt;b&gt;&lt;i&gt;chữ&lt;/i&gt;&lt;/b&gt;.',
 '<p><b><i>Đúng: đóng i trước, b sau</i></b></p>\n<p><b>Sai:<i>đóng b trước i</b></i></p>','',
 'Dòng đúng hiện đậm và nghiêng. Dòng sai trông gần giống nhưng thẻ bị đóng chéo nên trình duyệt phải tự đoán để sửa; cách này không bảo đảm, nên luôn đóng đúng thứ tự.',h=130))
after(S,'Tiêu đề h1 – h6 và đoạn văn p',EXW(c,T,'Ví dụ: sáu mức tiêu đề',
 '<b>h1</b> là tiêu đề lớn nhất, <b>h6</b> nhỏ nhất; <b>p</b> là đoạn văn.',
 '<h1>h1 lớn nhất</h1>\n<h3>h3 vừa</h3>\n<h6>h6 nhỏ nhất</h6>\n<p>Đây là một đoạn văn.</p>','',
 'Số càng nhỏ chữ càng to. Mỗi tiêu đề và mỗi đoạn p tự xuống dòng riêng (là thẻ khối).',h=190))
after(S,'Xuống dòng và đường kẻ: br, hr',EXW(c,T,'Ví dụ: br xuống dòng, hr kẻ ngang',
 '<b>br</b> xuống dòng, <b>hr</b> kẻ đường ngang; cả hai là <b>thẻ rỗng</b> (không có thẻ đóng).',
 '<p>Dòng một<br>Dòng hai<br>Dòng ba</p>\n<hr>\n<p>Đoạn bên dưới đường kẻ</p>','',
 'Ba dòng nằm trong cùng một đoạn p nhờ br. Hai thẻ br và hr không có nội dung nên không có thẻ đóng.',h=170))
after(S,'Các thẻ định dạng chữ',EXW(c,T,'Ví dụ: đậm, nghiêng, chỉ số trên, chỉ số dưới',
 '<b>b/strong</b> đậm, <b>i/em</b> nghiêng, <b>sup</b> chỉ số trên, <b>sub</b> chỉ số dưới.',
 '<p>Đậm: <b>quan trọng</b></p>\n<p>Nghiêng: <i>nhấn nhẹ</i></p>\n<p>x<sup>2</sup> và H<sub>2</sub>O</p>','',
 'sup nâng chữ lên (x²), sub hạ chữ xuống (H₂O). Dùng đúng thẻ vì đề thi hay hỏi cách viết x² hay H₂O.',h=160))
after(S,'Khoảng trắng và kí tự đặc biệt',EXW(c,T,'Ví dụ: nhiều dấu cách chỉ hiện một',
 'Nhiều dấu cách hoặc xuống dòng liên tiếp trong mã HTML chỉ được hiểu là <b>một dấu cách</b>. Muốn hiện kí tự đặc biệt dùng <b>thực thể</b>.',
 '<p>A        B\n\n\nC</p>\n<p>3 &lt; 5 và A&nbsp;&nbsp;&nbsp;B</p>','',
 'Dòng 1 (dù gõ nhiều cách) chỉ ra "A B C". Dòng 2: &amp;lt; hiện dấu &lt;, &amp;nbsp; giữ khoảng trắng.',h=130))
after(S,'Thẻ khối và thẻ nội tuyến',EXW(c,T,'Ví dụ: div độc chiếm dòng, span nằm trong dòng',
 '<b>Thẻ khối</b> (div, p, h1) xuống dòng riêng và chiếm cả chiều ngang; <b>thẻ nội tuyến</b> (span, a, b) nằm trong dòng.',
 '<div>Khối 1</div><div>Khối 2</div>\n<span>Dòng 1</span><span>Dòng 2</span>',
 'div,span{border:2px solid #E53935;margin:2px}',
 'Hai div (khung đỏ) nằm trên hai dòng; hai span nằm cạnh nhau trên cùng một dòng.',h=140))
after(S,'Thẻ ngữ nghĩa trong HTML5',EXW(c,T,'Ví dụ: header, nav, main, footer',
 '<b>Thẻ ngữ nghĩa</b> nói rõ vai trò của từng vùng: header (đầu trang), nav (menu), main (nội dung chính), footer (chân trang).',
 '<header>Đầu trang</header>\n<nav>Menu</nav>\n<main>Nội dung chính</main>\n<footer>Chân trang</footer>',
 'header,nav,main,footer{display:block;border:2px solid #1565C0;padding:4px;margin:3px}',
 'Cả bốn đều hiện như khối. Khác với div, tên thẻ cho biết vùng đó dùng để làm gì (máy tìm kiếm và trình đọc màn hình hiểu cấu trúc trang).',h=190))
after(S,'Thuộc tính id và class',EXW(c,T,'Ví dụ: id là duy nhất, class dùng chung',
 '<b>id</b> định danh <b>một</b> phần tử (không trùng); <b>class</b> đặt cho <b>nhiều</b> phần tử cùng kiểu.',
 '<p class="do">Đoạn 1 (class do)</p>\n<p class="do">Đoạn 2 (class do)</p>\n<p id="xanh">Đoạn 3 (id xanh)</p>',
 '.do{color:#C62828}\n#xanh{color:#1565C0}',
 'Hai đoạn cùng class "do" cùng đỏ; id "xanh" chỉ có một phần tử và hiện xanh.',h=140))

mkdeck('w1a.html','Web 1A · World Wide Web và cấu trúc HTML',S)

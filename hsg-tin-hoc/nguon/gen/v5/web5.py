# -*- coding: utf-8 -*-
from lib5 import M,T
W='web'
CHK=[]  # (id, html, selector, {thuộc tính: giá trị}) – kiểm bằng trình duyệt thật trong check_css.js
def C(html,sel,exp):CHK.append((html,sel,exp))
h='''<style>
  div { color: red !important; }
  p { color: blue; }
  div > p { color: green; }
</style>
<div>
  <p>Môn Tin học 12</p>
</div>'''
C(h,'p',{'color':'rgb(0, 128, 0)'})
M(W,'css-uutien',3,'Dòng chữ "Môn Tin học 12" hiển thị màu gì trên trình duyệt?','Xanh lá (green)','cả p và div > p đều áp dụng cho thẻ p; div > p có trọng số 2 lớn hơn p có trọng số 1.',[('Đỏ (red)','!important ở đây chỉ áp dụng cho thẻ div; thẻ p có quy tắc màu riêng nên không kế thừa màu của div.'),('Xanh dương (blue)','quy tắc p có trọng số 1, thấp hơn div > p.'),('Đen (black)','đen là màu mặc định, chỉ dùng khi không có quy tắc nào.')],'!important thắng khi các quy tắc cùng chọn MỘT phần tử. Màu của thẻ cha chỉ được kế thừa khi thẻ con không có quy tắc màu nào.',code=h)
h='''<style>
  .tin { color: green; }
  .canhbao { color: red; }
</style>
<p class="canhbao tin">Lịch thi đã thay đổi</p>'''
C(h,'p',{'color':'rgb(255, 0, 0)'})
M(W,'css-uutien',3,'Dòng chữ "Lịch thi đã thay đổi" có màu gì khi hiển thị?','Đỏ, vì .canhbao được viết sau trong phần CSS','hai bộ chọn lớp có trọng số bằng nhau nên quy tắc viết sau được áp dụng.',[('Xanh lá, vì tin đứng sau trong thuộc tính class','thứ tự tên lớp trong thuộc tính class không ảnh hưởng đến kết quả.'),('Xanh lá, vì .tin được viết trước trong phần CSS','khi trọng số bằng nhau, quy tắc viết SAU mới được áp dụng.'),('Đen, vì hai quy tắc mâu thuẫn nên đều bị bỏ qua','trình duyệt luôn chọn một quy tắc, không bỏ cả hai.')],'Khi hai quy tắc có trọng số bằng nhau, hãy nhìn thứ tự trong CSS, không nhìn thứ tự trong class="…".',code=h)
h='''<style>
  .alert { color: orange; font-weight: bold; }
  #main { color: black; margin: 20px; }
</style>
<p class="alert" id="main">Hạn cuối: 30/09/2026</p>'''
C(h,'p',{'color':'rgb(0, 0, 0)','font-weight':'700'})
M(W,'css-uutien',3,'Dòng chữ "Hạn cuối: 30/09/2026" được hiển thị như thế nào?','Chữ màu đen, in đậm','#main thắng ở thuộc tính color; font-weight chỉ có trong .alert nên vẫn được áp dụng.',[('Chữ màu cam, in đậm','bộ chọn id có trọng số cao hơn bộ chọn lớp nên màu cam bị thay.'),('Chữ màu đen, không in đậm','quy tắc thắng chỉ thay thuộc tính bị TRÙNG, không xoá thuộc tính khác.'),('Chữ màu cam, không in đậm','sai cả hai thuộc tính.')],'Các quy tắc được gộp theo từng thuộc tính: thuộc tính nào trùng thì so trọng số, thuộc tính không trùng thì giữ lại.',code=h)
h='''<style>
  body { color: navy; }
  .hop { color: green; }
</style>
<p>Câu lạc bộ</p>
<div class="hop">Tin học <b>Đà Nẵng</b></div>'''
C(h,'b',{'color':'rgb(0, 128, 0)'})
M(W,'css-ke-thua',2,'Chữ "Đà Nẵng" có màu gì khi hiển thị?','Xanh lá (green)','thẻ b không có quy tắc màu riêng nên kế thừa từ thẻ cha gần nhất là div.hop.',[('Xanh đậm (navy)','thẻ cha gần hơn (div.hop) đã đặt màu khác.'),('Đen','đen chỉ dùng khi không có thẻ cha nào đặt màu.'),('Đỏ','không có quy tắc nào đặt màu đỏ.')],'color là thuộc tính được kế thừa: phần tử con lấy màu của phần tử cha gần nhất có đặt màu.',code=h)
M(W,'css-pseudo',2,'Muốn các liên kết trong trang bình thường KHÔNG gạch chân, chỉ gạch chân khi di chuột lên, cần viết CSS như thế nào?','a { text-decoration: none; }\na:hover { text-decoration: underline; }','quy tắc a bỏ gạch chân mặc định, a:hover thêm gạch chân khi di chuột.',[('a { text-decoration: none; }\na:visited { text-decoration: underline; }','a:visited áp dụng cho liên kết đã được truy cập.'),('a:hover { text-decoration: none; }\na { text-decoration: underline; }','ngược lại: bình thường có gạch chân, di chuột thì mất.'),('a { text-decoration: none; }\na:active { text-decoration: underline; }','a:active chỉ áp dụng trong lúc đang nhấn chuột.')],'Bốn trạng thái của liên kết: :link (chưa thăm), :visited (đã thăm), :hover (di chuột), :active (đang nhấn).',co=True,mono=True)
M(W,'html-bang',3,'Bảng danh sách mua sắm có 4 cột: STT, Tên hàng, Số lượng, Thành tiền. Hàng cuối cần chữ "Tổng cộng" chiếm 3 cột đầu, cột cuối ghi số tiền. Đoạn mã nào sau đây đúng?','<tr><td colspan="3">Tổng cộng</td><td>250000</td></tr>','ô thứ nhất chiếm 3 cột, ô thứ hai chiếm cột còn lại: đủ 4 cột.',[('<tr><td rowspan="3">Tổng cộng</td><td>250000</td></tr>','rowspan gộp theo chiều dọc (các hàng), không phải các cột.'),('<tr><td colspan="4">Tổng cộng</td><td>250000</td></tr>','ô đầu đã chiếm hết 4 cột nên số tiền bị đẩy ra cột thứ 5.'),('<tr><td colspan="3">Tổng cộng</td><td></td><td></td><td>250000</td></tr>','ô gộp đã chiếm chỗ của 2 cột sau, thêm ô trống làm hàng dài 6 cột.')],'Tổng số cột của một hàng = tổng các giá trị colspan của các ô trong hàng đó.',co=True,mono=True)
M(W,'html-bieumau',2,'Biểu mẫu đăng kí câu lạc bộ cần thu thập: họ tên; giới tính (chọn một); các môn yêu thích (chọn nhiều); lời giới thiệu bản thân (nhiều dòng). Các điều khiển phù hợp lần lượt là:','text; radio; checkbox; textarea','mỗi loại dữ liệu dùng đúng điều khiển: một dòng, chọn một, chọn nhiều, nhiều dòng.',[('text; checkbox; radio; textarea','đảo vai trò: radio chỉ chọn một, checkbox chọn nhiều.'),('textarea; radio; checkbox; text','ô text chỉ nhập được một dòng, không hợp với lời giới thiệu.'),('text; radio; radio; text','radio không cho chọn nhiều môn, text không nhập được nhiều dòng.')],'Chọn một → radio hoặc select; chọn nhiều → checkbox; văn bản dài → textarea.')
M(W,'html-bieumau',3,'Sau khi nhấn nút gửi của một biểu mẫu, ô địa chỉ của trình duyệt hiện: timkiem.php?tukhoa=python&lop=12. Kết luận nào sau đây đúng?','Biểu mẫu dùng method="get" và có hai điều khiển với name là tukhoa, lop','dữ liệu gửi bằng get xuất hiện sau dấu ? dưới dạng name=giá trị, nối bằng dấu &.',[('Biểu mẫu dùng method="post" và có hai điều khiển với name là tukhoa, lop','với post, dữ liệu không hiện trong ô địa chỉ.'),('Biểu mẫu dùng method="get" và có hai điều khiển với id là python, 12','python và 12 là giá trị người dùng nhập; dữ liệu gửi đi dùng name, không dùng id.'),('Biểu mẫu dùng method="post" và gửi dữ liệu tới trang python.php','địa chỉ xử lí là timkiem.php.')],'Đề Đà Nẵng 2026 hỏi đúng ý này: với method="post" thì dữ liệu KHÔNG xuất hiện trên ô địa chỉ. Mật khẩu, thông tin cá nhân không nên gửi bằng get.')
M(W,'html-bieumau',2,'Danh sách chọn lớp có ba mục 10, 11, 12. Muốn mục 12 được chọn sẵn khi trang vừa tải, cần viết mục này như thế nào?','<option selected>12</option>','thuộc tính selected làm cho mục đó được chọn sẵn.',[('<option checked>12</option>','checked dùng cho radio và checkbox.'),('<option disabled>12</option>','disabled làm cho mục không thể chọn được.'),('<select selected>12</select>','selected phải đặt ở thẻ option, không đặt ở select.')],'selected dùng cho option; checked dùng cho radio, checkbox; disabled là vô hiệu hoá.',co=True,mono=True)
M(W,'html-bieumau',2,'Phương án nào sau đây là SAI khi nói về các điều khiển trên biểu mẫu?','Phần tử <input type="checkbox"> chỉ cho phép chọn đúng một mục','checkbox cho phép chọn nhiều mục; chọn đúng một mục là radio.',[('Phần tử <input type="password"> che các kí tự người dùng nhập vào','phát biểu đúng.'),('Phần tử <select> kết hợp với <option> tạo ra danh sách chọn thả xuống','phát biểu đúng.'),('Phần tử <input type="submit"> tạo nút gửi dữ liệu của biểu mẫu','phát biểu đúng.')],'Với câu hỏi "phương án SAI", hãy xét từng phương án là đúng hay sai trước, rồi mới chọn.',neg=True)
M(W,'html-lienket',2,'Muốn khi nháy vào dòng chữ "Liên hệ CLB" thì mở phần mềm thư điện tử để soạn thư gửi tới clb@truong.edu.vn, đoạn mã nào sau đây đúng?','<a href="mailto:clb@truong.edu.vn">Liên hệ CLB</a>','giao thức mailto: yêu cầu trình duyệt mở chương trình thư với địa chỉ người nhận.',[('<a href="clb@truong.edu.vn">Liên hệ CLB</a>','thiếu mailto: nên trình duyệt hiểu là tên một tệp.'),('<a src="mailto:clb@truong.edu.vn">Liên hệ CLB</a>','thẻ a dùng thuộc tính href, không dùng src.'),('<a href="http://clb@truong.edu.vn">Liên hệ CLB</a>','http:// mở một trang web, không soạn thư.')],'href có thể là đường dẫn trang web, tệp, vị trí trong trang (#id) hoặc địa chỉ thư (mailto:).',co=True,mono=True)
M(W,'html-lienket',3,'Một website có cấu trúc như sau. Trong tệp lienhe.html, đường dẫn nào sau đây hiển thị được ảnh logo.png?','<img src="../images/logo.png" alt="Logo">','từ thư mục pages, ../ đi lên thư mục website rồi vào images.',[('<img src="images/logo.png" alt="Logo">','trình duyệt sẽ tìm thư mục images BÊN TRONG thư mục pages.'),('<img src="logo.png" alt="Logo">','trình duyệt sẽ tìm ảnh ngay trong thư mục pages.'),('<img src="pages/images/logo.png" alt="Logo">','không có thư mục images bên trong pages.')],'Đường dẫn tương đối tính từ vị trí của tệp HTML đang mở; ../ là đi lên một cấp thư mục.',code='''website/
  index.html
  images/
    logo.png
  pages/
    lienhe.html''',co=False,mono=True)
M(W,'css-nhung',2,'Tệp index.html và thư mục css nằm cùng cấp, tệp style.css nằm trong thư mục css. Trang index.html có dòng <link rel="stylesheet" href="style.css"> nhưng không nhận được định dạng. Cách sửa nào đúng?','Sửa thành href="css/style.css"','tệp nằm trong thư mục css nên đường dẫn phải có tên thư mục.',[('Sửa rel="stylesheet" thành rel="css"','rel phải là stylesheet; vấn đề nằm ở đường dẫn.'),('Chuyển thẻ link xuống cuối phần body','vị trí của thẻ không làm trình duyệt tìm được tệp sai đường dẫn.'),('Sửa href="style.css" thành src="style.css"','thẻ link dùng thuộc tính href.')],'Khi CSS "không ăn", hãy kiểm tra đường dẫn tới tệp trước tiên.')
M(W,'html-media',2,'Trang giới thiệu lễ hội pháo hoa cần phát video phaohoa.mp4, có thanh điều khiển và tự phát lại khi hết. Đoạn mã nào sau đây đúng?','<video src="phaohoa.mp4" controls loop></video>','controls hiện thanh điều khiển, loop phát lặp lại.',[('<video src="phaohoa.mp4" autoplay muted></video>','tự động phát và tắt tiếng, không có thanh điều khiển và không lặp.'),('<img src="phaohoa.mp4" controls loop>','thẻ img dùng để hiển thị ảnh.'),('<audio src="phaohoa.mp4" controls loop></audio>','thẻ audio chỉ phát âm thanh, không hiển thị hình.')],'Nhớ nghĩa các thuộc tính: controls (thanh điều khiển), loop (lặp), autoplay (tự phát), muted (tắt tiếng).',co=True,mono=True)
M(W,'html-cautruc',2,'Đoạn mã nào sau đây viết SAI quy tắc lồng các thẻ HTML?','<p>Học <b>Tin học</p></b>','thẻ b mở sau thì phải đóng trước: </b> rồi mới </p>.',[('<p>Học <b>Tin học</b></p>','đúng: thẻ b nằm trọn trong thẻ p.'),('<ul><li><b>Tin học</b></li></ul>','đúng: b trong li, li trong ul.'),('<div><p>Học</p><p>Tin học</p></div>','đúng: hai thẻ p đặt cạnh nhau trong div.')],'Quy tắc: thẻ mở sau đóng trước, giống như các cặp ngoặc.',neg=True,co=True,mono=True)
M(W,'html-cautruc',1,'Cách viết chú thích (ghi chú không hiển thị) trong tệp HTML và trong tệp CSS lần lượt là:','<!-- ghi chú --> và /* ghi chú */','đây là cú pháp chú thích của HTML và CSS.',[('/* ghi chú */ và <!-- ghi chú -->','đảo ngược hai ngôn ngữ.'),('# ghi chú và # ghi chú','dấu # là chú thích của Python.'),('<!-- ghi chú --> và # ghi chú','trong CSS, # dùng để chọn phần tử theo id.')],'Mỗi ngôn ngữ có cách viết chú thích riêng: HTML <!-- -->, CSS /* */, Python #.',mono=True)
h='''<ol>
  <li>Toán
    <ul><li>Đại số</li><li>Hình học</li></ul>
  </li>
  <li>Tin học</li>
</ol>'''
M(W,'html-bang',2,'Khi hiển thị đoạn mã, mục "Tin học" được đánh số thứ tự nào?','2','Tin học là thẻ li thứ hai của danh sách ol; hai mục con thuộc danh sách ul nên không tính.',[('4','các mục của ul là danh sách con, không được đánh số cùng ol.'),('3','chỉ đếm các thẻ li là con trực tiếp của ol.'),('Không có số, chỉ có dấu chấm tròn','dấu chấm tròn là của danh sách ul.')],'Danh sách lồng nhau: mỗi danh sách tự đánh số các mục là con trực tiếp của nó.',code=h)
h='<style>img { max-width: 100%; height: auto; }</style>'
M(W,'css',3,'Một ảnh rộng 1200px bị tràn ra ngoài màn hình khi xem trang trên điện thoại. Quy tắc CSS nào sau đây khắc phục mà ảnh không bị méo?','img { max-width: 100%; height: auto; }','ảnh không rộng hơn khung chứa và chiều cao tự thay đổi theo đúng tỉ lệ.',[('img { width: 1200px; height: 300px; }','ảnh vẫn rộng 1200px nên vẫn tràn, lại dễ bị méo.'),('img { max-width: 100%; height: 800px; }','chiều cao cố định trong khi chiều rộng bị thu lại nên ảnh bị méo.'),('img { display: none; }','ảnh biến mất hoàn toàn.')],'Dùng đơn vị % để kích thước thay đổi theo màn hình; height: auto giữ đúng tỉ lệ ảnh.',co=True,mono=True)
M(W,'website',1,'Nhóm của Bình chuẩn bị xây dựng website giới thiệu ẩm thực Đà Nẵng cho khách du lịch. Việc nên làm ĐẦU TIÊN là gì?','Xác định mục đích và đối tượng người xem','từ đó mới quyết định được cấu trúc, giao diện và công cụ phù hợp.',[('Chọn màu sắc, phông chữ và ảnh nền cho trang chủ','đây là bước thiết kế giao diện, làm sau khi biết đối tượng và nội dung.'),('Xuất bản website để lấy địa chỉ trang','xuất bản là bước cuối, sau khi đã kiểm tra.'),('Kiểm tra trang trên nhiều loại thiết bị','chỉ kiểm tra được khi đã làm xong trang.')],'Thứ tự: xác định mục đích, đối tượng → thiết kế cấu trúc, giao diện → chuẩn bị tư liệu → tạo trang → kiểm tra → xuất bản.')
M(W,'website',2,'Website của trường có 40 bài viết thuộc 5 chuyên mục. Cách tổ chức nào sau đây giúp người xem tìm bài thuận tiện nhất?','Thanh điều hướng có 5 chuyên mục, mỗi mục dẫn tới danh sách bài','người xem đi từ chuyên mục đến bài cần tìm chỉ với hai lần nháy.',[('Thanh điều hướng có liên kết của cả 40 bài và xuất hiện ở mọi trang','thanh điều hướng quá dài, khó tìm.'),('Đưa toàn bộ 40 bài vào trang chủ, không cần liên kết','trang quá dài, tải chậm và khó tìm.'),('Chỉ đặt liên kết tới bài mới nhất ở chân trang','các bài còn lại rất khó truy cập.')],'Thanh điều hướng nên ngắn gọn, nhất quán ở mọi trang và phản ánh cấu trúc nội dung.')
M(W,'website',3,'Nhóm của Hoa đã xuất bản website bằng phần mềm tạo trang web (Google Sites). Hôm sau, Hoa sửa lịch hoạt động trong phần chỉnh sửa, nhưng người xem vẫn thấy lịch cũ. Nguyên nhân hợp lí nhất là gì?','Hoa chưa xuất bản lại sau khi chỉnh sửa','bản đang chỉnh sửa và bản đã xuất bản là hai bản khác nhau; phải xuất bản lại để cập nhật.',[('Người xem không có tài khoản để chỉnh sửa trang','người xem không cần quyền chỉnh sửa để thấy nội dung mới.'),('Trang web đã xuất bản thì không thể thay đổi nội dung','vẫn sửa và xuất bản lại được nhiều lần.'),('Lịch hoạt động phải viết bằng mã HTML mới hiển thị','phần mềm tạo trang web không bắt buộc viết mã.')],'Quy trình cập nhật: chỉnh sửa → xem trước → xuất bản lại.')
M(W,'website',2,'Trên website tạo bằng Google Sites, nhóm em muốn nhận đăng kí tham gia và tự động có bảng danh sách để thống kê. Cách nào sau đây phù hợp nhất?','Nhúng biểu mẫu Google Forms, câu trả lời lưu vào trang tính','biểu mẫu thu thập dữ liệu có cấu trúc, kết quả tự động đưa vào bảng tính.',[('Chèn một ảnh chụp mẫu đăng kí để người xem điền','ảnh không nhập dữ liệu được.'),('Ghi số điện thoại để người xem gọi đến đăng kí','phải ghi chép thủ công, dễ sai sót.'),('Cho mọi người quyền chỉnh sửa trang để tự ghi tên vào danh sách','ai cũng có thể sửa hoặc xoá nội dung của trang.')],'Thu thập thông tin có cấu trúc thì dùng biểu mẫu.')
M(W,'website',2,'Trang web của lớp dùng chữ màu vàng nhạt trên nền trắng nên rất khó đọc. Nguyên tắc thiết kế nào đã bị vi phạm?','Tương phản: màu chữ phải khác biệt rõ với màu nền','vàng nhạt và trắng có độ sáng gần nhau nên mắt khó phân biệt.',[('Căn chỉnh: các khối phải thẳng hàng với nhau','vấn đề ở đây là màu sắc, không phải vị trí.'),('Lặp lại: các trang phải có bố cục giống nhau','không liên quan đến độ dễ đọc của chữ.'),('Gần gũi: nội dung liên quan phải đặt gần nhau','không liên quan đến màu chữ và màu nền.')],'Chữ đậm trên nền sáng hoặc chữ sáng trên nền đậm giúp dễ đọc trên mọi thiết bị.')
# ---- ĐÚNG / SAI ----
h='''<html>
<head>
  <style>
    h2 { color: teal; text-align: center; }
    .ghichu { color: gray; }
    #han { color: red; }
    .gui { background-color: teal; color: white; }
  </style>
</head>
<body>
  <h2>ĐĂNG KÍ MƯỢN SÁCH</h2>
  <p class="ghichu" id="han">Hạn trả: 14 ngày</p>
  <form action="muon.php" method="post">
    Họ tên: <input type="text" name="hoten" required> <br>
    Mã sách: <input type="text" name="masach"> <br>
    Hình thức:
    <input type="radio" name="ht" value="nha"> Mang về nhà
    <input type="radio" name="ht" value="cho"> Đọc tại chỗ <br>
    <input type="submit" value="Gửi" class="gui">
  </form>
</body>
</html>'''
C(h,'#han',{'color':'rgb(255, 0, 0)'})
T(W,'html-bieumau',3,'Nhóm của Minh thiết kế trang web đăng kí mượn sách với đoạn mã sau. Xét các phát biểu:',[
 ('Dòng chữ "Hạn trả: 14 ngày" hiển thị màu xám.',0,'Thẻ p có cả class và id; bộ chọn #han có trọng số cao hơn .ghichu nên chữ màu đỏ.'),
 ('Người dùng không thể chọn đồng thời "Mang về nhà" và "Đọc tại chỗ".',1,'Hai nút radio có cùng name="ht" nên thuộc một nhóm, chỉ chọn được một.'),
 ('Khi để trống ô họ tên và nhấn Gửi, dữ liệu vẫn được gửi đến muon.php.',0,'Thuộc tính required khiến trình duyệt yêu cầu nhập trước khi gửi.'),
 ('Dữ liệu người dùng nhập không xuất hiện trong ô địa chỉ của trình duyệt sau khi gửi.',1,'Biểu mẫu dùng method="post".')],code=h)
h='''<h1 id="dau">CLB Tin học</h1>
<ul>
  <li><a href="#lich">Lịch sinh hoạt</a></li>
  <li><a href="anh.html" target="_blank">Thư viện ảnh</a></li>
  <li><a href="https://moet.gov.vn">Bộ GD&amp;ĐT</a></li>
</ul>
<h2 id="lich">Lịch sinh hoạt</h2>
<table border="1">
  <tr><th>Thứ</th><th>Buổi</th><th>Nội dung</th></tr>
  <tr><td rowspan="2">Bảy</td><td>Sáng</td><td>Python</td></tr>
  <tr><td>Chiều</td><td>Thiết kế web</td></tr>
</table>'''
T(W,'html-lienket',2,'Cho phần nội dung của trang web câu lạc bộ. Xét các phát biểu:',[
 ('Nháy vào "Lịch sinh hoạt" trong danh sách sẽ chuyển đến phần có id="lich" ngay trong trang hiện tại.',1,'href="#lich" là liên kết đến vị trí trong cùng trang.'),
 ('Nháy vào "Thư viện ảnh" sẽ mở trang anh.html thay thế trang hiện tại trong cùng thẻ.',0,'target="_blank" mở trang trong thẻ (tab) mới.'),
 ('Liên kết tới Bộ GD&ĐT dùng đường dẫn tuyệt đối.',1,'Đường dẫn có đủ giao thức và tên miền là đường dẫn tuyệt đối.'),
 ('Hàng cuối của bảng bị thiếu một ô nên bảng hiển thị sai.',0,'Ô "Bảy" có rowspan="2" đã chiếm cột đầu của hàng cuối, nên chỉ cần 2 thẻ td.')],code=h)
h='''<style>
  body { color: black; }
  .the { color: blue; border: 1px solid; }
  .the p { color: green; }
  p.nho { font-size: 12px; color: purple; }
</style>
<div class="the">
  Giới thiệu
  <p>Đoạn một</p>
  <p class="nho">Đoạn hai</p>
</div>
<p>Đoạn ba</p>'''
C(h,'.nho',{'color':'rgb(128, 0, 128)'});C(h,'.the > p',{'color':'rgb(0, 128, 0)'});C(h,'.the + p',{'color':'rgb(0, 0, 0)'})
T(W,'css-uutien',3,'Cho đoạn mã HTML/CSS. Xét các phát biểu về cách hiển thị:',[
 ('"Đoạn một" có màu xanh dương vì nằm trong div.the.',0,'Có quy tắc .the p áp dụng trực tiếp nên chữ màu xanh lá, không kế thừa màu của div.'),
 ('"Đoạn hai" có màu xanh lá vì .the p có trọng số lớn hơn p.nho.',0,'.the p và p.nho cùng trọng số 11; p.nho viết sau nên chữ màu tím.'),
 ('"Đoạn ba" có màu xanh dương.',0,'Đoạn ba nằm ngoài div.the nên kế thừa màu đen từ body.'),
 ('Chữ "Giới thiệu" có màu xanh dương.',1,'Chữ nằm trực tiếp trong div.the nên nhận color: blue.')],code=h)
T(W,'website',2,'Lớp 12A1 dùng phần mềm tạo trang web để làm website kỉ yếu. Xét các phát biểu:',[
 ('Người không biết HTML và CSS vẫn có thể tạo trang nhờ thao tác kéo thả và các mẫu có sẵn.',1,'Đây là lợi ích chính của phần mềm tạo trang web.'),
 ('Để logo lớp xuất hiện thống nhất ở mọi trang, nên đặt logo ở phần đầu trang.',1,'Phần đầu trang (header) được dùng chung hoặc lặp lại ở mọi trang.'),
 ('Chỉ cần xem thử trên máy tính của người thiết kế là đủ trước khi xuất bản.',0,'Cần kiểm tra trên nhiều loại thiết bị và kích thước màn hình.'),
 ('Trước khi đăng ảnh của các bạn trong lớp lên website, cần được các bạn đồng ý.',1,'Hình ảnh cá nhân chỉ được đăng công khai khi người trong ảnh đồng ý.')])

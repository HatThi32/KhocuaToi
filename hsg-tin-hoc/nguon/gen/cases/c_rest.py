from lib import *
D2=DDL+"insert into KhachHang values(5,'Em',NULL);insert into DonHang values(6,2,1,NULL,'2026-03-05');"
# ===== c1 =====
put('c1',0,
 txt('CSDL, hệ QTCSDL và ứng dụng: ba khái niệm hay bị nhầm',['Dùng ví dụ thư viện trường.'],
  code='CSDL         : dữ liệu về sách, bạn đọc, phiếu mượn (được lưu có cấu trúc)\nHệ QTCSDL    : phần mềm (MySQL, SQL Server, SQLite, Access…) tạo và quản lí CSDL\nChương trình ứng dụng: phần mềm quản lí thư viện mà thủ thư dùng hằng ngày',lang='text',
  steps=['CSDL là dữ liệu, không phải phần mềm.','Hệ QTCSDL là phần mềm để tạo, cập nhật, truy vấn, bảo vệ CSDL.','Người dùng cuối thường làm việc qua chương trình ứng dụng, không viết SQL trực tiếp.'],err='Gọi MySQL là "cơ sở dữ liệu". MySQL là hệ quản trị.'),
 txt('Vì sao tệp Excel rời rạc dễ gây lỗi?',['Ví dụ: mỗi lớp một tệp Excel danh sách mượn sách.'],
  code='Tệp 12A: "Tin học 12 - Nhà XB GD"\nTệp 12B: "Tin hoc 12 - NXB Giáo dục"   (viết khác)\nTệp 12C: sửa giá sách nhưng 12A, 12B chưa sửa',lang='text',
  steps=['Dư thừa: cùng một sách ghi lặp lại ở nhiều nơi.','Mâu thuẫn: các bản ghi không còn giống nhau.','Khó tìm kiếm, thống kê toàn trường.','Trong CSDL, mỗi sách chỉ ghi một lần, nơi khác chỉ tham chiếu bằng mã sách.']),
 txt('Bảng, bản ghi, trường: đọc một bảng',['Mỗi bảng gồm các cột (trường/thuộc tính) và các dòng (bản ghi).'],
  code='SanPham\n MaSP | TenSP | Gia\n   1  | Bút   | 5000     <- một bản ghi (dòng)\n   2  | Vở    | 12000\n   ^ trường (cột) MaSP',lang='text',steps=['Bảng SanPham có 3 trường: MaSP, TenSP, Gia.','Số bản ghi bằng số dòng dữ liệu (không tính dòng tên cột).']))
put('c1',1,
 txt('Ba chức năng của hệ QTCSDL và ví dụ lệnh',['Mỗi chức năng ứng với một nhóm lệnh SQL.'],
  code='Định nghĩa dữ liệu : CREATE TABLE SanPham(...)\nThao tác dữ liệu   : INSERT, UPDATE, DELETE, SELECT\nKiểm soát          : GRANT, REVOKE (phân quyền)',lang='sql',err='Xếp SELECT vào nhóm định nghĩa dữ liệu.'),
 txt('Lợi ích của CSDL so với tệp rời rạc',['Gắn mỗi lợi ích với một tình huống cụ thể.'],
  steps=['Giảm dư thừa và mâu thuẫn: mỗi dữ liệu ghi một nơi.','Dùng chung nhiều người cùng lúc.','Nhất quán nhờ ràng buộc (điểm phải từ 0 đến 10).','Bảo mật nhờ phân quyền (kế toán chỉ xem).','Khôi phục nhờ sao lưu khi có sự cố.']))
# ===== c2 =====
put('c2',0,
 sql('Xem bảng KhachHang: MaKH là khoá chính','SELECT * FROM KhachHang',p=['Khoá chính MaKH: mỗi giá trị chỉ xuất hiện một lần, không rỗng.'],steps=['Nhìn cột MaKH: 1, 2, 3, 4 không trùng và không NULL.','Cột ThanhPho có thể trùng (Hà Nội xuất hiện hai lần) nên không làm khoá chính.']),
 sql('Xem bảng DonHang: MaKH và MaSP là khoá ngoài','SELECT * FROM DonHang',steps=['Cột MaKH trong DonHang tham chiếu KhachHang.MaKH: chỉ được dùng mã khách đã tồn tại.','Cột MaSP tham chiếu SanPham.MaSP.','Một bảng chỉ có một khoá chính (MaDH) nhưng có thể có nhiều khoá ngoài.'],why='Khoá ngoài đảm bảo toàn vẹn tham chiếu: không thể có đơn hàng của khách không tồn tại.'),
 txt('Chọn khoá chính cho bảng mới',['Đề: bảng HocSinh(SoCCCD, Ho, Ten, Lop). Cột nào làm khoá chính?'],
  steps=['Ho, Ten, Lop có thể trùng nên không phân biệt được.','Số CCCD (hoặc mã học sinh) duy nhất cho từng người, không rỗng → chọn làm khoá chính.','Nếu không có cột nào duy nhất, dùng khoá phức hợp (nhiều cột) hoặc thêm cột mã tự tăng.']),
 sql('Thử vi phạm khoá chính và khoá ngoài','INSERT INTO KhachHang VALUES(1, \'Trùng\', \'Huế\')',p=['Câu lệnh này đúng cú pháp nhưng sẽ BÁO LỖI khi chạy vì MaKH = 1 đã tồn tại (vi phạm khoá chính).'],steps=['Tương tự INSERT INTO DonHang VALUES(9, 99, 1, 1, ...) bị từ chối vì khách 99 không có (vi phạm khoá ngoài).'],err='Thêm bản ghi có khoá chính trùng.') if False else
 txt('Khi nào lệnh thêm dữ liệu bị từ chối?',['Cho KhachHang đã có MaKH = 1.'],
  code="INSERT INTO KhachHang VALUES(1, 'Trùng', 'Huế');   -- lỗi: trùng khoá chính\nINSERT INTO KhachHang VALUES(NULL, 'X', 'Huế');       -- lỗi: khoá chính không được rỗng\nINSERT INTO DonHang VALUES(9, 99, 1, 1, '2026-04-01');  -- lỗi: khách 99 không tồn tại (khoá ngoài)",lang='sql',
  why='Ba lỗi này là kiểm tra ràng buộc toàn vẹn của hệ QTCSDL.'))
put('c2',1,
 txt('Chọn kiểu dữ liệu cho từng cột',['Quy tắc: chọn kiểu nhỏ nhất đủ dùng và đúng ý nghĩa.'],
  code='Tuổi              → INTEGER\nĐiểm trung bình   → REAL (hoặc DECIMAL)\nHọ tên            → VARCHAR / TEXT\nNgày sinh         → DATE\nSố điện thoại 0912… → TEXT (số 0 đầu sẽ mất nếu lưu INTEGER)\nMã lớp 12A1       → TEXT',lang='text',err='Lưu số điện thoại bằng INTEGER nên mất số 0 ở đầu.'),
 sql('Kiểu dữ liệu ảnh hưởng đến phép so sánh','SELECT TenSP, Gia, Gia * 2 AS gap_doi FROM SanPham WHERE Gia > 6000',steps=['Gia là INTEGER nên so sánh và nhân được.','Nếu Gia lưu dạng văn bản, so sánh "12000" > "6000" theo thứ tự chữ cái sẽ cho kết quả sai.']))
# ===== c3 =====
put('c3',0,
 sql('Câu truy vấn đủ các mệnh đề','SELECT ThanhPho, COUNT(*) AS so_khach FROM KhachHang WHERE MaKH > 1 GROUP BY ThanhPho HAVING COUNT(*) >= 1 ORDER BY so_khach DESC',
  steps=['FROM: lấy bảng KhachHang (4 dòng).','WHERE MaKH > 1: loại khách 1 → còn 3 dòng.','GROUP BY ThanhPho: gom theo thành phố.','HAVING: lọc nhóm.','SELECT: tính cột kết quả.','ORDER BY: sắp xếp, được dùng alias so_khach.'],why='Thứ tự thực hiện: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY. Vì vậy ORDER BY dùng được alias, còn WHERE thì không.'),
 txt('Vì sao WHERE không được dùng hàm tổng hợp?',['Ví dụ sai: SELECT MaKH FROM DonHang WHERE COUNT(*) >= 2'],
  steps=['WHERE chạy trước GROUP BY, lúc đó chưa có nhóm nên chưa có COUNT.','Đúng: dùng HAVING sau GROUP BY.'],err='Dùng HAVING thay WHERE để lọc từng dòng, hoặc ngược lại.',
  code='-- Đúng\nSELECT MaKH, COUNT(*) FROM DonHang GROUP BY MaKH HAVING COUNT(*) >= 2;',lang='sql'),
 sql('Lọc bằng WHERE: các toán tử','SELECT * FROM SanPham WHERE Gia BETWEEN 5000 AND 12000 AND TenSP LIKE \'V%\'',steps=['BETWEEN 5000 AND 12000 lấy cả hai đầu mút: Bút (5000) và Vở (12000).','LIKE "V%": tên bắt đầu bằng chữ V (% là chuỗi bất kì, kể cả rỗng).','Hai điều kiện nối bằng AND nên chỉ còn Vở.']),
 sql('ORDER BY nhiều cột và LIMIT','SELECT * FROM DonHang ORDER BY MaKH DESC, SoLuong ASC LIMIT 3',steps=['Sắp xếp MaKH giảm dần trước; cùng MaKH thì SoLuong tăng dần.','LIMIT 3 chỉ lấy 3 dòng đầu.']))
put('c3',1,
 sql('COUNT, SUM, AVG, MIN, MAX trên cùng bảng','SELECT COUNT(*), SUM(SoLuong), AVG(SoLuong), MIN(SoLuong), MAX(SoLuong) FROM DonHang',steps=['Có 5 đơn hàng; số lượng 10, 3, 1, 5, 2.','SUM = 21; AVG = 4.2.'],why='Hàm tổng hợp gom nhiều dòng thành MỘT giá trị.'),
 sql('COUNT(*) khác COUNT(cột) khi có NULL','SELECT COUNT(*), COUNT(SoLuong), COUNT(DISTINCT MaKH) FROM DonHang',p=['Bảng DonHang trong ví dụ này có thêm đơn số 6 với SoLuong là NULL (cùng khách 2).'],steps=['COUNT(*) đếm mọi dòng: 6.','COUNT(SoLuong) bỏ qua NULL: 5.','COUNT(DISTINCT MaKH) đếm khách khác nhau: 3 (khách 1, 2, 3).'],ddl=D2),
 sql('AVG bỏ qua NULL','SELECT AVG(SoLuong) FROM DonHang',p=['Cùng bảng có đơn SoLuong NULL.'],steps=['AVG chia cho số giá trị khác NULL (5), không phải 6 dòng.','(10+3+1+5+2)/5 = 4.2.'],ddl=D2,err='Tự cho rằng NULL tính như 0 nên chia cho 6.'),
 sql('Tính tổng tiền theo biểu thức','SELECT SUM(d.SoLuong * s.Gia) AS doanh_thu FROM DonHang d JOIN SanPham s ON d.MaSP = s.MaSP',steps=['Ghép DonHang với SanPham để lấy giá.','Với mỗi dòng: số lượng × giá, rồi SUM.','50 000 + 36 000 + 250 000 + 25 000 + 24 000 = 385 000.']))
put('c3',2,
 sql('GROUP BY: đếm đơn theo khách','SELECT MaKH, COUNT(*) AS so_don, SUM(SoLuong) AS tong_sl FROM DonHang GROUP BY MaKH',steps=['Gom các dòng cùng MaKH thành một nhóm.','Mỗi nhóm cho một dòng kết quả.','Khách 1 có 2 đơn, khách 3 có 2 đơn, khách 2 có 1 đơn.'],why='Cột trong SELECT hoặc nằm trong GROUP BY hoặc nằm trong hàm tổng hợp.'),
 sql('HAVING: lọc nhóm sau khi gom','SELECT MaKH, COUNT(*) AS so_don FROM DonHang GROUP BY MaKH HAVING COUNT(*) >= 2',steps=['Gom nhóm trước, rồi HAVING giữ nhóm có từ 2 đơn trở lên.','Chỉ còn khách 1 và khách 3.']),
 sql('Kết hợp WHERE và HAVING','SELECT MaKH, SUM(SoLuong) AS tong FROM DonHang WHERE SoLuong >= 2 GROUP BY MaKH HAVING SUM(SoLuong) > 5',steps=['WHERE lọc từng dòng trước: bỏ đơn có SoLuong = 1.','Sau đó gom và tính tổng từng khách.','HAVING giữ khách có tổng > 5: chỉ khách 1 (13) và khách 3 (7).']),
 txt('Lỗi thường gặp với GROUP BY',['Câu sai: SELECT MaKH, MaSP, COUNT(*) FROM DonHang GROUP BY MaKH.'],steps=['MaSP không có trong GROUP BY và cũng không nằm trong hàm tổng hợp.','Một nhóm (một MaKH) có thể có nhiều MaSP khác nhau nên không biết lấy giá trị nào.','Sửa: thêm MaSP vào GROUP BY hoặc bỏ MaSP khỏi SELECT.'],err='Quên GROUP BY khi dùng hàm tổng hợp cùng cột thường.'))
# ===== c4 =====
put('c4',0,
 sql('INNER JOIN: chỉ giữ cặp khớp','SELECT k.TenKH, d.MaDH, d.SoLuong FROM KhachHang k INNER JOIN DonHang d ON k.MaKH = d.MaKH ORDER BY k.MaKH, d.MaDH',steps=['Ghép mỗi dòng KhachHang với các dòng DonHang có cùng MaKH.','Khách Dũng chưa có đơn nên KHÔNG xuất hiện.','Số dòng = số cặp khớp = 5.']),
 sql('LEFT JOIN: giữ hết bảng trái','SELECT k.TenKH, d.MaDH, d.SoLuong FROM KhachHang k LEFT JOIN DonHang d ON k.MaKH = d.MaKH ORDER BY k.MaKH, d.MaDH',steps=['Giữ mọi khách hàng.','Dũng không có đơn nên MaDH và SoLuong là NULL (hiện trống).','Có 6 dòng: 5 cặp khớp + 1 dòng của Dũng.'],why='Muốn liệt kê "kể cả khách chưa mua" thì dùng LEFT JOIN.'),
 sql('Tìm khách chưa có đơn: LEFT JOIN rồi IS NULL','SELECT k.TenKH FROM KhachHang k LEFT JOIN DonHang d ON k.MaKH = d.MaKH WHERE d.MaDH IS NULL',steps=['LEFT JOIN cho dòng Dũng với d.MaDH NULL.','WHERE d.MaDH IS NULL giữ lại đúng những khách không có đơn.'],err='Viết = NULL thay vì IS NULL: so sánh bằng với NULL luôn không đúng.'),
 sql('JOIN ba bảng và nhóm','SELECT k.TenKH, SUM(d.SoLuong * s.Gia) AS tong_tien FROM KhachHang k JOIN DonHang d ON k.MaKH = d.MaKH JOIN SanPham s ON d.MaSP = s.MaSP GROUP BY k.TenKH ORDER BY tong_tien DESC',steps=['Nối KhachHang – DonHang – SanPham theo hai khoá ngoài.','Nhóm theo tên khách, cộng số lượng × giá.']))
put('c4',1,
 sql('Truy vấn con trả về một giá trị: so với trung bình','SELECT TenSP, Gia FROM SanPham WHERE Gia > (SELECT AVG(Gia) FROM SanPham)',steps=['Truy vấn trong ngoặc chạy trước: AVG(Gia) = (5000+12000+250000)/3 ≈ 89 000.','Truy vấn ngoài chọn sản phẩm có giá lớn hơn: chỉ Cặp.'],why='Một giá trị → dùng =, >, <.'),
 sql('Truy vấn con trả về nhiều giá trị: IN','SELECT TenKH FROM KhachHang WHERE MaKH IN (SELECT MaKH FROM DonHang WHERE SoLuong >= 5)',steps=['Truy vấn con trả về tập {1, 3}.','IN kiểm tra MaKH có thuộc tập đó: An và Chi.'],why='Nhiều giá trị → dùng IN.'),
 sql('NOT IN: khách chưa mua gì','SELECT TenKH FROM KhachHang WHERE MaKH NOT IN (SELECT MaKH FROM DonHang)',steps=['Tập MaKH có đơn: {1, 2, 3}.','Khách 4 (Dũng) không thuộc tập nên được chọn.'],err='NOT IN gặp NULL trong tập con thì kết quả rỗng; hãy lọc IS NOT NULL.'),
 sql('Truy vấn con so sánh với MAX','SELECT MaDH, SoLuong FROM DonHang WHERE SoLuong = (SELECT MAX(SoLuong) FROM DonHang)',steps=['MAX(SoLuong) = 10.','Chọn đơn có số lượng bằng 10.']))
# ===== c5 =====
put('c5',0,
 txt('Phân quyền theo vai trò (nguyên tắc tối thiểu)',['Mỗi người chỉ có đúng quyền cần để làm việc.'],
  code="GRANT SELECT ON DonHang TO ketoan;\nGRANT SELECT, INSERT ON DonHang TO banhang;\nREVOKE INSERT ON DonHang FROM banhang;   -- thu hồi quyền thêm",lang='sql',
  steps=['Kế toán chỉ cần xem → chỉ SELECT.','Bán hàng cần xem và lập đơn → SELECT, INSERT.','Nếu tài khoản bị lộ, thiệt hại chỉ trong phạm vi quyền được cấp.'],err='Cấp cho mọi người quyền quản trị cho tiện.'),
 txt('Các biện pháp bảo vệ CSDL và mỗi biện pháp chống rủi ro nào',['Ghép đôi để nhớ:'],
  steps=['Xác thực (mật khẩu, mã OTP): ngăn người lạ vào.','Phân quyền: hạn chế người trong hệ thống làm quá quyền.','Mã hoá: dữ liệu bị đánh cắp vẫn không đọc được.','Sao lưu định kì: khôi phục khi mất dữ liệu.','Nhật kí truy cập: biết ai làm gì, khi nào.'],why='Bốn câu hỏi thường gặp: "ngăn người lạ" = xác thực; "giới hạn thao tác" = phân quyền; "đọc được không" = mã hoá; "mất dữ liệu" = sao lưu.'),
 txt('Tình huống: nhân viên làm mất dữ liệu do xoá nhầm',['Biện pháp nào giúp khôi phục và biện pháp nào giúp ngăn ngừa?'],steps=['Khôi phục: sao lưu định kì rồi phục hồi bản gần nhất.','Ngăn ngừa: không cấp quyền DELETE cho vai trò không cần.','Điều tra: xem nhật kí để biết thao tác nào gây ra.']))
# ===== m1 =====
put('m1',0,
 txt('Phân loại mạng theo phạm vi: PAN, LAN, MAN, WAN',['Chú ý ví dụ cụ thể cho từng loại.'],
  code='PAN : vài mét  - điện thoại nối tai nghe Bluetooth\nLAN : toà nhà   - mạng phòng máy của trường\nMAN : thành phố - mạng cáp quang của một thành phố\nWAN : quốc gia, toàn cầu - Internet',lang='text',err='Cho rằng Internet là một LAN rất lớn. Internet là WAN gồm rất nhiều mạng LAN.'),
 txt('Phân biệt switch, router, modem, access point',['Hãy gắn từng thiết bị với một câu hỏi.'],
  steps=['Modem: chuyển tín hiệu để ra Internet (nối nhà với nhà cung cấp dịch vụ ISP).','Router: nối các mạng khác nhau và chọn đường đi cho gói tin; nhà em dùng router để nối LAN với Internet.','Switch: nối các máy trong cùng một mạng LAN, chuyển tiếp đúng cổng.','Access point (AP): phát Wi-Fi cho thiết bị không dây.','Cáp mạng, card mạng: đường truyền và cổng kết nối của máy.'],why='Tình huống: phòng máy 30 máy nối chung → switch; nối phòng máy ra Internet → router; phủ sóng không dây → access point.'),
 txt('Chọn thiết bị cho đề bài',['Đề: "Trường muốn nối 2 mạng LAN của hai toà nhà và cho cả hai ra Internet." Cần thiết bị nào?'],steps=['Nối hai mạng khác nhau → router.','Mỗi toà nhà dùng switch để nối các máy bên trong.','Ra Internet cần modem (hoặc router tích hợp modem) của ISP.']))
put('m1',1,
 txt('Ba cấu trúc mạng: sao, đường thẳng, vòng',['So sánh theo "một thành phần hỏng thì sao?".'],
  code='Hình sao   : mọi máy nối vào switch trung tâm\n             máy hỏng → chỉ máy đó mất mạng; switch hỏng → cả mạng ngừng\nĐường thẳng: mọi máy nối vào một trục chính (bus)\n             đứt trục chính → cả mạng ngừng\nHình vòng  : máy nối thành vòng kín, dữ liệu đi theo một chiều\n             một máy hỏng có thể làm đứt vòng',lang='text',
  why='Ngày nay LAN dùng cấu trúc hình sao vì dễ thêm bớt máy và dễ tìm lỗi.'),
 txt('Tình huống: một máy bị hỏng',['Hỏi: mạng hình sao khi switch hỏng thì sao?'],steps=['Mọi đường đi đều qua switch.','Switch hỏng → các máy không liên lạc được với nhau.','Đó là nhược điểm của hình sao: thiết bị trung tâm là điểm yếu duy nhất.']))
put('m1',2,
 txt('Vì sao mạng chia tầng?',['Ví dụ gửi thư: viết thư, bỏ vào phong bì, bưu điện vận chuyển.'],steps=['Mỗi tầng làm một việc và chỉ dùng dịch vụ của tầng kề.','Có thể thay một tầng mà không ảnh hưởng tầng khác (đổi từ cáp sang Wi-Fi mà trình duyệt vẫn chạy).'],why='Mô hình TCP/IP gồm: ứng dụng (HTTP, DNS) → giao vận (TCP, UDP) → Internet (IP) → truy cập mạng (Ethernet, Wi-Fi).'),
 txt('Đóng gói dữ liệu khi gửi đi',['Mỗi tầng thêm "phong bì" (tiêu đề) của mình.'],code='Dữ liệu HTTP\n+ tiêu đề TCP (cổng, số thứ tự)\n+ tiêu đề IP (địa chỉ nguồn, đích)\n+ tiêu đề Ethernet (địa chỉ vật lí)\n→ truyền lên đường dây',lang='text',steps=['Bên nhận mở từng phong bì theo thứ tự ngược lại.']))
# ===== m2 =====
put('m2',0,
 txt('Mỗi giao thức làm việc gì?',['Ghép đôi giao thức – nhiệm vụ.'],
  code='HTTP / HTTPS : truyền trang web (HTTPS mã hoá) — cổng 80 / 443\nDNS           : đổi tên miền ra địa chỉ IP\nSMTP          : GỬI thư điện tử\nPOP3 / IMAP   : NHẬN thư (IMAP giữ thư trên máy chủ)\nFTP           : truyền tệp\nTCP           : truyền tin cậy, đủ và đúng thứ tự\nUDP           : nhanh, không bảo đảm (video trực tiếp)\nIP            : định địa chỉ và chọn đường cho gói tin',lang='text'),
 txt('Gửi một email từ An tới Bình: giao thức nào xuất hiện?',['Theo thứ tự thực tế.'],steps=['An soạn thư rồi gửi: ứng dụng thư dùng SMTP để đưa thư lên máy chủ thư của An.','Máy chủ của An chuyển thư tới máy chủ của Bình bằng SMTP.','Bình mở ứng dụng thư: dùng IMAP hoặc POP3 để NHẬN thư từ máy chủ.'],err='Dùng SMTP để nhận thư.'),
 txt('Mở trang web: DNS, TCP/IP, HTTP phối hợp thế nào',['Đề thường hỏi giao thức nào đảm nhận bước nào.'],steps=['DNS: tên miền → IP.','TCP: thiết lập kết nối đáng tin cậy tới cổng 443.','HTTPS: yêu cầu và nhận trang web, có mã hoá.','IP: đưa các gói tin tới đúng máy.']),
 txt('TCP và UDP: chọn theo nhu cầu',['Một câu hỏi, hai lựa chọn.'],steps=['Tải tệp, gửi thư: cần đủ và đúng thứ tự → TCP.','Xem video trực tiếp, gọi thoại: chấp nhận mất vài gói để chạy mượt → UDP.']))
# ===== m3 =====
put('m3',0,
 py('Đổi địa chỉ IP sang nhị phân','ip = "192.168.1.10"\nprint(".".join(format(int(x), "08b") for x in ip.split(".")))',steps=['192 = 11000000, 168 = 10101000, 1 = 00000001, 10 = 00001010.','IPv4 gồm 32 bit chia thành 4 nhóm 8 bit.']),
 py('Mặt nạ /24 và /26: số máy dùng được','for p in (24, 26, 28):\n    bit_may = 32 - p\n    print("/%d: %d bit máy, %d địa chỉ, %d máy dùng được" % (p, bit_may, 2**bit_may, 2**bit_may - 2))',steps=['Số địa chỉ = 2 ^ (số bit máy).','Trừ 2: một địa chỉ mạng (toàn 0) và một địa chỉ quảng bá (toàn 1).'],err='Quên trừ 2 địa chỉ mạng và quảng bá.'),
 py('Hai máy có cùng mạng không?','import ipaddress\ndef cung_mang(a, b, p):\n    return ipaddress.ip_interface(a + "/" + str(p)).network == ipaddress.ip_interface(b + "/" + str(p)).network\nprint(cung_mang("192.168.1.10", "192.168.1.200", 24))\nprint(cung_mang("192.168.1.10", "192.168.1.200", 26))',steps=['/24: so 24 bit đầu: 192.168.1 giống nhau → cùng mạng.','/26: 26 bit đầu: máy 10 thuộc dải 0–63, máy 200 thuộc dải 192–255 → khác mạng.']),
 py('Chia mạng con: 192.168.1.0/24 thành 4 mạng','import ipaddress\nfor n in ipaddress.ip_network("192.168.1.0/24").subnets(new_prefix=26):\n    h = list(n.hosts())\n    print(n, h[0], h[-1], n.broadcast_address)',steps=['Mỗi dòng in: mạng, máy đầu, máy cuối, địa chỉ quảng bá.','Mượn thêm 2 bit từ phần máy: /24 → /26 → 4 mạng con.','Mỗi mạng 64 địa chỉ, 62 máy dùng được.']),
 txt('Địa chỉ riêng và địa chỉ công cộng',['Dải riêng dùng trong LAN, không định tuyến trên Internet.'],code='10.0.0.0   – 10.255.255.255\n172.16.0.0 – 172.31.255.255\n192.168.0.0 – 192.168.255.255',lang='text',why='Nhà em dùng 192.168.1.x (riêng); router có một địa chỉ công cộng do ISP cấp.'))
# ===== m4 =====
put('m4',0,
 txt('Chia sẻ thư mục theo quyền',['Nguyên tắc chỉ cấp quyền tối thiểu.'],code='Thư mục "BaiTap"\n  học sinh      : chỉ đọc\n  giáo viên     : đọc và ghi\n  khách         : không truy cập',lang='text',steps=['Người chỉ cần xem tài liệu: quyền chỉ đọc.','Người cần nộp hoặc sửa: đọc và ghi.'],err='Cấp "Everyone – đọc và ghi" cho tiện.'),
 txt('Chia sẻ máy in trong LAN',['Một máy in nối vào một máy hoặc vào mạng, nhiều máy cùng dùng.'],steps=['Giảm chi phí.','Cần phân quyền để người lạ không in được.']))
put('m4',1,
 txt('Mật khẩu mạnh và mật khẩu yếu',['So sánh hai mật khẩu.'],code='Yếu    : 12345678, tenban2008, matkhau\nMạnh hơn: dài ≥ 12 kí tự, có hoa, thường, số, kí hiệu, không có thông tin cá nhân\nTốt nhất: mỗi tài khoản một mật khẩu + xác thực hai lớp',lang='text',err='Dùng chung một mật khẩu cho nhiều tài khoản.'),
 txt('Nhận biết thư lừa đảo (phishing)',['Ví dụ một thư giả mạo ngân hàng.'],steps=['Địa chỉ người gửi lạ (ngan-hang-vn.top).','Yêu cầu gấp: "tài khoản sẽ bị khoá sau 24 giờ".','Có liên kết đưa tới trang giống thật nhưng tên miền khác.','Lỗi chính tả, yêu cầu nhập mật khẩu hoặc mã OTP.'],why='Đừng bấm liên kết; tự mở trang chính thức hoặc gọi tổng đài.'),
 txt('Các biện pháp bảo vệ và mối đe doạ tương ứng',['Ghép đôi.'],steps=['Virus, mã độc → phần mềm diệt virus, cập nhật hệ điều hành.','Truy cập trái phép từ ngoài vào → tường lửa.','Lừa đảo → cảnh giác, kiểm tra tên miền.','Mất dữ liệu → sao lưu.']))
# ===== a1 =====
put('a1',0,
 txt('AI khác chương trình tự động hoá thông thường ở đâu?',['So sánh hai ví dụ.'],steps=['Máy giặt hẹn giờ: làm đúng theo quy tắc lập trình sẵn, không tự cải thiện.','Hệ thống nhận diện giọng nói: học từ rất nhiều giọng, càng nhiều dữ liệu càng chính xác.','AI có khả năng học, suy luận, nhận biết, ra quyết định.'],err='Gọi mọi thiết bị thông minh là AI.'),
 txt('Ứng dụng AI theo lĩnh vực',['Cho mỗi lĩnh vực một ví dụ dễ nhớ.'],steps=['Y tế: hỗ trợ đọc ảnh X-quang.','Giáo dục: gợi ý bài học theo năng lực.','Giao thông: xe tự lái, dự báo ùn tắc.','Nông nghiệp: nhận biết bệnh lá cây qua ảnh.','Ngân hàng: phát hiện giao dịch gian lận.']),
 txt('Phân biệt AI hẹp và AI tổng quát',['Cả bài chỉ dùng khái niệm này ở mức nhận biết.'],steps=['AI hẹp: làm giỏi MỘT việc (dịch, nhận diện khuôn mặt) — là AI hiện nay.','AI tổng quát: làm được mọi việc trí tuệ như người, hiện chưa tồn tại.']))
put('a1',1,
 txt('AI tạo sinh làm được gì và rủi ro đi kèm',['Ví dụ: hỏi chatbot "Ai là người đầu tiên lên mặt trăng?".'],steps=['Tạo văn bản, hình ảnh, âm thanh mới từ mô hình đã học.','Rủi ro 1: trả lời sai nhưng rất tự tin ("ảo giác").','Rủi ro 2: thiên kiến vì dữ liệu huấn luyện lệch.','Rủi ro 3: deepfake — ảnh, giọng nói giả.','Rủi ro 4: lộ thông tin cá nhân nếu nhập vào; vi phạm bản quyền.'],why='Luôn kiểm tra thông tin quan trọng bằng nguồn tin cậy.'),
 txt('Dùng AI có trách nhiệm trong học tập',['Quy tắc thực hành.'],steps=['Không nhập thông tin cá nhân, mật khẩu.','Kiểm chứng thông tin trước khi dùng.','Ghi rõ khi dùng nội dung do AI tạo ra.','Dùng để hiểu bài, không nhờ làm thay.']))
# ===== a2 =====
put('a2',0,
 txt('Học có giám sát: dữ liệu có nhãn',['Ví dụ ảnh có nhãn "mèo"/"chó" và dữ liệu giá nhà.'],steps=['Phân loại: nhãn là loại (mèo, chó, thư rác / không).','Hồi quy: nhãn là số (giá nhà theo diện tích).','Mô hình học từ các cặp (đầu vào, nhãn đúng).'],err='Nhầm phân loại với hồi quy: nhãn là loại → phân loại; nhãn là số liên tục → hồi quy.'),
 txt('Học không giám sát: dữ liệu không có nhãn',['Ví dụ: cửa hàng có lịch sử mua hàng của khách nhưng không có nhóm khách nào được gán sẵn.'],steps=['Phân cụm (ví dụ k-means) tự gom khách có hành vi giống nhau.','Con người đặt tên nhóm sau khi xem kết quả.']),
 txt('Chọn kiểu học cho tình huống',['Gặp tình huống nào cũng hỏi: có nhãn không? nhãn là loại hay là số?'],code='Dự đoán điểm thi từ số giờ học → có nhãn, là số → hồi quy\nPhân loại thư rác            → có nhãn, là loại → phân loại\nGom khách hàng thành nhóm    → không nhãn → phân cụm',lang='text'))
put('a2',1,
 py('k-NN: dự đoán điểm mới bằng đa số k láng giềng','import math\ndata = [((1, 1), "đỏ"), ((1, 2), "đỏ"), ((2, 1), "đỏ"), ((5, 5), "xanh"), ((5, 6), "xanh"), ((6, 5), "xanh")]\np = (3, 3)\nk = 3\nds = sorted(data, key=lambda t: math.dist(p, t[0]))\nfor pt, nhan in ds[:k]:\n    print(pt, nhan, round(math.dist(p, pt), 2))\nfrom collections import Counter\nprint(Counter(n for _, n in ds[:k]).most_common(1)[0][0])',steps=['Tính khoảng cách từ điểm cần đoán tới mọi điểm đã biết.','Lấy k điểm gần nhất.','Chọn nhãn xuất hiện nhiều nhất trong k điểm đó (đa số).'],why='Chọn k lẻ để tránh hoà phiếu khi có hai nhãn.'),
 py('Đổi k có thể đổi kết quả','import math\nfrom collections import Counter\ndata = [((1, 1), "đỏ"), ((2, 2), "đỏ"), ((4, 4), "xanh"), ((4, 6), "xanh"), ((5, 5), "xanh")]\np = (2.5, 3)\nds = sorted(data, key=lambda t: math.dist(p, t[0]))\nfor k in (1, 3, 5):\n    print(k, Counter(n for _, n in ds[:k]).most_common(1)[0][0])',steps=['Thứ tự gần dần: (2,2) đỏ, (4,4) xanh, (1,1) đỏ, (5,5) xanh, (4,6) xanh.','k = 1: chỉ điểm gần nhất (đỏ) → đỏ.','k = 3: 2 đỏ, 1 xanh → đỏ.','k = 5: dùng cả tập: 3 xanh, 2 đỏ → xanh. Cùng một điểm mà k khác nhau cho nhãn khác nhau.'],err='Chọn k quá nhỏ (dễ bị nhiễu) hoặc quá lớn (mất chi tiết).'))
# ===== a3 =====
put('a3',0,
 txt('Chia dữ liệu: huấn luyện và kiểm tra',['Ví dụ 100 mẫu chia theo 80/20.'],code='Tập huấn luyện: 80 mẫu → mô hình học\nTập kiểm tra  : 20 mẫu → đánh giá (mô hình KHÔNG được thấy lúc học)',lang='text',err='Dùng chính dữ liệu huấn luyện để đánh giá: kết quả đẹp nhưng không đáng tin.'),
 txt('Vì sao phải có dữ liệu kiểm tra riêng?',['So sánh với việc ôn đề: học thuộc đề cũ rồi thi đúng đề đó.'],steps=['Điểm đề cũ cao không chứng tỏ giỏi.','Phải thi đề mới (dữ liệu chưa từng thấy) mới biết khả năng thật.']))
put('a3',1,
 py('Độ chính xác từ ma trận nhầm lẫn','TP, TN, FP, FN = 40, 45, 5, 10\nso_mau = TP + TN + FP + FN\nprint("Độ chính xác:", (TP + TN) / so_mau)\nprint("Độ chính xác dương (precision):", round(TP / (TP + FP), 3))\nprint("Độ nhạy (recall):", round(TP / (TP + FN), 3))',steps=['TP: đoán dương và đúng; TN: đoán âm và đúng; FP: đoán dương nhưng sai; FN: đoán âm nhưng sai.','Độ chính xác = (TP + TN) / tổng = 85/100 = 0,85.'],why='Quá khớp thường nhận ra khi độ chính xác huấn luyện rất cao nhưng độ chính xác kiểm tra thấp.'),
 py('Nhận diện quá khớp qua số liệu','mo_hinh = {"A": (0.99, 0.70), "B": (0.88, 0.86), "C": (0.60, 0.58)}\nfor ten, (tr, te) in mo_hinh.items():\n    print(ten, "chênh lệch =", round(tr - te, 2))',steps=['Mô hình A: huấn luyện 99% nhưng kiểm tra 70% → quá khớp.','Mô hình B: cả hai cao và gần nhau → tốt.','Mô hình C: cả hai thấp → chưa đủ khả năng (underfitting).'],err='Chọn mô hình có điểm huấn luyện cao nhất.'),
 txt('Cách giảm quá khớp',['Nêu ba biện pháp.'],steps=['Thêm dữ liệu huấn luyện đa dạng.','Dùng mô hình đơn giản hơn.','Dừng huấn luyện sớm, kiểm tra bằng dữ liệu riêng.']))
# ===== a4 =====
put('a4',0,
 py('Làm sạch dữ liệu: thiếu, trùng, sai','ds = [18, 17, None, 17, 250, 18, 19]\nsach = []\nfor x in ds:\n    if x is None or x > 120:\n        continue\n    sach.append(x)\nsach = sorted(set(sach))\nprint(sach)\nprint(round(sum(sach)/len(sach), 2))',steps=['Giá trị thiếu (None): bỏ hoặc điền trung bình.','Giá trị sai (250 tuổi): loại.','Giá trị trùng: bỏ bản trùng.'],why='Dữ liệu sạch trước, rồi mới phân tích.'),
 py('Hệ số tương quan: cùng tăng, ngược chiều, không liên quan','import statistics as st\nx = [1, 2, 3, 4, 5]\nprint(round(st.correlation(x, [2, 4, 6, 8, 10]), 2))\nprint(round(st.correlation(x, [10, 8, 6, 4, 2]), 2))\nprint(round(st.correlation(x, [3, 1, 4, 1, 3]), 2))',steps=['Gần +1: cùng tăng; gần −1: một tăng một giảm; gần 0: hầu như không liên quan.'],why='Tương quan không chứng tỏ nhân quả: kem và kính râm cùng tăng vào mùa hè không có nghĩa kem làm tăng kính râm.'),
 txt('Các bước của khoa học dữ liệu',['Thứ tự cố định.'],steps=['Thu thập dữ liệu.','Làm sạch và chuẩn hoá.','Phân tích, trực quan hoá.','Rút ra kết luận, đưa ra quyết định.']))
put('a4',1,
 py('Mô phỏng tung đồng xu: càng nhiều lần càng gần 50%','import random\nrandom.seed(1)\nfor n in (10, 100, 10000):\n    mat_ngua = sum(random.random() < 0.5 for _ in range(n))\n    print(n, round(mat_ngua / n, 3))',steps=['Mỗi lần "tung" lấy ngẫu nhiên.','Lặp rất nhiều lần rồi tính tỉ lệ.','Số lần càng lớn tỉ lệ càng gần giá trị lí thuyết 0,5.'],why='Mô phỏng thay thế thực nghiệm khi thực nghiệm thật tốn kém, nguy hiểm hoặc không thể.'),
 txt('Khi nào nên dùng mô phỏng?',['Cho ba tình huống.'],steps=['Va chạm ô tô: nguy hiểm và đắt tiền.','Lan truyền dịch bệnh: không thể thử trên người.','Thí nghiệm vật lí ảo trong lớp học.'],err='Coi kết quả mô phỏng là thật tuyệt đối; nó phụ thuộc mô hình và giả định.'))
# ===== n1 / n2 =====
put('n1',0,
 txt('Nhóm nghề và kĩ năng cần có',['Ghép đôi nghề – kĩ năng.'],steps=['Lập trình viên: ngôn ngữ lập trình, thuật toán.','Nhà khoa học dữ liệu: thống kê, học máy, SQL.','Quản trị mạng: thiết bị mạng, bảo mật.','Chuyên gia an toàn thông tin: phát hiện lỗ hổng, mã hoá.','Thiết kế web, đồ hoạ: HTML/CSS, mĩ thuật.','Kiểm thử phần mềm: tìm lỗi, viết kiểm thử.'],err='Cho rằng nghề CNTT chỉ có lập trình.'),
 txt('Chọn nghề theo sở thích',['Hướng dẫn tự đánh giá.'],steps=['Thích logic và giải bài toán: phát triển phần mềm, thuật toán.','Thích số liệu: khoa học dữ liệu.','Thích sáng tạo giao diện: thiết kế web, đồ hoạ.','Thích tìm lỗi, bảo vệ hệ thống: kiểm thử, an toàn thông tin.']))
put('n2',0,
 txt('Bản quyền: được và không được',['Tình huống: bạn dùng ảnh tải trên mạng cho bài thuyết trình.'],steps=['Dùng ảnh có giấy phép cho phép (ví dụ Creative Commons) và ghi nguồn: được.','Dùng ảnh có bản quyền mà không xin phép và không ghi nguồn: vi phạm.','Phần mềm có giấy phép: chỉ dùng theo điều khoản (số máy, mục đích).','Sao chép phần mềm trả phí để chia sẻ: vi phạm.'],err='Nghĩ rằng "có trên mạng là dùng miễn phí được".'),
 txt('Bảo vệ dữ liệu cá nhân',['Quy tắc ngắn gọn.'],steps=['Chỉ cung cấp khi thật cần.','Không đăng ảnh giấy tờ, số tài khoản công khai.','Đọc điều khoản trước khi đồng ý.','Báo ngay khi nghi ngờ bị lộ.']),
 txt('Hành vi vi phạm pháp luật trên mạng',['Nhận diện nhanh.'],steps=['Xâm nhập trái phép vào tài khoản người khác.','Phát tán thông tin sai, tin giả.','Phát tán phần mềm độc hại.','Xúc phạm, bắt nạt trên mạng.'],why='Mỗi hành vi đều có thể bị xử phạt hành chính hoặc hình sự theo mức độ.'))
if __name__=='__main__':
    pass

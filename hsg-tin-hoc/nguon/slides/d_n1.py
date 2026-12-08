# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_n1';B='NGHỀ 1'
S=[]
S.append(TITLE('TIN HỌC · NGHỀ 1','NGHỀ NGHIỆP TRONG<br>NGÀNH CNTT','Các nhóm nghề: quản trị mạng, quản trị CSDL, phát triển phần mềm, front-end – back-end, tester, phân tích dữ liệu, kĩ sư AI, an toàn thông tin, sửa chữa – bảo trì, thiết kế đa phương tiện; cách chọn nghề.',['nhóm nghề','quản trị','phát triển','dữ liệu','chọn nghề']))
S.append(goals(c,B,['Nối <b>công việc ↔ nhóm nghề</b> đúng.','Phân biệt <b>quản trị mạng, quản trị CSDL, quản trị hệ thống, sửa chữa bảo trì</b>.','Phân biệt các vai trong dự án phần mềm: <b>phân tích nghiệp vụ, UI/UX, front-end, back-end, tester</b>.','Nhận biết nghề <b>dữ liệu, AI, an toàn thông tin</b> và nền tảng cần có.','Biết cách <b>chọn nghề</b> và vai trò của chứng chỉ, học tập suốt đời.'],['Nhóm quản trị','Nhóm phát triển','Nhóm dữ liệu – AI – an toàn','Chọn nghề','Tự kiểm tra']))
S.append(S2(c,B+' · 1','Nhóm nghề quản trị',card('Ai làm gì?',T(tr('Nghề','Công việc đặc trưng',h=True)+tr('<b>Quản trị mạng</b>','<b>cài đặt, cấu hình, giám sát</b> mạng; bảo đảm an toàn; hỗ trợ người dùng')+tr('<b>Quản trị CSDL</b>','<b>cài hệ quản trị CSDL, phân quyền, sao lưu – phục hồi, giám sát hiệu năng</b>')+tr('<b>Quản trị hệ thống</b>','vận hành máy chủ, tài khoản, dịch vụ mạng; <b>giám sát liên tục</b>')+tr('<b>Sửa chữa, bảo trì</b>','<b>chẩn đoán lỗi, vệ sinh, thay linh kiện, cài HĐH và phần mềm</b>'))),KEY('Quản trị: <b>vận hành hệ thống sẵn có</b>, không phải làm sản phẩm mới.')))
S.append(LT(c,B+' · 1','Vì sao quản trị mạng được cần nhiều?','Số thiết bị kết nối tăng (<b>IoT</b>), dịch vụ trực tuyến phát triển.',['Các cuộc <b>tấn công mạng tinh vi hơn</b> → cần người bảo vệ.','Giám sát hiệu năng CSDL giúp <b>phát hiện truy vấn chậm, tối ưu</b> hệ thống.'],None,'',(T(tr('Phát biểu','Đúng?',h=True)+tr('Mạng ngày càng đơn giản nên cần người giỏi hơn','Sai')+tr('IoT tăng, tấn công tinh vi hơn → cần thêm','<b>Đúng</b>')+tr('Máy tính ít dùng nên cần ít người','Sai'))),None,fs=20,dnt='Nhu cầu tăng'))
S.append(S2(c,B+' · 2','Nhóm phát triển phần mềm',card('Vai trò trong một dự án',T(tr('Vai trò','Việc chính',h=True)+tr('<b>Phân tích nghiệp vụ</b>','xác định yêu cầu khách hàng, <b>viết tài liệu mô tả chức năng</b>')+tr('<b>UI/UX</b>','giao diện <b>thuận tiện, dễ hiểu, dễ dùng</b>')+tr('<b>Front-end</b>','<b>HTML, CSS, JavaScript</b>: giao diện trên trình duyệt')+tr('<b>Back-end</b>','chạy ở máy chủ: <b>nghiệp vụ, truy vấn CSDL, trả dữ liệu</b>')+tr('<b>Kiểm thử (tester)</b>','<b>thiết kế ca thử, tìm và báo lỗi</b>'))),KEY('Phát triển phần mềm: <b>phân tích → thiết kế → lập trình → kiểm thử → bảo trì</b>.')))
S.append(LT(c,B+' · 2','Kiểm thử không chứng minh “hết lỗi”','Kiểm thử nhằm <b>phát hiện lỗi sớm</b>, sửa trước khi bàn giao.',['<b>Không</b> chứng minh chương trình hoàn toàn hết lỗi; <b>không</b> thay tài liệu hướng dẫn.','Tester <b>không thay</b> lập trình viên viết mã, cũng không quyết định chức năng.'],None,'',(KEY('Làm việc nhóm cần thiết vì <b>sản phẩm lớn do nhiều người phối hợp</b>.')),None,fs=20,dnt='Mục đích đúng'))
S.append(S2(c,B+' · 3','Dữ liệu, AI và an toàn thông tin',card('Ba hướng đang cần nhiều người',T(tr('Nghề','Việc','Nền tảng',h=True)+tr('<b>Phân tích dữ liệu</b>','thu thập, <b>làm sạch</b>, phân tích, trực quan hoá để hỗ trợ quyết định','SQL, biểu đồ, thống kê')+tr('<b>Kĩ sư AI / học máy</b>','chuẩn bị dữ liệu, <b>xây dựng, huấn luyện, đánh giá mô hình</b>','<b>toán – thống kê, lập trình, xử lí dữ liệu</b>')+tr('<b>An toàn thông tin</b>','phát hiện rủi ro, <b>bảo vệ hệ thống và dữ liệu</b>, xử lí sự cố','<b>mạng, HĐH, mật mã, các kiểu tấn công</b>'))),KEY('Thích tìm quy luật trong số liệu, vẽ biểu đồ → <b>phân tích dữ liệu</b>.')))
S.append(S2(c,B+' · 3','Nhận diện nhanh: việc ↔ nghề',card('Bảng đối chiếu hay gặp',T(tr('Việc','Nghề',h=True)+tr('Thiết kế, cài đặt, vận hành mạng nội bộ toà nhà','<b>quản trị / thiết kế mạng</b>')+tr('Phân quyền người dùng, sao lưu, phục hồi','<b>quản trị CSDL</b>')+tr('Viết mã, kiểm thử ứng dụng điện thoại','<b>lập trình viên di động</b>')+tr('Xử lí ảnh, âm thanh, video, hoạt hình','<b>thiết kế đa phương tiện</b>')+tr('Dữ liệu SQL + biểu đồ','<b>phòng phân tích dữ liệu</b>'))),KEY('Đọc <b>động từ công việc</b> để chọn nhóm nghề.')))
S.append(LT(c,B+' · 4','Chọn nghề và phát triển nghề nghiệp','Kết hợp <b>sở thích</b>, <b>năng lực bản thân</b> và <b>nhu cầu thị trường lao động</b> (không chỉ lương hay tên trường).',['CNTT đổi rất nhanh → <b>học tập suốt đời</b>, cập nhật công nghệ.','Cần <b>kĩ năng mềm</b>: làm việc nhóm, giao tiếp, trình bày.','<b>Chứng chỉ</b> (mạng, CSDL, an toàn thông tin) <b>xác nhận năng lực</b>, hỗ trợ tìm việc — nhưng <b>không thay kinh nghiệm</b>, không bảo đảm lương cao.'],None,'',(KEY('Điều kiện quan trọng nhất để theo nghề lâu dài: <b>thường xuyên học tập</b>.')),None,fs=20,dnt='Điều cần cân nhắc'))
S.append(S2(c,B+' · 4','Xu hướng nhân lực',card('Nhận định đúng/sai',T(tr('Nhận định','Kết luận',h=True)+tr('AI làm mọi việc CNTT biến mất','<b>Sai</b>')+tr('Nhu cầu nhân lực an toàn thông tin, dữ liệu, AI tăng','<b>Đúng</b>')+tr('Chỉ còn cần người sửa máy cũ','<b>Sai</b>')+tr('Tốt nghiệp xong không cần học thêm','<b>Sai</b>'))),KEY('Nghề mới xuất hiện, nghề cũ <b>thay đổi</b> — không biến mất hoàn toàn.')))
S.append(SELF(c,B+' · 5','Tự kiểm tra 1: nối việc – nghề','Phân quyền người dùng, sao lưu và khôi phục dữ liệu thuộc nhóm nghề nào? Cài đặt, cấu hình, giám sát mạng của cơ quan do ai làm?','',P('Phân quyền + sao lưu: <b>quản trị cơ sở dữ liệu</b>.','Cài đặt, cấu hình, giám sát mạng: <b>quản trị mạng</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra 2: không phải việc của sửa chữa bảo trì','Việc nào KHÔNG thuộc sửa chữa bảo trì máy tính: cài lại HĐH, tư vấn nâng cấp linh kiện, khắc phục lỗi phần cứng, hay thiết kế và lập trình phần mềm theo yêu cầu?','',P('<b>Thiết kế và lập trình phần mềm</b> thuộc nhóm nghề phát triển phần mềm.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Chứng chỉ bảo đảm lương rất cao. (b) Back-end làm việc trên máy chủ, truy vấn CSDL. (c) Tester chứng minh chương trình hết lỗi. (d) Kĩ sư AI cần toán – thống kê, lập trình, xử lí dữ liệu. (e) Chỉ cần thuộc một ngôn ngữ lập trình là đủ cả sự nghiệp.','',P('(a) <b>Sai</b>.','(b) <b>Đúng</b>.','(c) <b>Sai</b>.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: phải học suốt đời.'),20))
S+=END(c,B,['Quản trị: <b>mạng, CSDL, hệ thống</b>; sửa chữa bảo trì là nhóm riêng.','Phát triển: <b>phân tích nghiệp vụ, UI/UX, front-end, back-end, tester</b>.','Dữ liệu – AI – an toàn thông tin: nhu cầu <b>tăng</b>.','Chọn nghề: <b>sở thích + năng lực + thị trường</b>.','<b>Học suốt đời</b>; chứng chỉ xác nhận năng lực nhưng không thay kinh nghiệm.'],[('Phân quyền, sao lưu','quản trị CSDL'),('Giao diện trình duyệt','front-end'),('Huấn luyện mô hình','kĩ sư AI'),('Tìm lỗi','tester')],'Nhầm quản trị với phát triển; coi chứng chỉ thay kinh nghiệm; chọn nghề chỉ theo lương.',['<b>DevOps</b>.','<b>Product owner</b>.','Làm việc từ xa.'],['<b>SOC / blue team</b>.','<b>Data engineer</b> khác data analyst.','<b>MLOps</b>.'],
 [('Giám sát mạng, cấu hình?',),('Phân quyền, sao lưu CSDL?',),('Dựng giao diện trình duyệt?',),('Tìm lỗi trước bàn giao?',),('Huấn luyện mô hình AI?',)],
 [('<b>Quản trị mạng</b>.',),('<b>Quản trị CSDL</b>.',),('<b>Front-end</b>.',),('<b>Tester</b>.',),('<b>Kĩ sư AI</b>.',)],
 [('Mức 1. Kể 3 nhóm nghề trong CNTT.',),('Mức 1. UI/UX quan tâm điều gì?',),('Mức 2. Phân biệt front-end và back-end.',),('Mức 2. Chứng chỉ có vai trò gì?',),('Mức 3 (HSG). Em thích tìm quy luật số liệu: nghề nào, cần kĩ năng gì?',),('Mức 3 (HSG). Vì sao nhu cầu quản trị mạng tăng?',)],
 [('Quản trị, phát triển, dữ liệu/AI/an toàn.',),('Sự thuận tiện, dễ hiểu, dễ dùng.',),('Front-end: giao diện; back-end: máy chủ, CSDL.',),('Xác nhận năng lực, hỗ trợ tìm việc.',),('Phân tích dữ liệu: SQL, thống kê, trực quan.',),('IoT tăng và tấn công tinh vi hơn.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Nhóm nghề quản trị',EXP(c,T,'Ví dụ: việc nào thuộc nghề quản trị',
 'Nhóm <b>quản trị</b>: quản trị mạng, quản trị hệ thống, quản trị CSDL.',
 'viec = {"cấp tài khoản cho nhân viên": "quản trị hệ thống", "sao lưu và tối ưu bảng dữ liệu": "quản trị CSDL", "theo dõi đường truyền, cấu hình router": "quản trị mạng"}\nfor v, n in viec.items():\n    print(v, "->", n)',
 'Mỗi việc gắn với đối tượng quản lí khác nhau: tài khoản, dữ liệu, hay mạng.'))
after(S,'Vì sao quản trị mạng được cần nhiều?',EXP(c,T,'Ví dụ: số thiết bị tăng thì nhu cầu quản trị tăng',
 'Số thiết bị kết nối tăng nhanh nên cần nhiều người <b>quản trị và bảo vệ</b> mạng.',
 'thiet_bi = {2020: 10, 2023: 25, 2026: 60}   # số thiết bị mỗi gia đình/cơ quan (ví dụ)\nfor nam, n in thiet_bi.items():\n    print(nam, n, "thiết bị")\nprint("tăng", thiet_bi[2026] / thiet_bi[2020], "lần")',
 'Số lượng thiết bị tăng gấp nhiều lần, kéo theo nhu cầu quản trị mạng. (Số liệu ví dụ minh hoạ.)'))
after(S,'Nhóm phát triển phần mềm',EXP(c,T,'Ví dụ: vai trò trong nhóm phát triển phần mềm',
 'Nhóm phát triển: <b>phân tích yêu cầu</b>, <b>thiết kế</b>, <b>lập trình</b>, <b>kiểm thử</b>.',
 'vai_tro = {"hỏi khách cần gì": "phân tích yêu cầu", "vẽ cấu trúc, giao diện": "thiết kế", "viết mã": "lập trình", "tìm lỗi": "kiểm thử"}\nfor v, r in vai_tro.items():\n    print(v, "->", r)',
 'Mỗi giai đoạn do một vai trò chính phụ trách, nhưng các vai trò phối hợp chặt chẽ.'))
after(S,'Kiểm thử không chứng minh',EXP(c,T,'Ví dụ: kiểm thử qua vẫn có thể còn lỗi',
 'Kiểm thử chỉ <b>tìm ra lỗi</b>, không chứng minh <b>hết lỗi</b>.',
 'def gap_doi(x):\n    return x * 2 if x != 7 else 0   # lỗi chỉ xuất hiện khi x = 7\nca = [1, 2, 3, 10]\nprint("qua hết ca:", all(gap_doi(x) == 2 * x for x in ca))\nprint("nhưng gap_doi(7) =", gap_doi(7))',
 'Bốn ca kiểm thử đều đạt nhưng hàm vẫn sai với x = 7: vì thế cần chọn ca biên và ca đặc biệt.'))
after(S,'Dữ liệu, AI và an toàn thông tin',EXP(c,T,'Ví dụ: nhóm nghề dữ liệu, AI, an toàn thông tin',
 'Nhóm nghề: <b>kĩ sư dữ liệu</b>, <b>nhà khoa học dữ liệu</b>, <b>kĩ sư AI</b>, <b>chuyên gia an toàn thông tin</b>.',
 'viec = {"xây đường ống dữ liệu": "kĩ sư dữ liệu", "tìm quy luật trong dữ liệu": "nhà khoa học dữ liệu", "huấn luyện mô hình": "kĩ sư AI", "phát hiện và chặn tấn công": "an toàn thông tin"}\nfor v, n in viec.items():\n    print(v, "->", n)',
 'Mỗi nghề có sản phẩm khác nhau: đường ống dữ liệu, quy luật, mô hình, hay hệ thống phòng thủ.'))
after(S,'Nhận diện nhanh: việc',EXP(c,T,'Ví dụ: nối việc với nghề',
 'Cách làm: tìm <b>từ khoá</b> trong mô tả việc để suy ra nghề.',
 'tu_khoa = {"mạng": "quản trị mạng", "mã": "lập trình viên", "dữ liệu": "khoa học dữ liệu", "tấn công": "an toàn thông tin"}\nmo_ta = "phân tích dữ liệu bán hàng để dự báo"\nfor k, n in tu_khoa.items():\n    if k in mo_ta:\n        print("từ khoá", k, "->", n)',
 'Từ khoá "dữ liệu" trong mô tả dẫn tới nghề khoa học dữ liệu.'))
after(S,'Chọn nghề và phát triển nghề nghiệp',EXP(c,T,'Ví dụ: chọn nghề theo sở thích và năng lực',
 'Chọn nghề dựa trên <b>sở thích</b>, <b>năng lực</b>, <b>nhu cầu xã hội</b>.',
 'diem = {"lập trình": 8, "dữ liệu": 9, "mạng": 6}\nbest = max(diem, key=diem.get)\nprint("hướng phù hợp nhất:", best, "(điểm", diem[best], ")")',
 'Chọn theo điểm tổng hợp của sở thích và năng lực (ví dụ minh hoạ) để cân nhắc, không phải quyết định cuối cùng.'))
after(S,'Xu hướng nhân lực',EXP(c,T,'Ví dụ: kĩ năng cần cho nhân lực CNTT',
 'Xu hướng: cần cả <b>kĩ năng chuyên môn</b> và <b>kĩ năng mềm</b>, học tập suốt đời.',
 'ky_nang = {"chuyên môn": ["Python", "SQL", "mạng"], "mềm": ["làm việc nhóm", "giao tiếp", "tự học"]}\nfor loai, ds in ky_nang.items():\n    print(loai, ":", ", ".join(ds))',
 'Chỉ giỏi chuyên môn là chưa đủ: kĩ năng mềm và tự học quyết định khả năng thích ứng.'))

mkdeck('n1.html','Nghề 1 · Nghề nghiệp trong ngành CNTT',S)

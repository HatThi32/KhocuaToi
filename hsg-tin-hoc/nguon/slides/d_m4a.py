# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
c='q_m4a';B='MẠNG 4A'
S=[]
S.append(TITLE('TIN HỌC · MẠNG 4A','CHIA SẺ TÀI NGUYÊN<br>VÀ AN TOÀN MẠNG','Chia sẻ thư mục và máy in trong LAN Windows, mạng Private – Public, tường lửa, lừa đảo, 2FA và sao lưu.',['chia sẻ','Private – Public','tường lửa','2FA','sao lưu']))
S.append(goals(c,B,['Nêu <b>điều kiện</b> để chia sẻ <b>thư mục, máy in</b> trong LAN.','Cấu hình đúng: <b>Network discovery</b>, chia sẻ tệp – máy in, mạng <b>Private</b>.','Hiểu <b>thư mục Public</b> và <b>tường lửa</b>.','Nhận biết <b>lừa đảo trực tuyến</b>; hiểu <b>2FA</b>; biết cách <b>sao lưu</b> an toàn.','Phân biệt hai mô hình <b>workgroup</b> và <b>domain</b>.'],['Chia sẻ tệp','Chia sẻ máy in','Tường lửa','An toàn thông tin','Workgroup – domain']))
S.append(LT(c,B+' · 1','Vì sao phải chia sẻ tài nguyên?','Mạng cho phép <b>dùng chung</b>: tệp, máy in, Internet, phần mềm.',['Giảm chi phí (một máy in cho cả phòng), <b>cộng tác</b> trên cùng một tệp.','Nhưng chia sẻ cần <b>kiểm soát</b>: ai được xem, được sửa.'],None,'',(T(tr('Tài nguyên','Ví dụ',h=True)+tr('dữ liệu','thư mục dùng chung')+tr('thiết bị','máy in, máy quét')+tr('dịch vụ','Internet, máy chủ thư'))+KEY('Chia sẻ trong <b>mạng cục bộ không cần Internet</b>.')),None,fs=20,dnt='Lợi ích của mạng'))
S.append(S2(c,B+' · 1','Điều kiện chia sẻ thư mục',card('Ba điều kiện cùng lúc',STEPS(['Hai máy <b>cùng mạng cục bộ</b> (thông nhau).','Máy chứa thư mục <b>bật chia sẻ</b>.','<b>Cấp quyền</b> cho người dùng (đọc, đọc/ghi).'])),KEY('Không cần trả phí, không cần kết bạn mạng xã hội, <b>không cần tắt vĩnh viễn diệt virus</b>.')))
S.append(LT(c,B+' · 1','Cấu hình trên Windows','Bật <b>Network discovery</b> (phát hiện mạng).',['Bật <b>chia sẻ tệp và máy in</b> (File and printer sharing).','Đặt mạng ở chế độ <b>Private</b> (mạng riêng, nhóm tin cậy).','Chế độ <b>Public</b> dành cho nơi công cộng (quán cà phê): <b>hạn chế chia sẻ</b> để tránh lộ thông tin.'],None,'',(T(tr('Chế độ','Khi nào dùng',h=True)+tr('<b>Private</b>','nhà, cơ quan: nhóm tin cậy, <b>cho chia sẻ</b>')+tr('<b>Public</b>','quán cà phê, sân bay: <b>hạn chế</b>'))+KEY('Cấu hình đúng: <b>bật Network discovery, chia sẻ tệp – máy in, mạng Private</b>.')),None,fs=20,dnt='Các thiết lập đúng'))
S.append(LT(c,B+' · 1','Thư mục Public','Thư mục <b>Public</b> mặc định <b>không chia sẻ</b>; phải <b>bật chia sẻ Public folder</b>.',['Khi bật, <b>mọi người dùng trong mạng</b> thấy toàn bộ nội dung.','Không phải chia sẻ cho cả Internet.'],None,'',(KEY('Dữ liệu trong Public <b>mặc định không chia sẻ</b>, phải bật chia sẻ công cộng.')),None,fs=20,dnt='Chia sẻ công cộng'))
S.append(LT(c,B+' · 2','Chia sẻ máy in trong LAN','An <b>bật chia sẻ máy in</b> và <b>cấp quyền</b> cho Đức.',['Máy của Đức cùng mạng cục bộ, cài <b>driver</b> tương ứng để dùng máy in.','Máy in được chia sẻ <b>thông qua máy của An</b> → An phải <b>bật máy</b>.'],None,'',(T(tr('Phát biểu','Đúng/Sai',h=True)+tr('An phải bật chia sẻ và cấp quyền cho Đức','<b>Đúng</b>')+tr('Đức cần cài driver','<b>Đúng</b>')+tr('Cả hai bắt buộc phải có Internet','Sai')+tr('An tắt máy mà Đức vẫn in được','Sai'))+KEY('Ba điều kiện: <b>chia sẻ máy in + cùng mạng nội bộ + cài driver</b>.')),None,fs=20,dnt='Máy in nối USB vào máy của An'))
S.append(LT(c,B+' · 2','Tường lửa (firewall)','<b>Tường lửa</b>: phần mềm / thiết bị <b>lọc gói tin ra, vào theo luật</b> (địa chỉ, cổng, giao thức), chặn truy cập lạ.',['<b>Không</b> thay thế phần mềm diệt virus, <b>không</b> tăng băng thông, <b>không</b> mã hoá mọi trang web.','Tường lửa có thể <b>chặn cả chia sẻ</b> nên cần điều chỉnh (cho phép chia sẻ tệp) hoặc tạm dừng trong mạng nội bộ tin cậy.'],None,'',(KEY('Vai trò đúng nhất của tường lửa: <b>lọc gói tin theo luật, chặn truy cập lạ</b>.')),None,fs=20,dnt='Lọc lưu lượng ra – vào'))
S.append(TB(c,B+' · 2','Tường lửa không làm gì?',['Phát biểu','Đúng?'],[['Diệt virus đã nằm sẵn trong tệp','<b>Sai</b> (đó là phần mềm diệt virus)'],['Tăng băng thông Internet','<b>Sai</b>'],['Mã hoá mọi trang web','<b>Sai</b> (HTTPS làm việc đó)'],['Lọc gói tin theo luật, chặn truy cập lạ','<b>Đúng</b>'],['Ngăn người dùng đã được cấp tài khoản','<b>Không</b> (tường lửa lọc lưu lượng, không thay phân quyền)']],note=KEY('Ba lớp bảo vệ khác nhau: <b>tường lửa</b> (lưu lượng), <b>phần mềm diệt virus</b> (mã độc), <b>phân quyền</b> (người dùng).')))
S.append(LT(c,B+' · 3','Workgroup và domain','<b>Workgroup</b> (nhóm làm việc): <b>không máy nào điều khiển máy nào</b>; mỗi máy tự quản tài khoản; đơn giản, hợp mạng nhỏ.',['<b>Domain</b> (miền): <b>Domain Controller</b> quản lí tài khoản, tài nguyên <b>tập trung</b>; đăng nhập từ máy nào cũng được.','Chọn theo <b>yêu cầu quản trị</b>, <b>không theo số máy</b>.'],None,'',(T(tr('','Workgroup','Domain',h=True)+tr('Quản lí','phân tán, từng máy','<b>tập trung</b> (Domain Controller)')+tr('Tài khoản','riêng trên từng máy','<b>chung</b>, đăng nhập mọi máy')+tr('Hợp với','mạng nhỏ, quản trị đơn giản','tổ chức lớn, cần kiểm soát'))+KEY('Phòng máy trường, tài khoản ghi sẵn trên thân máy: dùng <b>workgroup</b>.')),None,fs=20,dnt='Hai mô hình quản lí'))
S.append(S2(c,B+' · 4','An toàn thông tin cá nhân',card('Các hiểm hoạ thường gặp',T(tr('Hiểm hoạ','Cách xử lí',h=True)+tr('<b>lừa đảo (phishing)</b>: thư giả ngân hàng bắt bấm liên kết','<b>không bấm</b>, kiểm tra qua kênh chính thức, báo cáo')+tr('mật khẩu yếu, dùng lại','mật khẩu <b>dài, riêng</b> cho từng tài khoản')+tr('mã độc, virus','phần mềm diệt virus, cập nhật hệ thống')+tr('mất dữ liệu','<b>sao lưu</b> ở nhiều nơi')+tr('mạng Wi-Fi công cộng','tránh giao dịch; dùng HTTPS/VPN'))),KEY('Thư giả danh ngân hàng: <b>không bấm, không trả lời</b>; xác minh qua <b>kênh chính thức</b>.')))
S.append(LT(c,B+' · 4','Xác thực hai yếu tố (2FA)','Đăng nhập cần <b>hai yếu tố</b>: (1) điều bạn <b>biết</b> (mật khẩu) và (2) điều bạn <b>có</b> (mã OTP trên điện thoại) hoặc <b>là</b> (vân tay).',['Kẻ xấu <b>biết mật khẩu</b> vẫn <b>cần yếu tố thứ hai</b> mới vào được.','2FA <b>không</b> làm tài khoản không bao giờ bị khoá, và <b>không</b> thay thế mật khẩu mạnh.'],None,'',(KEY('2FA tăng bảo mật vì <b>biết mật khẩu chưa đủ</b> để đăng nhập.')),None,fs=20,dnt='Thêm một lớp bảo vệ'))
S.append(LT(c,B+' · 4','Sao lưu đúng cách','Dữ liệu quan trọng cần <b>ít nhất hai bản ở hai nơi khác nhau</b>, <b>một bản tách khỏi máy chính</b> (ổ ngoài, đám mây).',['Không để bản sao <b>cùng ổ đĩa</b> với bản gốc; không đưa lên nơi <b>công khai</b>.','<b>Máy mới</b> vẫn có thể hỏng, bị mã độc → vẫn cần sao lưu.'],None,'',(FLOW([('Máy chính','bản gốc'),('Ổ ngoài','bản 2'),('Đám mây','bản 3 (xa)')],520,'#2E7D32',20)+KEY('Sao lưu an toàn nhất: <b>≥ 2 bản, ở 2 nơi, một bản tách khỏi máy chính</b>.')),None,fs=20,dnt='Quy tắc'))
S.append(SELF(c,B+' · 5','Tự kiểm tra: điều kiện in qua mạng','Hà nối máy in bằng USB vào máy của mình, Minh ở phòng khác muốn in. Điều kiện đầy đủ?','',P('<b>Hà chia sẻ máy in</b>; hai máy <b>cùng mạng nội bộ</b>; Minh <b>cài driver</b>.','Repeater hay Internet không phải điều kiện cần.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra: tường lửa và 2FA','Tường lửa làm gì? Vì sao 2FA tăng bảo mật?','',P('Tường lửa: <b>lọc gói tin ra / vào theo luật</b>, chặn truy cập lạ.','2FA: kẻ biết mật khẩu vẫn cần <b>yếu tố thứ hai</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Chia sẻ trong LAN bắt buộc có Internet. (b) Mạng Public để chia sẻ cho dễ. (c) Public folder mặc định không chia sẻ. (d) Gặp thư giả ngân hàng nên bấm liên kết nhưng không nhập gì. (e) Chỉ giữ một bản sao cùng ổ đĩa là đủ.','',P('(a) <b>Sai</b>.','(b) <b>Sai</b>: dùng Private.','(c) <b>Đúng</b>.','(d) <b>Sai</b>: không bấm.','(e) <b>Sai</b>: cần ≥ 2 bản, ≥ 2 nơi.'),20))
S+=END(c,B,['Chia sẻ trong LAN: <b>bật chia sẻ + cấp quyền + cùng mạng</b> (+ driver cho máy in).','Windows: <b>Network discovery</b>, chia sẻ tệp – máy in, mạng <b>Private</b>.','<b>Tường lửa</b> lọc lưu lượng theo luật, không phải diệt virus.','<b>Workgroup</b> đơn giản; <b>domain</b> tập trung.','<b>2FA</b>, không bấm thư lừa đảo, <b>sao lưu ≥ 2 bản, 2 nơi</b>.'],[('Chia sẻ trong nhóm tin cậy','Private'),('Lọc gói tin','tường lửa'),('Quản trị tập trung','domain'),('Chống lộ mật khẩu','2FA')],'Chia sẻ ở mạng Public; tắt hẳn diệt virus; bấm liên kết lạ; chỉ sao lưu một bản.',['<b>VPN</b> mã hoá kết nối.','<b>Mật khẩu</b> mạnh + trình quản lí mật khẩu.','<b>Cập nhật</b> hệ điều hành.'],['<b>Zero trust</b>.','<b>IDS/IPS</b>.','Chính sách <b>BYOD</b>.'],
 [('Chế độ mạng cho phép chia sẻ?',),('Cái lọc gói tin theo luật?',),('Mô hình tập trung?',),('Thư lạ đòi xác nhận tài khoản?',),('Số bản sao tối thiểu?',)],
 [('<b>Private</b>.',),('<b>Tường lửa</b>.',),('<b>Domain</b>.',),('<b>Không bấm</b>, báo cáo.',),('<b>2 bản, 2 nơi</b>.',)],
 [('Mức 1. Liệt kê điều kiện chia sẻ thư mục.',),('Mức 1. Phân biệt Private và Public.',),('Mức 2. Thiết lập chia sẻ máy in trong phòng.',),('Mức 2. Gặp email giả ngân hàng, em làm gì?',),('Mức 3 (HSG). Vì sao không nên tắt tường lửa vĩnh viễn để chia sẻ?',),('Mức 3 (HSG). Chọn workgroup hay domain cho trường có 100 máy, quản trị đơn giản? Vì sao?',)],
 [('Cùng mạng, bật chia sẻ, cấp quyền.',),('Private: nhóm tin cậy; Public: hạn chế.',),('Chia sẻ máy in, cùng mạng, cài driver.',),('Không bấm; kiểm tra kênh chính thức; báo cáo.',),('Mất lớp bảo vệ, dễ bị truy cập lạ; chỉ tạm dừng hoặc mở luật.',),('Workgroup: chọn theo yêu cầu quản trị, không theo số máy.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Vì sao phải chia sẻ tài nguyên?',EXP(c,T,'Ví dụ: chia sẻ máy in tiết kiệm thiết bị',
 'Chia sẻ tài nguyên giúp <b>tiết kiệm</b> thiết bị và <b>dùng chung</b> dữ liệu.',
 'may, may_in = 10, 1\nprint("không chia sẻ cần", may, "máy in")\nprint("chia sẻ cần", may_in, "máy in")\nprint("tiết kiệm", may - may_in, "máy in")',
 'Mười máy dùng chung một máy in qua mạng nên tiết kiệm được 9 máy in.'))
after(S,'Điều kiện chia sẻ thư mục',EXP(c,T,'Ví dụ: kiểm tra điều kiện chia sẻ',
 'Để chia sẻ thư mục cần: máy <b>cùng mạng</b>, <b>bật chia sẻ</b>, <b>cấp quyền</b> cho người dùng.',
 'dk = {"cùng mạng": True, "bật chia sẻ": True, "có quyền": False}\nprint("chia sẻ được:", all(dk.values()))\nprint("thiếu:", [k for k, v in dk.items() if not v])',
 'Chỉ cần thiếu một điều kiện (ở đây là quyền) là người khác không truy cập được.'))
after(S,'Cấu hình trên Windows',EXP(c,T,'Ví dụ: các bước chia sẻ thư mục',
 'Thứ tự thao tác: chuột phải thư mục → Share/Properties → chọn người dùng → đặt quyền → Apply.',
 'for i, b in enumerate(["chuột phải thư mục", "Properties → Sharing", "chọn người dùng", "đặt quyền Read/Write", "Apply"], 1):\n    print(i, b)',
 'Thứ tự các bước cần nhớ; thiếu bước đặt quyền thì người dùng chỉ thấy thư mục chứ không mở được.'))
after(S,'Thư mục Public',EXP(c,T,'Ví dụ: thư mục Public ai cũng truy cập',
 '<b>Public</b> là thư mục chia sẻ sẵn cho mọi người trong mạng.',
 'public = ["bai_giang.pdf", "mau_don.docx"]\nriêng = ["luong.xlsx"]\nprint("mọi người thấy:", public)\nprint("chỉ chủ máy thấy:", riêng)',
 'Dữ liệu cần bảo mật không đặt vào Public.'.replace('riêng','rieng')) if False else EXP(c,T,'Ví dụ: thư mục Public ai cũng truy cập',
 '<b>Public</b> là thư mục chia sẻ sẵn cho mọi người trong mạng.',
 'public = ["bai_giang.pdf", "mau_don.docx"]\nrieng = ["luong.xlsx"]\nprint("mọi người thấy:", public)\nprint("chỉ chủ máy thấy:", rieng)',
 'Tài liệu nhạy cảm như bảng lương không nên đặt trong Public.'))
after(S,'Chia sẻ máy in trong LAN',EXP(c,T,'Ví dụ: hàng đợi in của máy in dùng chung',
 'Máy in dùng chung nhận lệnh từ nhiều máy và <b>xếp hàng đợi</b>.',
 'from collections import deque\nhang = deque()\nfor may, tep in [("A", "bai1"), ("B", "bai2"), ("C", "bai3")]:\n    hang.append((may, tep))\nwhile hang:\n    print("in:", hang.popleft())',
 'Lệnh in đến trước được in trước (FIFO): nhiều máy dùng chung một máy in mà không lẫn.'))
after(S,'Tường lửa (firewall)',EXP(c,T,'Ví dụ: tường lửa lọc theo luật',
 '<b>Tường lửa</b> lọc gói tin ra/vào theo <b>luật</b>.',
 'luat = {80: "cho phép", 443: "cho phép", 23: "chặn"}\nfor cong in [80, 23, 9999]:\n    print("cổng", cong, "->", luat.get(cong, "chặn (mặc định)"))',
 'Gói đến cổng 80 và 443 đi qua; cổng 23 và cổng chưa có luật bị chặn.'))
after(S,'Tường lửa không làm gì?',EXP(c,T,'Ví dụ: tường lửa không chống được lừa đảo',
 'Tường lửa <b>không</b> thay thế diệt virus và không ngăn người dùng tự nhấp vào liên kết lừa đảo.',
 'goi = {"cong": 443, "noi_dung": "link lừa đảo"}\nluat_cho_phep = {80, 443}\nprint("tường lửa cho qua:", goi["cong"] in luat_cho_phep)\nprint("nhưng nội dung là:", goi["noi_dung"])',
 'Gói đi qua cổng hợp lệ nên bị cho qua dù nội dung độc hại: cần thêm diệt virus và cảnh giác của người dùng.'))
after(S,'Workgroup và domain',EXP(c,T,'Ví dụ: workgroup ngang hàng, domain quản lí tập trung',
 '<b>Workgroup</b>: mỗi máy tự quản tài khoản (nhỏ); <b>domain</b>: một máy chủ quản lí tài khoản tập trung (lớn).',
 'for n in [5, 500]:\n    print(n, "máy ->", "workgroup" if n <= 20 else "domain")',
 'Vài máy dùng workgroup cho đơn giản; hàng trăm máy cần domain để quản lí tài khoản tại một nơi.'))
after(S,'An toàn thông tin cá nhân',EXP(c,T,'Ví dụ: mật khẩu mạnh hay yếu',
 'Mật khẩu mạnh <b>dài</b>, có chữ hoa, chữ thường, số, kí tự đặc biệt.',
 'def manh(s):\n    return len(s) >= 8 and any(c.isupper() for c in s) and any(c.isdigit() for c in s) and any(not c.isalnum() for c in s)\nfor s in ["12345678", "An2k!9xz", "abcdefgh"]:\n    print(s, "->", "mạnh" if manh(s) else "yếu")',
 'Chỉ "An2k!9xz" có đủ độ dài và nhiều loại kí tự nên được coi là mạnh.'))
after(S,'Xác thực hai yếu tố (2FA)',EXP(c,T,'Ví dụ: 2FA cần cả hai yếu tố',
 '<b>2FA</b>: cần mật khẩu <b>và</b> mã xác thực thứ hai.',
 'def dang_nhap(mat_khau_dung, ma_dung):\n    return mat_khau_dung and ma_dung\nprint(dang_nhap(True, False))\nprint(dang_nhap(False, True))\nprint(dang_nhap(True, True))',
 'Chỉ đúng cả hai mới vào được; lộ mật khẩu vẫn chưa đủ để kẻ xấu đăng nhập.'))
after(S,'Sao lưu đúng cách',EXP(c,T,'Ví dụ: quy tắc sao lưu 3-2-1',
 'Quy tắc <b>3-2-1</b>: 3 bản sao, 2 loại phương tiện, 1 bản để ở nơi khác.',
 'ban_sao = [("máy", "ổ cứng"), ("ổ ngoài", "ổ cứng ngoài"), ("đám mây", "cloud")]\nprint("số bản:", len(ban_sao))\nprint("số loại phương tiện:", len({p for _, p in ban_sao}))\nprint("có bản ngoài nơi làm việc:", any(n == "đám mây" for n, _ in ban_sao))',
 'Đủ 3 bản, 3 loại phương tiện và 1 bản đám mây: một sự cố (cháy, mất cắp) không làm mất hết dữ liệu.'))

mkdeck('m4a.html','Mạng 4A · Chia sẻ tài nguyên và an toàn mạng',S)

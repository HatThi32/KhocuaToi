# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
c='q_m4b';B='MẠNG 4B'
def PR(tag,title,code,desc,note='',fs=21,ofs=24):
    o=RUN(code)
    return S2(c,B+' · '+tag,title,card('Ý chính',desc)+CODE(code,fs),RES(OUT(o,ofs),'Kết quả chạy Python thật')+(KEY(note) if note else ''))
S=[]
S.append(TITLE('TIN HỌC · MẠNG 4B','THIẾT KẾ MẠNG<br>CHO TRƯỜNG HỌC','Bốn bước thiết kế mạng, chọn đường truyền và thiết bị, miền xung đột, số cổng switch, băng thông, cấu trúc phân cấp và mạng di động 4G – 5G.',['4 bước','switch','miền xung đột','cổng','5G']))
S.append(goals(c,B,['Nêu <b>4 bước thiết kế mạng</b> đúng thứ tự.','Chọn <b>đường truyền</b> (xoắn, quang, không dây) theo khoảng cách.','Tính <b>số cổng switch</b> và <b>băng thông</b> cần có.','Hiểu <b>miền xung đột</b>: hub, switch, repeater khác nhau thế nào.','Biết các thế hệ <b>mạng di động</b> 2G–5G.'],['4 bước thiết kế','Đường truyền','Thiết bị và miền xung đột','Tính số cổng, băng thông','Mạng di động']))
S.append(S2(c,B+' · 1','Bốn bước thiết kế mạng',card('Thứ tự cố định',STEPS(['<b>Khảo sát</b> hiện trạng, phân tích nhu cầu.','<b>Thiết kế logic</b>: sơ đồ, địa chỉ IP, mô hình.','<b>Thiết kế vật lí</b>: thiết bị, dây, vị trí.','<b>Chọn hệ điều hành mạng</b> (bước cuối).'])),FLOW([('1','khảo sát'),('2','logic'),('3','vật lí'),('4','HĐH mạng')],560,'#6A1B9A',20)+KEY('Chọn hệ điều hành mạng ở <b>bước cuối</b>, không phải đầu tiên.')))
S.append(S2(c,B+' · 1','Đường truyền: chọn theo khoảng cách',card('Ưu nhược điểm',T(tr('Loại','Đặc điểm',h=True)+tr('<b>Cáp xoắn</b>','rẻ; hiệu quả khoảng <b>100 m</b>; có thể bị nhiễu')+tr('<b>Cáp quang</b>','xa; <b>không bị nhiễu điện từ</b>; nối các toà nhà')+tr('<b>Wi-Fi</b>','tiện, di động; kém ổn định hơn')+tr('<b>Bluetooth</b>','thiết bị cá nhân, khoảng <b>10 m</b>, ~1 Mb/s'))+P('Máy tính trong LAN dùng <b>tín hiệu điện</b>: nối cáp quang cần <b>bộ chuyển đổi quang – điện</b>.')),KEY('Hai toà nhà cách <b>150 m</b>: cáp xoắn không đảm bảo → <b>cáp quang</b> hoặc repeater.')))
S.append(S2(c,B+' · 2','Hub, switch, repeater và miền xung đột',card('Khác nhau chỗ nào',T(tr('Thiết bị','Làm gì',h=True)+tr('<b>Hub</b>','phát tín hiệu ra <b>mọi cổng</b> → cùng miền xung đột')+tr('<b>Switch</b>','chuyển tới <b>cổng đích</b> → <b>tách miền xung đột</b> từng cổng')+tr('<b>Repeater</b>','khuếch đại để đi xa; <b>không chia nhỏ</b> miền xung đột, gây trễ')+tr('<b>Router</b>','<b>chọn đường</b> giữa các mạng khác nhau'))),KEY('Switch tách miền xung đột; <b>repeater không tăng tốc độ</b>.')))
S.append(PR('2','Chọn switch cho phòng 30 máy',"may, ap, uplink = 30, 1, 1\ncan = may + ap + uplink\nfor loai in (8, 16, 24, 32):\n    if loai >= can:\n        print('cần', can, 'cổng -> chọn loại', loai); break",P('Cần <b>30 + 1 + 1 = 32</b> cổng → loại <b>32</b> (vừa đủ).','Thực tế nên chọn <b>dư</b> cổng dự phòng.'),'Đừng quên cổng cho <b>access point</b> và cổng <b>nối lên switch tổng</b>.',19,26))
S.append(PR('2','Phòng thực hành 23 máy: dùng switch nào?',"may = 23\nfor loai in (8, 16, 24, 48):\n    ghi = 'đủ' if loai >= may else 'thiếu'\n    print(loai, ghi)",P('23 máy → cần ít nhất 23 cổng → <b>24 cổng</b>.','5 thiết bị → loại <b>8 cổng</b>.'),'Chọn loại <b>nhỏ nhất đủ cổng</b>.',22,26))
S.append(PR('3','Băng thông tổng cho cả trường',"hs, luong = 40, 3\ntong = hs * luong\nprint('nhu cầu', tong, 'Mb/s')\nfor ten, mb in [('Ethernet',10),('Fast Ethernet',100),('Gigabit',1000)]:\n    print(ten, 'đủ' if mb >= tong else 'THIẾU')",P('Tổng nhu cầu = 40 × 3 = <b>120 Mb/s</b>.','Chọn chuẩn có tốc độ <b>≥ nhu cầu tổng</b>: <b>Gigabit</b>.'),'Không so với tốc độ <b>một</b> luồng.',20,24))
S.append(LT(c,B+' · 3','Cấu trúc phân cấp','Mỗi phòng một <b>switch</b>, các switch nối vào <b>switch tổng</b>: cấu trúc <b>phân cấp</b>.',['Rất thích hợp mạng khoảng <b>100 máy</b> trở lên.','Học sinh chia sẻ tài liệu trong phòng, ít trao đổi giữa phòng → <b>phân đoạn mạng</b> theo phòng giảm xung đột.'],None,'',(FLOW([('Phòng 1','switch'),('Switch tổng','lõi'),('Phòng 2','switch')],560,'#6A1B9A',20)+KEY('Số máy lớn <b>không bắt buộc</b> domain; mô hình chọn theo <b>yêu cầu quản trị</b>.')),None,fs=20,dnt='Hình sao của các hình sao'))
S.append(S2(c,B+' · 4','Mạng di động 2G đến 5G',card('Tốc độ theo SGK',T(tr('Thế hệ','Đặc điểm',h=True)+tr('2G','thoại, tin nhắn')+tr('3G','Internet di động')+tr('<b>4G</b>','tối đa <b>1,5 Gb/s</b>')+tr('<b>5G</b>','tối đa <b>10 Gb/s</b>, trễ rất thấp, hợp <b>IoT</b>'))),KEY('5G > 4G: tối đa 10 Gb/s so với 1,5 Gb/s.')))
S.append(SELF(c,B+' · 5','Tự kiểm tra 1: thứ tự thiết kế','Chọn hệ điều hành mạng đứng ở vị trí nào trong thiết kế mạng?','',P('Thứ tự: <b>khảo sát → logic → vật lí → chọn HĐH mạng</b>: bước <b>cuối</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra 2: số cổng','Phòng 30 máy, 1 access point, 1 cổng lên switch tổng. Loại 8/16/24/32 nhỏ nhất đủ?','',P('30 + 1 + 1 = <b>32</b> → loại <b>32 cổng</b>.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Repeater chia nhỏ miền xung đột tốt hơn switch. (b) Cáp quang bị nhiễu điện từ. (c) 4G tối đa lớn hơn 5G. (d) Máy tính để bàn nối thẳng cáp quang vào switch, không cần bộ chuyển đổi. (e) Trường 100 máy bắt buộc dùng domain.','',P('(a) <b>Sai</b>.','(b) <b>Sai</b>: không bị nhiễu.','(c) <b>Sai</b>: 5G lớn hơn.','(d) <b>Sai</b>: cần bộ chuyển đổi.','(e) <b>Sai</b>: theo yêu cầu quản trị.'),20))
S+=END(c,B,['<b>4 bước</b>: khảo sát → logic → vật lí → HĐH mạng.','Cáp xoắn ~100 m; xa hơn dùng <b>cáp quang</b>.','<b>Switch</b> tách miền xung đột; repeater thì không.','Cổng cần = máy + AP + cổng lên; băng thông = <b>tổng</b> nhu cầu.','5G tối đa <b>10 Gb/s</b>; 4G 1,5 Gb/s.'],[('Bước cuối thiết kế','chọn HĐH mạng'),('Cáp quang cần','bộ chuyển đổi'),('30 + 1 + 1 cổng','loại 32'),('Tách miền xung đột','switch')],'Chọn HĐH mạng đầu tiên; coi repeater tách xung đột; bỏ cổng AP; chọn băng thông theo một luồng.',['<b>Dự phòng</b> cổng, đường truyền.','<b>Sơ đồ logic</b>.','Quản trị tập trung.'],['<b>VLAN</b>.','<b>Spanning tree</b>.','<b>Mesh Wi-Fi</b>.'],
 [('Bước 4 thiết kế?',),('Khoảng cách cáp xoắn hiệu quả?',),('Thiết bị tách miền xung đột?',),('Mạng 10 Gb/s?',),('30 máy + AP + uplink: loại?',)],
 [('<b>Chọn HĐH mạng</b>.',),('<b>~100 m</b>.',),('<b>Switch</b>.',),('<b>5G</b>.',),('<b>32 cổng</b>.',)],
 [('Mức 1. Liệt kê 4 bước thiết kế.',),('Mức 1. Chọn switch cho 23 máy.',),('Mức 2. Nối hai toà nhà cách 150 m.',),('Mức 2. 60 học sinh xem video 2 Mb/s: băng thông?',),('Mức 3 (HSG). Giải thích vì sao chia phòng bằng switch giảm xung đột.',),('Mức 3 (HSG). Thiết kế mạng cho 2 toà, mỗi toà 2 phòng 30 máy.',)],
 [('Khảo sát, logic, vật lí, HĐH mạng.',),('Loại 24 cổng.',),('Cáp quang + bộ chuyển đổi.',),('120 Mb/s → Gigabit.',),('Mỗi cổng một miền xung đột riêng.',),('Switch mỗi phòng + switch tổng, cáp quang giữa 2 toà, workgroup/domain tuỳ quản trị.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Bốn bước thiết kế mạng',EXP(c,T,'Ví dụ: tính số cổng switch cần cho một phòng máy',
 'Thiết kế mạng: <b>khảo sát nhu cầu → chọn thiết bị → vẽ sơ đồ → triển khai</b>.',
 'may = 30\ncong_moi_switch = 24\nso_switch = -(-may // cong_moi_switch)   # làm tròn lên\nprint("cần", so_switch, "switch cho", may, "máy")',
 '30 máy cần 2 switch 24 cổng (làm tròn lên): bước khảo sát số máy quyết định thiết bị phải mua.'))
after(S,'Đường truyền: chọn theo khoảng cách',EXP(c,T,'Ví dụ: chọn cáp theo khoảng cách',
 'Cáp xoắn đôi tới <b>100 m</b>; xa hơn dùng <b>cáp quang</b> hoặc thêm thiết bị.',
 'for m in [20, 95, 150, 800]:\n    print(m, "m ->", "cáp xoắn đôi" if m <= 100 else "cáp quang")',
 'Đoạn 150 m và 800 m vượt giới hạn 100 m của cáp xoắn đôi nên dùng cáp quang.'))
after(S,'Hub, switch, repeater và miền xung đột',EXP(c,T,'Ví dụ: số miền xung đột',
 'Hub: mọi cổng <b>cùng một miền xung đột</b>; switch: <b>mỗi cổng một miền</b>.',
 'cong = 8\nprint("hub: số miền xung đột =", 1)\nprint("switch: số miền xung đột =", cong)',
 'Switch tách mỗi cổng thành miền riêng nên các máy gửi dữ liệu cùng lúc mà không va chạm.'))
after(S,'Cấu trúc phân cấp',EXP(c,T,'Ví dụ: phân cấp lõi – phân phối – truy cập',
 'Mạng lớn chia ba tầng: <b>lõi (core)</b>, <b>phân phối</b>, <b>truy cập</b>.',
 'tang = {"lõi": "nối các toà nhà, tốc độ cao", "phân phối": "tập hợp các tầng truy cập", "truy cập": "nối máy người dùng"}\nfor t, v in tang.items():\n    print(t, "->", v)',
 'Chia tầng giúp mở rộng và quản lí; lỗi ở một tầng truy cập không ảnh hưởng toàn mạng.'))
after(S,'Mạng di động 2G đến 5G',EXP(c,T,'Ví dụ: thời gian tải một video qua các thế hệ',
 'Mỗi thế hệ mạng di động nhanh hơn nhiều: 2G (kb/s), 3G (Mb/s), 4G (hàng chục Mb/s), 5G (hàng trăm Mb/s).',
 'video_Mb = 800\ntoc_do = {"2G": 0.1, "3G": 4, "4G": 40, "5G": 400}   # Mb/s xấp xỉ\nfor g, v in toc_do.items():\n    print(g, round(video_Mb / v), "giây")',
 'Cùng một video 100 MB: 2G mất hơn hai giờ, 5G chỉ vài giây; tốc độ tăng khoảng 10 lần qua mỗi thế hệ.'))

mkdeck('m4b.html','Mạng 4B · Thiết kế mạng',S)

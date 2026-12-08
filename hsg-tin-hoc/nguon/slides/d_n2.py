# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_n2';B='NGHỀ 2'
S=[]
S.append(TITLE('TIN HỌC · NGHỀ 2','ĐẠO ĐỨC, PHÁP LUẬT<br>VÀ BẢN QUYỀN SỐ','Giao tiếp trên mạng, ứng xử nhân văn, bản quyền, giấy phép (thương mại, MIT/GPL, Creative Commons), dữ liệu cá nhân và dùng AI có trách nhiệm.',['nhân văn','bản quyền','giấy phép','dữ liệu cá nhân','trung thực']))
S.append(goals(c,B,['Nêu <b>ưu và nhược điểm</b> của giao tiếp trên mạng.','Ứng xử <b>nhân văn</b> khi gặp bắt nạt, tin giả.','Phân biệt <b>vi phạm</b> và <b>sử dụng hợp lệ</b> (trích dẫn, Creative Commons, mã nguồn mở).','Nêu nguyên tắc <b>thu thập dữ liệu cá nhân</b>.','Dùng <b>AI và mã nguồn</b> có trách nhiệm, ghi nguồn.'],['Giao tiếp trên mạng','Ứng xử nhân văn','Bản quyền và giấy phép','Dữ liệu cá nhân','Trách nhiệm nghề']))
S.append(S2(c,B+' · 1','Giao tiếp trong không gian mạng',card('Ưu và nhược điểm',T(tr('Ưu điểm','Nhược điểm',h=True)+tr('thuận tiện, nhanh','<b>thiếu tín hiệu phi ngôn ngữ</b> (nét mặt, giọng điệu)')+tr('<b>mở rộng quan hệ</b>, gặp người cùng sở thích','<b>nguy cơ lộ bảo mật và riêng tư</b>')+tr('công cụ đa dạng','thiếu kết nối cá nhân chặt chẽ; <b>phụ thuộc kĩ thuật</b>'))),KEY('Văn bản thiếu giọng điệu → <b>dễ hiểu sai</b>; hãy diễn đạt rõ ràng.')))
S.append(LT(c,B+' · 1','Hiểu sai tin nhắn','Hiểu sai <b>xảy ra cả khi nhắn văn bản bằng tiếng mẹ đẻ</b>, không riêng ngoại ngữ hay video.',['Diễn đạt <b>rõ ràng</b>, dùng biểu tượng cảm xúc khi phù hợp, hỏi lại khi chưa chắc.','Tin nhắn “đã viết bằng chữ” <b>vẫn có thể bị hiểu sai</b>.'],None,'',(KEY('Không bao giờ nói “văn bản thì không thể hiểu sai”.')),None,fs=20,dnt='Cách phòng tránh'))
S.append(LT(c,B+' · 2','Tính nhân văn trên mạng','<b>Phản hồi ý kiến trái chiều một cách tôn trọng</b>; <b>kiểm chứng tin</b> trước khi chia sẻ.',['Tôn trọng <b>danh dự</b> và <b>quyền riêng tư</b> của người khác: đăng ảnh bạn phải <b>xin phép</b>.'],None,'',(T(tr('Hành vi','Đánh giá',h=True)+tr('Chia sẻ ngay tin giật gân','<b>Sai</b>')+tr('Bình luận mỉa mai để câu lượt xem','<b>Sai</b>')+tr('Đăng ảnh bạn chưa hỏi ý kiến “cho vui”','<b>Sai</b>')+tr('Kiểm chứng rồi mới chia sẻ','<b>Đúng</b>'))),None,fs=20,dnt='Hành vi đúng'))
S.append(S2(c,B+' · 2','Khi bạn bị công kích trên mạng',card('Cách ứng xử',STEPS(['<b>Không công kích</b> lại, không chia sẻ, không “thích” bài công kích.','<b>Nhắn tin động viên</b> bạn.','<b>Báo người có trách nhiệm</b> (thầy cô, quản trị nền tảng).'])),KEY('Không tiếp tay cho hành vi tiêu cực: im lặng và “thích” bài công kích cũng là sai.')))
S.append(LT(c,B+' · 3','Bản quyền và trung thực','Nội dung số (bài viết, ảnh, mã nguồn) được <b>bảo hộ bản quyền</b>.',['<b>Vi phạm</b>: sao chép bài có bản quyền, <b>bỏ tên tác giả</b>, đăng như của mình; dùng ảnh bất kì tìm trên mạng.','<b>Hợp lệ</b>: trích dẫn <b>đoạn ngắn kèm nguồn đầy đủ</b>; chia sẻ <b>liên kết</b> tới bài gốc; dùng ảnh có giấy phép <b>Creative Commons</b> và ghi nguồn.'],None,'',(T(tr('Hành vi','Kết luận',h=True)+tr('Chia sẻ link bài gốc','hợp lệ')+tr('Ảnh CC + ghi nguồn','hợp lệ')+tr('Trích ngắn có nguồn','hợp lệ')+tr('Xoá tên tác giả rồi đăng','<b>vi phạm</b>'))),None,fs=20,dnt='Quyền tác giả'))
S.append(S2(c,B+' · 3','Giấy phép phần mềm và mã nguồn',card('Các loại giấy phép',T(tr('Loại','Cho phép',h=True)+tr('<b>Thương mại, độc quyền</b>','dùng theo điều khoản; <b>không</b> tự sửa, phân phối lại')+tr('<b>Nguồn mở</b> (MIT, GPL)','<b>dùng, sửa đổi, phân phối lại</b> mã nguồn theo điều kiện giấy phép')+tr('<b>Dùng thử</b>','giới hạn thời gian'))),KEY('Sao chép mã giấy phép hạn chế vào sản phẩm thương mại: <b>vi phạm bản quyền</b> dù đổi tên biến.')))
S.append(LT(c,B+' · 3','“Công khai trên mạng” có nghĩa là được dùng?','Mã nguồn công khai <b>vẫn được bảo hộ</b>; phải <b>tuân thủ giấy phép</b> của tác giả.',['Không hợp lệ chỉ vì <b>sản phẩm chưa có người mua</b> hay vì <b>đổi tên biến</b>.','Trung thực: <b>ghi rõ nguồn tài liệu, mã và ảnh</b> đã dùng; không nhận công sức của cả nhóm về mình.'],None,'',(KEY('<b>Công khai ≠ miễn phí dùng</b> không điều kiện.')),None,fs=20,dnt='Hiểu đúng'))
S.append(LT(c,B+' · 4','Dữ liệu cá nhân','Nguyên tắc: <b>mục đích rõ</b>, <b>có sự đồng ý</b>, <b>mức cần thiết</b>.',['Không thu càng nhiều càng tốt; không thông báo sau; <b>không bán</b> cho bên thứ ba.','Người quản trị dữ liệu: <b>bảo vệ thông tin cá nhân, cấp quyền tối thiểu</b>, vẫn phải <b>sao lưu</b>.'],None,'',(T(tr('Hành vi','Đúng?',h=True)+tr('Chia sẻ điểm học sinh cho bên quảng cáo','<b>Sai</b>')+tr('Cấp toàn quyền cho mọi giáo viên','<b>Sai</b> (quyền tối thiểu)')+tr('Đăng công khai dữ liệu khách hàng','<b>Sai</b>')+tr('Dùng đúng mục đích, bảo mật','<b>Đúng</b>'))),None,fs=20,dnt='Thu thập hợp pháp'))
S.append(LT(c,B+' · 5','Dùng AI sinh nội dung có trách nhiệm','<b>Kiểm chứng</b> với nguồn tin cậy; <b>ghi rõ phần có AI hỗ trợ</b> khi nộp bài.',['Không sao chép nguyên văn rồi nộp như của mình; không tin tuyệt đối.','Không đưa dữ liệu cá nhân nhạy cảm vào công cụ AI.'],None,'',(KEY('AI có thể <b>sai</b> và <b>bịa</b>; người dùng chịu trách nhiệm cuối cùng.')),None,fs=20,dnt='Biện pháp giảm rủi ro'))
S.append(SELF(c,B+' · 6','Tự kiểm tra 1: hành vi vi phạm','Hành vi nào vi phạm: chia sẻ link bài gốc; dùng ảnh Creative Commons ghi nguồn; trích đoạn ngắn có nguồn; sao chép bài, bỏ tên tác giả rồi đăng như của mình?','',P('Chỉ hành vi <b>cuối</b> là vi phạm đạo đức và pháp luật.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra 2: thu thập dữ liệu','Nguyên tắc ưu tiên khi thu thập thông tin người dùng hợp pháp?','',P('Thu thập <b>có mục đích rõ, có sự đồng ý, ở mức cần thiết</b>.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','(a) Mã nguồn công khai thì tự do dùng. (b) Đổi tên biến thì hết vi phạm. (c) Giấy phép MIT/GPL cho phép sửa và phân phối lại theo điều kiện. (d) Nhược điểm giao tiếp mạng: thiếu tín hiệu phi ngôn ngữ. (e) Thấy bạn bị công kích, nên chia sẻ bài để mọi người bình luận.','',P('(a) <b>Sai</b>.','(b) <b>Sai</b>.','(c) <b>Đúng</b>.','(d) <b>Đúng</b>.','(e) <b>Sai</b>.'),20))
S+=END(c,B,['Giao tiếp mạng: thuận tiện nhưng <b>thiếu phi ngôn ngữ</b>, rủi ro riêng tư.','Nhân văn: <b>kiểm chứng trước khi chia sẻ</b>, không công kích, giúp nạn nhân.','Bản quyền: <b>ghi nguồn</b>, trích ngắn hợp lệ, <b>không bỏ tên tác giả</b>.','Giấy phép: <b>nguồn mở</b> (MIT/GPL) cho sửa + phân phối theo điều kiện.','Dữ liệu cá nhân: <b>mục đích rõ, đồng ý, cần thiết</b>.'],[('Xoá tên tác giả','vi phạm'),('Ảnh CC + nguồn','hợp lệ'),('Dữ liệu cá nhân','mục đích, đồng ý, cần thiết'),('AI','kiểm chứng + ghi nguồn')],'Nghĩ công khai là được dùng; đổi tên biến hết vi phạm; nộp bài AI không ghi.',['<b>Luật An ninh mạng</b> và bảo vệ dữ liệu cá nhân.','<b>Creative Commons</b> các biến thể.','Tin giả (fake news).'],['<b>Fair use</b>.','<b>Copyleft</b> của GPL.','<b>GDPR</b>.'],
 [('Ảnh CC cần làm gì?',),('Nguyên tắc dữ liệu cá nhân?',),('GPL thuộc loại?',),('Nhược điểm chat văn bản?',),('Bài AI nộp cần?',)],
 [('<b>Ghi nguồn</b>.',),('<b>Mục đích, đồng ý, cần thiết</b>.',),('<b>Nguồn mở</b>.',),('<b>Thiếu phi ngôn ngữ</b>.',),('<b>Kiểm chứng và ghi chú AI</b>.',)],
 [('Mức 1. Kể 2 ưu điểm và 2 nhược điểm giao tiếp trên mạng.',),('Mức 1. Trích dẫn hợp lệ gồm gì?',),('Mức 2. Phân biệt giấy phép nguồn mở và thương mại.',),('Mức 2. Quản trị CSDL trường học cần chú ý gì?',),('Mức 3 (HSG). Dùng mã GPL vào sản phẩm thương mại: hợp lệ không?',),('Mức 3 (HSG). Nêu 3 quy tắc khi dùng AI làm bài.',)],
 [('Ưu: thuận tiện, mở rộng; nhược: thiếu phi ngôn ngữ, lộ riêng tư.',),('Đoạn ngắn, có nguồn đầy đủ.',),('Nguồn mở cho sửa, phân phối; thương mại thì không.',),('Quyền tối thiểu, bảo vệ dữ liệu, sao lưu.',),('Phải tuân thủ điều kiện giấy phép; không tự ý.',),('Kiểm chứng, ghi nguồn, không nộp nguyên văn.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Giao tiếp trong không gian mạng',EXP(c,T,'Ví dụ: kiểm tra nội dung trước khi đăng',
 'Trước khi đăng: kiểm tra <b>có xúc phạm ai không</b> và <b>có thông tin cá nhân của người khác không</b>.',
 'def nen_dang(xuc_pham, co_sdt_nguoi_khac):\n    return not xuc_pham and not co_sdt_nguoi_khac\nprint(nen_dang(False, False))\nprint(nen_dang(True, False))\nprint(nen_dang(False, True))',
 'Chỉ đăng khi cả hai điều kiện đều an toàn; vi phạm một điều là không nên đăng.'))
after(S,'Hiểu sai tin nhắn',EXP(c,T,'Ví dụ: cùng câu chữ, hiểu khác nhau',
 'Tin nhắn thiếu giọng điệu, nét mặt nên dễ <b>hiểu sai</b>; hãy hỏi lại.',
 'tin = "Ừ."\ncach_hieu = {"thân thiện": "đồng ý", "bực": "cụt ngủn, khó chịu"}\nfor g, y in cach_hieu.items():\n    print(repr(tin), "với giọng", g, "->", y)',
 'Một chữ "Ừ." có thể là đồng ý hoặc khó chịu; cần hỏi lại thay vì suy diễn.'))
after(S,'Tính nhân văn trên mạng',EXP(c,T,'Ví dụ: ứng xử văn minh trên mạng',
 'Ứng xử <b>văn minh</b>: tôn trọng, không lan truyền tin chưa kiểm chứng.',
 'hanh_dong = {"bình luận lịch sự": True, "chia sẻ tin chưa kiểm chứng": False, "chế giễu bạn": False}\nfor h, tot in hanh_dong.items():\n    print(h, "->", "nên" if tot else "không nên")',
 'Hai hành động sai đều có thể gây hại cho người khác dù chỉ là một cú nhấp chuột.'))
after(S,'Khi bạn bị công kích trên mạng',EXP(c,T,'Ví dụ: các bước khi bị công kích',
 'Khi bị công kích: <b>không đáp trả</b>, <b>lưu bằng chứng</b>, <b>chặn/báo cáo</b>, <b>báo người lớn</b>.',
 'for i, b in enumerate(["không đáp trả", "chụp màn hình lưu bằng chứng", "chặn và báo cáo tài khoản", "báo thầy cô hoặc người thân"], 1):\n    print(i, b)',
 'Lưu bằng chứng trước khi xoá giúp việc xử lí về sau có căn cứ.'))
after(S,'Bản quyền và trung thực',EXP(c,T,'Ví dụ: trích dẫn nguồn',
 'Dùng tác phẩm của người khác phải <b>ghi nguồn</b> và tuân thủ giấy phép.',
 'noi_dung = "Python là ngôn ngữ lập trình bậc cao."\nnguon = "Nguyễn A, Giáo trình Python, 2024"\nprint("Trích dẫn:", noi_dung, "(" + nguon + ")")',
 'Câu trích kèm nguồn là trung thực; để nguyên câu mà không ghi nguồn là sao chép.'))
after(S,'Giấy phép phần mềm và mã nguồn',EXP(c,T,'Ví dụ: phần mềm thương mại và nguồn mở',
 '<b>Phần mềm thương mại</b>: trả phí, không xem mã; <b>nguồn mở</b>: xem, sửa, phân phối theo giấy phép.',
 'pm = {"thương mại": {"trả phí": True, "xem mã nguồn": False}, "nguồn mở": {"trả phí": False, "xem mã nguồn": True}}\nfor loai, d in pm.items():\n    print(loai, d)',
 'Nguồn mở cho xem mã nhưng vẫn phải tuân thủ giấy phép (không phải muốn làm gì cũng được).'))
after(S,'“Công khai trên mạng” có nghĩa là được dùng?',EXP(c,T,'Ví dụ: công khai không có nghĩa là tự do sử dụng',
 'Tác phẩm đăng công khai vẫn <b>có bản quyền</b>; muốn dùng phải xem <b>giấy phép</b>.',
 'giay_phep = {"ảnh A": "CC BY (ghi tên tác giả)", "ảnh B": "bản quyền, cần xin phép"}\nfor a, g in giay_phep.items():\n    print(a, "->", g)',
 'Cả hai ảnh đều thấy trên mạng nhưng điều kiện dùng khác nhau; luôn kiểm tra giấy phép.'))
after(S,'Dữ liệu cá nhân',EXP(c,T,'Ví dụ: dữ liệu cá nhân nhạy cảm',
 '<b>Dữ liệu cá nhân</b>: họ tên, số điện thoại, địa chỉ, ảnh, tài khoản…; cần <b>bảo vệ</b> và chỉ chia sẻ khi cần.',
 'ho_so = {"ho_ten": "An", "so_dien_thoai": "0905123456", "so_thich": "đọc sách"}\nnhay_cam = {"so_dien_thoai"}\nprint({k: ("***" if k in nhay_cam else v) for k, v in ho_so.items()})',
 'Chỉ trường nhạy cảm bị che; chia sẻ công khai thì ẩn thông tin dễ bị lợi dụng.'))
after(S,'Dùng AI sinh nội dung có trách nhiệm',EXP(c,T,'Ví dụ: kiểm tra nội dung do AI sinh ra',
 'Nội dung AI sinh ra cần <b>kiểm chứng</b> và <b>ghi rõ</b> có dùng AI.',
 'cau_ai = "Hà Nội là thủ đô của Việt Nam."\nda_kiem_chung = True\nghi_ro_dung_ai = True\nprint("dùng được:", da_kiem_chung and ghi_ro_dung_ai)',
 'Chỉ dùng khi đã kiểm chứng thông tin và ghi rõ nguồn AI; AI có thể bịa thông tin.'))

mkdeck('n2.html','Nghề 2 · Đạo đức, pháp luật, bản quyền',S)

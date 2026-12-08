# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_a1';B='AI 1'
S=[]
S.append(TITLE('TIN HỌC · AI 1','TRÍ TUỆ NHÂN TẠO:<br>KHÁI NIỆM, ỨNG DỤNG, ĐẠO ĐỨC','AI là gì và không là gì; bốn khả năng đặc trưng; AI hẹp – AI tổng quát; AI tạo sinh; ứng dụng theo lĩnh vực; thiên lệch dữ liệu, ảo giác, quyền riêng tư và trách nhiệm.',['AI','4 khả năng','AI hẹp','AI tạo sinh','đạo đức']))
S.append(goals(c,B,['Phân biệt <b>AI</b> với <b>tự động hoá</b> thông thường.','Nhận ra <b>4 khả năng</b>: học, suy luận, nhận thức, hiểu ngôn ngữ (và giải quyết vấn đề).','Phân biệt <b>AI hẹp</b>, <b>AI tổng quát</b>, <b>AI tạo sinh</b>.','Nêu ứng dụng AI theo lĩnh vực: y tế, giáo dục, tài chính, giao thông…','Nhận diện rủi ro: <b>thiên lệch, ảo giác, quyền riêng tư, việc làm</b>.'],['AI và tự động hoá','Đặc trưng của AI','Các loại AI','Ứng dụng','Đạo đức và cảnh báo']))
S.append(LT(c,B+' · 1','AI khác tự động hoá ở đâu?','<b>Tự động hoá</b>: lặp lại <b>thao tác cố định</b> theo kịch bản (dây chuyền lắp ráp, ấm tự ngắt điện, guồng nước).',['<b>AI</b>: hệ thống có khả năng <b>học, suy luận, nhận thức, hiểu ngôn ngữ, giải quyết vấn đề mới</b>.','Có chạy trên máy tính hay có hình dạng robot <b>chưa đủ</b> để gọi là AI.'],None,'',(T(tr('Hệ thống','AI?',h=True)+tr('Gợi ý video học từ lịch sử xem','<b>Có</b> (học)')+tr('Dây chuyền lắp ráp cố định','Không')+tr('Ấm tự ngắt khi sôi (cảm nhiệt)','Không')+tr('Chatbot chỉ “gõ 1, gõ 2”','Không (kịch bản)'))+KEY('Hỏi: hệ thống có <b>học / suy luận từ dữ liệu</b> hay chỉ làm lại thao tác cố định?')),None,fs=20,dnt='Chìa khoá'))
S.append(S2(c,B+' · 1','Mốc lịch sử',card('Hai cột mốc',T(tr('Năm','Sự kiện',h=True)+tr('<b>1950</b>','Alan Turing đề xuất <b>phép thử Turing</b>: máy có hành vi giống người đến mức người hỏi không phân biệt được')+tr('<b>1956</b>','<b>Hội thảo Dartmouth</b>: thuật ngữ <b>“trí tuệ nhân tạo”</b> ra đời')+tr('2022','ChatGPT: bước đột phá của <b>AI tạo sinh</b>'))),KEY('Nhớ cặp: <b>1950 – Turing</b>; <b>1956 – Dartmouth</b>.')))
S.append(S2(c,B+' · 2','Năm khả năng đặc trưng của AI',card('Nhận ra qua ví dụ',T(tr('Khả năng','Ví dụ',h=True)+tr('<b>Học</b>','gợi ý video tự chỉnh theo thói quen xem')+tr('<b>Suy luận</b>','chẩn đoán y tế từ triệu chứng và tri thức bệnh lí')+tr('<b>Nhận thức</b>','xe tự lái dùng radar, camera thấy xe, biển báo')+tr('<b>Hiểu ngôn ngữ</b>','trợ lí ảo nghe và hiểu câu lệnh')+tr('<b>Giải quyết vấn đề</b>','dự báo thời tiết từ dữ liệu nhiều năm'))),KEY('Cảm biến → <b>nhận thức</b>; luật + tri thức → <b>suy luận</b>; dữ liệu mới → <b>học</b>.')))
S.append(LT(c,B+' · 2','Phân biệt khi một ví dụ có nhiều khả năng','“Bật điều hoà 26 độ”: trợ lí <b>hiểu ngôn ngữ</b> (nghe lệnh) và <b>giải quyết vấn đề</b> (làm đúng yêu cầu).',['Gợi ý video <b>tự điều chỉnh</b> khi người dùng bỏ qua: nhấn mạnh <b>học</b> từ phản hồi.','Xe tự lái: chủ yếu <b>nhận thức</b> (cảm biến), rồi mới đến suy luận.'],None,'',(KEY('Đọc kĩ <b>động từ</b> trong đề: “cảm nhận”, “rút kinh nghiệm”, “kết luận từ luật”.')),None,fs=20,dnt='Chọn khả năng “rõ nhất”'))
S.append(S2(c,B+' · 3','AI hẹp và AI tổng quát',card('Hai mức',T(tr('Loại','Đặc điểm',h=True)+tr('<b>AI hẹp (yếu)</b>','làm tốt <b>một nhiệm vụ cụ thể</b> (chơi cờ, nhận mặt, dịch)')+tr('<b>AI tổng quát (mạnh)</b>','trí tuệ <b>như con người</b>, tự học, thích nghi nhiều việc; <b>mục tiêu dài hạn</b>')),P('Mọi AI hiện nay, <b>kể cả ChatGPT</b>, vẫn là <b>AI hẹp</b>.')),KEY('Chương trình chỉ chơi cờ vua: <b>AI hẹp</b>, không phải AI tổng quát.')))
S.append(LT(c,B+' · 3','AI tạo sinh (Generative AI)','Mô hình <b>tự tạo nội dung mới</b>: văn bản, ảnh, âm thanh, mã.',['Ví dụ: <b>ChatGPT</b> (OpenAI) — đột phá 2022.','Chatbot chỉ trả lời theo <b>menu cố định</b> thì <b>không</b> phải tạo sinh.'],None,'',(T(tr('','Ưu điểm','Rủi ro',h=True)+tr('AI tạo sinh','nhanh, linh hoạt','<b>ảo giác</b>, sai, vi phạm bản quyền, lộ dữ liệu'))+KEY('<b>Ảo giác (hallucination)</b>: trả lời thuyết phục nhưng <b>không có thật</b>.')),None,fs=20,dnt='Tạo nội dung mới'))
S.append(S2(c,B+' · 4','Ứng dụng theo lĩnh vực',card('Bảng tóm tắt',T(tr('Lĩnh vực','Ứng dụng AI',h=True)+tr('Y tế','chẩn đoán từ ảnh, hệ chuyên gia')+tr('Giáo dục','học thông minh, <b>cá nhân hoá</b> nội dung, đánh giá')+tr('Tài chính','phân tích giao dịch, <b>phát hiện gian lận</b>')+tr('Giao thông','xe tự lái')+tr('Môi trường','<b>AIoT</b>: giám sát môi trường, biến đổi khí hậu'))),KEY('<b>AIoT</b> = AI + IoT (Internet vạn vật).')))
S.append(LT(c,B+' · 4','Hệ chuyên gia và học máy','<b>Hệ chuyên gia</b> ban đầu: dựa trên <b>luật suy diễn và tri thức</b> do chuyên gia nhập.',['Nhờ <b>học máy</b>, nhiều hệ chuyên gia <b>tự học luật từ dữ liệu</b>.','Không phải bị thay bằng bảng tính, và vẫn cần dữ liệu.'],None,'',(KEY('Học máy làm hệ chuyên gia <b>tự rút luật từ dữ liệu</b>.')),None,fs=20,dnt='Thay đổi theo thời gian'))
S.append(LT(c,B+' · 5','Thiên lệch dữ liệu','Mô hình nhận mặt kém với nhóm người ít xuất hiện trong dữ liệu huấn luyện: <b>thiên lệch dữ liệu</b>.',['Dữ liệu thiếu học sinh khá giỏi → dự đoán điểm lệch cho nhóm đó.','Cách giảm: <b>dữ liệu đa dạng, đại diện</b>; kiểm tra theo nhóm.'],None,'',(T(tr('Không phải nguyên nhân','Lí do',h=True)+tr('Đường truyền chậm','không liên quan độ công bằng')+tr('Lỗi cú pháp','lỗi chương trình, không phải thiên lệch')+tr('Xung đột tín hiệu mạng','chuyện của tầng mạng'))),None,fs=20,dnt='Dữ liệu quyết định công bằng'))
S.append(LT(c,B+' · 5','Quyền riêng tư, trách nhiệm, việc làm','<b>Kiểm chứng</b> kết quả, không tin tuyệt đối; <b>ghi nguồn</b>.',['<b>Bảo vệ dữ liệu cá nhân</b>: thu thập có mục đích, được đồng ý, bảo mật. Chatbot lưu tin nhắn phụ huynh → vấn đề dữ liệu cá nhân.','Xác định <b>ai chịu trách nhiệm</b>; AI <b>có thể ảnh hưởng việc làm</b>.'],None,'',(T(tr('Phát biểu','Đúng?',h=True)+tr('Dữ liệu em nhập chắc chắn không ai xem','<b>Sai</b>')+tr('AI tạo sinh không sao chép bản quyền','<b>Sai</b>')+tr('Chỉ cần tốc độ, bỏ qua đạo đức','<b>Sai</b>'))),None,fs=20,dnt='Khi dùng AI cần'))
S.append(SELF(c,B+' · 6','Tự kiểm tra 1: có phải AI?','Dây chuyền lắp ráp lặp lại cố định có phải AI không? Hệ thống gợi ý video học từ lịch sử xem thì sao?','',P('Dây chuyền: <b>tự động hoá</b>, không phải AI.','Gợi ý video: <b>AI</b>, thể hiện khả năng <b>học</b>.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra 2: xe tự lái','Xe dùng radar và camera phát hiện xe, biển báo, người đi bộ. Khả năng nào?','',P('<b>Nhận thức</b> (cảm nhận môi trường qua cảm biến).'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','(a) Chương trình chỉ chơi cờ vua là AI tổng quát. (b) Chatbot menu “gõ 1…” là AI tạo sinh. (c) AI tạo sinh luôn đúng. (d) Nhận mặt sai ở một nhóm có thể do dữ liệu thiếu đại diện. (e) AI tổng quát đã triển khai rộng rãi.','',P('(a) <b>Sai</b>: AI hẹp.','(b) <b>Sai</b>: kịch bản cố định.','(c) <b>Sai</b>: có ảo giác.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: vẫn là mục tiêu.'),20))
S+=END(c,B,['AI ≠ tự động hoá: AI <b>học / suy luận / nhận thức / hiểu ngôn ngữ</b>.','<b>1950 Turing</b>; <b>1956 Dartmouth</b>.','Mọi AI hiện nay là <b>AI hẹp</b>; tổng quát là mục tiêu.','AI tạo sinh tạo nội dung mới, có <b>ảo giác</b>.','Rủi ro: thiên lệch, riêng tư, trách nhiệm, việc làm.'],[('Hiểu lệnh tiếng nói','hiểu ngôn ngữ'),('Radar, camera','nhận thức'),('Chỉ chơi cờ','AI hẹp'),('Trích dẫn bịa','ảo giác')],'Gọi mọi phần mềm tự động là AI; coi ChatGPT là AI tổng quát; tin tuyệt đối vào AI.',['<b>Kiểm chứng</b> và ghi nguồn.','<b>Dữ liệu cá nhân</b>.','Bản quyền nội dung AI.'],['<b>Deepfake</b>.','<b>Explainable AI</b>.','Luật và quy tắc đạo đức AI.'],
 [('Năm phép thử Turing?',),('Thuật ngữ AI ra đời ở đâu?',),('Radar, camera thuộc khả năng?',),('Chỉ chơi cờ là loại?',),('Bịa trích dẫn gọi là gì?',)],
 [('<b>1950</b>.',),('<b>Hội thảo Dartmouth 1956</b>.',),('<b>Nhận thức</b>.',),('<b>AI hẹp</b>.',),('<b>Ảo giác</b>.',)],
 [('Mức 1. Ấm tự ngắt điện có phải AI không?',),('Mức 1. Kể 3 lĩnh vực ứng dụng AI.',),('Mức 2. Chẩn đoán y tế dùng khả năng nào? Vì sao?',),('Mức 2. Vì sao nhận mặt kém với một nhóm người?',),('Mức 3 (HSG). Phân biệt AI tạo sinh và chatbot theo kịch bản.',),('Mức 3 (HSG). Nêu 3 nguyên tắc dùng AI tạo sinh khi làm bài.',)],
 [('Không: tự động hoá.',),('Y tế, giáo dục, tài chính.',),('Suy luận: vận dụng tri thức để kết luận.',),('Dữ liệu huấn luyện thiên lệch.',),('Tạo sinh sinh nội dung mới; kịch bản chỉ chọn câu có sẵn.',),('Kiểm chứng, ghi nguồn, bảo vệ dữ liệu cá nhân.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'AI khác tự động hoá ở đâu?',EXP(c,T,'Ví dụ: quy tắc cố định và học từ dữ liệu',
 '<b>Tự động hoá</b> làm theo quy tắc <b>cố định</b>; <b>AI</b> <b>học từ dữ liệu</b> nên xử lí được trường hợp chưa có quy tắc.',
 'def tu_dong(nhiet_do):\n    return "bật quạt" if nhiet_do > 30 else "tắt quạt"\nprint(tu_dong(35), tu_dong(20))\n\n# AI học ngưỡng từ dữ liệu\nmau = [(22, "tắt"), (25, "tắt"), (32, "bật"), (36, "bật")]\nnguong = (max(t for t, v in mau if v == "tắt") + min(t for t, v in mau if v == "bật")) / 2\nprint("ngưỡng học được:", nguong)',
 'Quy tắc 30 độ do con người viết sẵn; ở ví dụ sau, ngưỡng 28,5 được rút ra từ dữ liệu: đó là điểm khác nhau cốt lõi.'))
after(S,'Mốc lịch sử',EXP(c,T,'Ví dụ: sắp xếp các mốc lịch sử AI',
 'Các mốc chính: <b>1956</b> thuật ngữ AI, <b>1997</b> Deep Blue thắng cờ vua, <b>2016</b> AlphaGo thắng cờ vây, <b>2022</b> AI tạo sinh phổ biến.',
 'moc = {2016: "AlphaGo", 1956: "thuật ngữ AI", 2022: "AI tạo sinh", 1997: "Deep Blue"}\nfor nam in sorted(moc):\n    print(nam, moc[nam])',
 'Sắp theo năm cho thấy tiến trình: từ khái niệm, đến thắng cờ vua, cờ vây, rồi AI tạo sinh.'))
after(S,'Năm khả năng đặc trưng của AI',EXP(c,T,'Ví dụ: nhận diện khả năng của AI',
 'Năm khả năng: <b>nhận thức, học, suy luận, hành động, ngôn ngữ</b>.',
 'viec = {"nhận ra mặt người": "nhận thức", "gợi ý phim theo sở thích": "học", "dịch văn bản": "ngôn ngữ", "xe tự lái rẽ phải": "hành động"}\nfor v, k in viec.items():\n    print(v, "->", k)',
 'Mỗi ví dụ nhấn một khả năng chính; một hệ thống thực tế thường kết hợp nhiều khả năng.'))
after(S,'Phân biệt khi một ví dụ có nhiều khả năng',EXP(c,T,'Ví dụ: một ví dụ nhiều khả năng',
 'Khi một ví dụ có nhiều khả năng, chọn khả năng <b>nổi bật nhất</b> theo đề.',
 'tro_ly = {"nghe giọng nói": "nhận thức", "hiểu câu hỏi": "ngôn ngữ", "đặt báo thức": "hành động"}\nprint("khả năng xuất hiện:", sorted(set(tro_ly.values())))\nprint("đề hỏi khả năng ngôn ngữ ->", [k for k, v in tro_ly.items() if v == "ngôn ngữ"])',
 'Trợ lí ảo có cả ba khả năng; đề hỏi "ngôn ngữ" thì chỉ chọn bước hiểu câu hỏi.'))
after(S,'AI hẹp và AI tổng quát',EXP(c,T,'Ví dụ: AI hẹp chỉ làm tốt một việc',
 '<b>AI hẹp</b> chỉ giải quyết <b>một nhiệm vụ</b>; <b>AI tổng quát</b> làm được nhiều việc như người (hiện chưa có).',
 'ai_hep = {"cờ vây": True, "dịch": False, "lái xe": False}\nprint("AI cờ vây dịch được không?", ai_hep["dịch"])',
 'Mọi AI đang dùng hiện nay đều là AI hẹp: giỏi cờ vây nhưng không tự dịch hay lái xe được.'))
after(S,'AI tạo sinh (Generative AI)',EXP(c,T,'Ví dụ: AI tạo sinh sinh ra nội dung mới',
 '<b>AI tạo sinh</b> tạo <b>nội dung mới</b> (văn bản, ảnh, âm thanh) dựa trên mẫu đã học.',
 'import random\nrandom.seed(3)\nmau = {"Hôm": ["nay"], "nay": ["trời", "em"], "trời": ["đẹp"], "em": ["học"], "học": ["Tin"]}\ntu = "Hôm"\nout = [tu]\nwhile tu in mau and len(out) < 5:\n    tu = random.choice(mau[tu]); out.append(tu)\nprint(" ".join(out))',
 'Mô hình chọn từ tiếp theo theo mẫu đã học nên câu sinh ra có thể khác nhau mỗi lần: AI tạo sinh thật phức tạp hơn nhưng cùng ý tưởng.'))
after(S,'Ứng dụng theo lĩnh vực',EXP(c,T,'Ví dụ: ứng dụng AI theo lĩnh vực',
 'AI ứng dụng trong y tế, giáo dục, giao thông, tài chính…',
 'ung_dung = {"y tế": "đọc ảnh X-quang", "giáo dục": "gợi ý bài tập", "giao thông": "xe tự lái", "tài chính": "phát hiện gian lận"}\nfor l, u in ung_dung.items():\n    print(l, "->", u)',
 'Mỗi lĩnh vực có một ứng dụng tiêu biểu để nhớ.'))
after(S,'Hệ chuyên gia và học máy',EXP(c,T,'Ví dụ: hệ chuyên gia dùng luật, học máy học từ dữ liệu',
 '<b>Hệ chuyên gia</b> dùng <b>luật do chuyên gia viết</b>; <b>học máy</b> tự <b>rút luật từ dữ liệu</b>.',
 'def he_chuyen_gia(sot, ho):\n    return "cúm" if sot and ho else "bình thường"\nprint(he_chuyen_gia(True, True))\nprint(he_chuyen_gia(True, False))',
 'Luật "sốt và ho → cúm" do con người viết; muốn thêm bệnh phải viết thêm luật. Học máy thì cần dữ liệu có nhãn.'))
after(S,'Thiên lệch dữ liệu',EXP(c,T,'Ví dụ: dữ liệu lệch cho kết quả lệch',
 'Nếu dữ liệu học <b>thiên lệch</b> thì mô hình cũng thiên lệch.',
 'du_lieu = ["nam"] * 90 + ["nu"] * 10\nprint("tỉ lệ nam trong dữ liệu:", du_lieu.count("nam") / len(du_lieu))\nprint("mô hình đoán 1 người bất kì là:", max(set(du_lieu), key=du_lieu.count))',
 'Dữ liệu 90% nam khiến mô hình luôn đoán "nam": công bằng cần dữ liệu đại diện đủ các nhóm.'))
after(S,'Quyền riêng tư, trách nhiệm, việc làm',EXP(c,T,'Ví dụ: che bớt dữ liệu cá nhân',
 'Bảo vệ <b>quyền riêng tư</b>: chỉ thu thập cần thiết và <b>ẩn danh</b> dữ liệu.',
 'sdt = "0905123456"\nan = sdt[:3] + "*" * 4 + sdt[-3:]\nprint(an)',
 'Chỉ giữ vài số đầu và cuối; người đọc không suy ra được số điện thoại thật.'))

mkdeck('a1.html','AI 1 · Khái niệm, ứng dụng, đạo đức',S)

# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_a4';B='AI 4'
def PR(tag,title,code,desc,note='',fs=19,ofs=22):
    o=RUN(code)
    return S2(c,B+' · '+tag,title,card('Ý chính',desc)+CODE(code,fs),RES(OUT(o,ofs),'Kết quả chạy Python thật')+(KEY(note) if note else ''))
S=[]
S.append(TITLE('TIN HỌC · AI 4','KHOA HỌC DỮ LIỆU<br>VÀ MÔ PHỎNG','Dữ liệu lớn và 3V, quy trình khoa học dữ liệu, thống kê mô tả, tương quan, làm sạch và chuẩn hoá dữ liệu, mô phỏng Monte Carlo (xúc xắc, ngày sinh, ước lượng π).',['3V','làm sạch','thống kê','tương quan','Monte Carlo']))
S.append(goals(c,B,['Nêu <b>3V</b> của dữ liệu lớn.','Mô tả <b>quy trình</b> khoa học dữ liệu; vai trò <b>làm sạch</b>.','Tính <b>trung bình, trung vị, yếu vị</b>; hiểu <b>ngoại lai</b>.','Tính <b>min-max</b> và <b>tương quan Pearson</b>.','Dùng <b>mô phỏng Monte Carlo</b>; sai số ∝ 1/√n.'],['Dữ liệu lớn','Làm sạch','Thống kê','Mô phỏng','Tự kiểm tra']))
S.append(S2(c,B+' · 1','Dữ liệu lớn và 3V',card('Ba chữ V',T(tr('V','Nghĩa',h=True)+tr('<b>Volume</b>','<b>khối lượng</b> rất lớn')+tr('<b>Velocity</b>','<b>tốc độ</b> sinh và xử lí nhanh')+tr('<b>Variety</b>','<b>đa dạng</b> (văn bản, ảnh, âm thanh, bảng)'))),KEY('3V = <b>khối lượng, tốc độ, đa dạng</b>; không phải ảnh–video–âm thanh.')))
S.append(S2(c,B+' · 1','Quy trình khoa học dữ liệu',card('Từ dữ liệu đến tri thức',STEPS(['<b>Thu thập</b> dữ liệu.','<b>Làm sạch</b> và chuẩn bị.','<b>Phân tích</b>, thống kê, trực quan hoá.','<b>Xây mô hình</b>, đánh giá.','<b>Diễn giải</b> và ra quyết định.'])),KEY('Chất lượng dữ liệu quyết định chất lượng kết luận: <b>rác vào → rác ra</b>.')))
S.append(S2(c,B+' · 2','Làm sạch dữ liệu',card('Xử lí cái gì?',T(tr('Vấn đề','Cách xử lí',h=True)+tr('<b>giá trị thiếu</b>','bỏ dòng, hoặc điền trung bình/trung vị')+tr('<b>trùng lặp</b>','xoá bản ghi trùng')+tr('<b>sai định dạng</b>','chuẩn hoá (ngày, đơn vị)')+tr('<b>ngoại lai</b>','kiểm tra rồi giữ/loại')),P('Làm sạch <b>không phải</b> mã hoá hay tăng dung lượng.')),KEY('Làm sạch = <b>giá trị thiếu, trùng lặp, sai định dạng</b>.')))
S.append(PR('2','Điền giá trị thiếu bằng trung bình',"tuoi=[12,None,18,None,30]\nco=[x for x in tuoi if x is not None]\ntb=sum(co)/len(co)\nprint('trung bình các ô có:',tb)\nprint([x if x is not None else tb for x in tuoi])",P('Chỉ lấy các ô <b>có giá trị</b>: (12+18+30)/3 = <b>20</b>.','Chia cho 5 (cả ô thiếu) là <b>sai</b>.'),'Đáp án: điền <b>20</b>.',20,24))
S.append(PR('2','Chuẩn hoá min-max',"x=[10,20,30,50]\nlo,hi=min(x),max(x)\nprint([ (v-lo)/(hi-lo) for v in x ])",P('(x − min)/(max − min) đưa về <b>[0; 1]</b>.','min=10, max=50, khoảng=40.'),'Đáp án: <b>0; 0,25; 0,5; 1</b>.',22,24))
S.append(PR('3','Ngoại lai và các số đo trung tâm',"import statistics as st\nd=[3,4,4,5,5,5,6,7,100]\nprint('trung bình',round(st.mean(d),2))\nprint('trung vị',st.median(d))\nprint('yếu vị',st.mode(d))\nprint('khoảng',max(d)-min(d))",P('Một ngoại lai <b>100</b> kéo trung bình lên ≈ <b>15,4</b>.','<b>Trung vị</b> (5) và <b>yếu vị</b> (5) gần như không đổi.'),'Có ngoại lai → dùng <b>trung vị</b>.',20,24))
S.append(PR('3','Tương quan Pearson',"import statistics as st\nx=[1,2,3,4,5]; y=[10,8,6,4,2]\nmx,my=st.mean(x),st.mean(y)\nr=sum((a-mx)*(b-my) for a,b in zip(x,y))/(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))**0.5\nprint('r =',round(r,3))",P('y = 12 − 2x: các điểm nằm trên đường thẳng dốc xuống → <b>r = −1</b>.','r ∈ [−1; 1]; <b>tương quan không chứng minh nhân quả</b>.'),'r = −1: tương quan nghịch hoàn hảo.',20,24))
S.append(LT(c,B+' · 4','Vì sao dùng mô phỏng?','<b>Tiết kiệm chi phí</b>, <b>tránh nguy hiểm</b>, <b>dễ lặp lại</b>, đổi tham số thoải mái.',['Mô phỏng chạy trên <b>mô hình gần đúng</b>: kết quả phụ thuộc chất lượng mô hình và tham số.','Không dành riêng cho trò chơi và <b>không cho kết quả chính xác tuyệt đối</b>.'],None,'',(KEY('<b>Monte Carlo</b>: dùng số ngẫu nhiên lặp rất nhiều lần để ước lượng.')),None,fs=20,dnt='Lợi ích'))
S.append(PR('4','Ít nhất một mặt 6 khi tung 3 xúc xắc',"import random\nprint('chính xác', round(1-(5/6)**3,4))\nrandom.seed(1)\nn=100000\nc=sum(1 for _ in range(n) if 6 in [random.randint(1,6) for _ in range(3)])\nprint('mô phỏng', c/n)",P('1 − (5/6)³ = 91/216 ≈ <b>0,421</b>.','Mô phỏng chỉ cho giá trị <b>xấp xỉ</b>; sai số cỡ <b>1/√n</b>.'),'Đáp án: ≈ 0,421.',18,24))
S.append(PR('4','Nghịch lí ngày sinh (23 người)',"p=1\nfor i in range(23): p*=(365-i)/365\nprint('ít nhất hai người trùng:',round(1-p,4))",P('Xác suất mọi ngày sinh khác nhau ≈ 0,4927.','Nên đáp số <b>≈ 50,7%</b>: trực giác thường đoán sai.'),'Đáp án: ≈ 50,7%.',22,24))
S.append(PR('4','Ước lượng π bằng Monte Carlo',"import random\nrandom.seed(2)\nn=200000\nin_=sum(1 for _ in range(n) if random.random()**2+random.random()**2<=1)\nprint('π ≈',4*in_/n)\nprint('giảm sai số 10 lần cần tăng n:',10**2,'lần')",P('Phần tư hình tròn bán kính 1 có diện tích π/4; hình vuông có diện tích 1.','<b>π ≈ 4 × (điểm trong) / (tổng điểm)</b>.','Sai số ∝ 1/√n → giảm 10 lần cần <b>100 lần</b> n.'),'Chính xác cao thì rất tốn thời gian.',18,24))
S.append(SELF(c,B+' · 5','Tự kiểm tra 1: 3V','Dữ liệu lớn có “3V”. Đó là những gì?','',P('<b>Volume</b> (khối lượng), <b>Velocity</b> (tốc độ), <b>Variety</b> (đa dạng).'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra 2: ngoại lai','Dãy 3,4,4,5,5,5,6,7,100. Số đo nào ít bị ngoại lai 100 làm lệch?','',P('<b>Trung vị (5)</b> và <b>yếu vị (5)</b>; trung bình bị kéo lên ≈ 15,4.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) Làm sạch dữ liệu là mã hoá dữ liệu. (b) Min-max đưa dữ liệu về [0;1]. (c) Mô phỏng cho kết quả chính xác tuyệt đối. (d) Muốn giảm sai số Monte Carlo 10 lần cần tăng n khoảng 100 lần. (e) Tương quan cao chứng minh nhân quả.','',P('(a) <b>Sai</b>.','(b) <b>Đúng</b>.','(c) <b>Sai</b>.','(d) <b>Đúng</b>.','(e) <b>Sai</b>.'),20))
S+=END(c,B,['<b>3V</b>: khối lượng, tốc độ, đa dạng.','Làm sạch: <b>thiếu, trùng, sai định dạng</b>.','Ngoại lai: dùng <b>trung vị</b>; điền thiếu: chia cho số ô <b>có giá trị</b>.','<b>Min-max</b> = (x−min)/(max−min); Pearson ∈ [−1,1].','Monte Carlo: sai số ∝ <b>1/√n</b>; π ≈ 4·trong/tổng.'],[('Ngoại lai 100','trung vị'),('Điền thiếu 12,18,30','20'),('3 xúc xắc ≥ một mặt 6','≈ 0,421'),('23 người trùng sinh','≈ 50,7%')],'Chia trung bình cho cả ô thiếu; tin tương quan là nhân quả; cho rằng mô phỏng tuyệt đối chính xác.',['<b>Chuẩn hoá z-score</b>.','<b>Trực quan hoá</b> bằng biểu đồ.','Mô phỏng hàng đợi, dịch bệnh.'],['<b>Bootstrap</b>.','<b>Big Data</b>: Hadoop, Spark.','<b>Dữ liệu thiếu ngẫu nhiên/không ngẫu nhiên</b>.'],
 [('3V gồm?',),('Số đo bền với ngoại lai?',),('Điền thiếu 12,18,30?',),('Xác suất 3 xúc xắc có 6?',),('Giảm sai số 10 lần?',)],
 [('<b>Khối lượng, tốc độ, đa dạng</b>.',),('<b>Trung vị</b>.',),('<b>20</b>.',),('<b>≈ 0,421</b>.',),('<b>Tăng n 100 lần</b>.',)],
 [('Mức 1. Làm sạch dữ liệu gồm gì?',),('Mức 1. Vì sao dùng mô phỏng?',),('Mức 2. Min-max cho 5, 15, 25.',),('Mức 2. Pearson với y = 2x + 1?',),('Mức 3 (HSG). Ước lượng π: viết công thức và nói sai số.',),('Mức 3 (HSG). Vì sao 23 người đã gần 50% trùng sinh?',)],
 [('Thiếu, trùng, sai định dạng.',),('Rẻ, an toàn, lặp lại.',),('0; 0,5; 1.',),('+1.',),('4·trong/tổng; sai số ∝ 1/√n.',),('Có 253 cặp người; xác suất khác nhau giảm nhanh.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Dữ liệu lớn và 3V',EXP(c,T,'Ví dụ: ba chữ V của dữ liệu lớn',
 'Dữ liệu lớn có <b>3V</b>: <b>Volume</b> (khối lượng), <b>Velocity</b> (tốc độ), <b>Variety</b> (đa dạng).',
 'vi_du = {"1 tỉ giao dịch mỗi ngày": "Volume", "tin nhắn đến liên tục theo giây": "Velocity", "văn bản, ảnh, video, cảm biến": "Variety"}\nfor v, k in vi_du.items():\n    print(v, "->", k)',
 'Mỗi ví dụ nhấn một chữ V: lượng, tốc độ, hay sự đa dạng của dữ liệu.'))
after(S,'Quy trình khoa học dữ liệu',EXP(c,T,'Ví dụ: các bước của quy trình',
 'Quy trình: <b>thu thập → làm sạch → khám phá → mô hình → đánh giá → triển khai</b>.',
 'buoc = ["thu thập", "làm sạch", "khám phá", "xây mô hình", "đánh giá", "triển khai"]\nfor i, b in enumerate(buoc, 1):\n    print(i, b)',
 'Làm sạch đứng trước mô hình: dữ liệu bẩn đưa vào mô hình thì kết quả cũng sai.'))
after(S,'Làm sạch dữ liệu',EXP(c,T,'Ví dụ: làm sạch dữ liệu',
 'Làm sạch: xử lí <b>giá trị thiếu</b>, <b>trùng lặp</b>, <b>ngoại lai</b>, sai định dạng.',
 'du_lieu = [8, None, 9, 9, 120, 7]\nbo_thieu = [x for x in du_lieu if x is not None]\nbo_trung = sorted(set(bo_thieu))\nsach = [x for x in bo_trung if x <= 10]\nprint(bo_thieu)\nprint(bo_trung)\nprint(sach)',
 'Bỏ giá trị thiếu (None), bỏ trùng, rồi loại 120 (điểm > 10 là ngoại lai/sai) còn [7, 8, 9].'))
after(S,'Vì sao dùng mô phỏng?',EXP(c,T,'Ví dụ: mô phỏng tung đồng xu',
 '<b>Mô phỏng</b> dùng máy tính chạy thử khi thí nghiệm thật quá đắt, nguy hiểm hoặc lâu.',
 'import random\nrandom.seed(5)\nn = 10000\nngua = sum(random.random() < 0.5 for _ in range(n))\nprint("tung", n, "lần, ngửa:", ngua, "tỉ lệ", ngua / n)',
 'Tung 10 000 lần chỉ mất vài miligiây; tỉ lệ ngửa xấp xỉ 0,5: mô phỏng cho kết quả gần đúng nhanh và rẻ.'))

mkdeck('a4.html','AI 4 · Khoa học dữ liệu và mô phỏng',S)

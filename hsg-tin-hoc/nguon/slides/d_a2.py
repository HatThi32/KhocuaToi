# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_a2';B='AI 2'
def PR(tag,title,code,desc,note='',fs=19,ofs=22):
    o=RUN(code)
    return S2(c,B+' · '+tag,title,card('Ý chính',desc)+CODE(code,fs),RES(OUT(o,ofs),'Kết quả chạy Python thật')+(KEY(note) if note else ''))
S=[]
S.append(TITLE('TIN HỌC · AI 2','HỌC MÁY CƠ BẢN','Ba kiểu học (có giám sát, không giám sát, tăng cường), dữ liệu có nhãn, thuật toán k-NN, hồi quy tuyến tính và phân cụm k-means; mọi phép tính đều chạy bằng Python.',['học máy','có nhãn','k-NN','hồi quy','k-means']))
S.append(goals(c,B,['Phân biệt học <b>có giám sát</b>, <b>không giám sát</b>, <b>tăng cường</b>.','Hiểu <b>đặc trưng</b> và <b>nhãn</b>; <b>phân loại</b> khác <b>hồi quy</b>.','Chạy tay <b>k-NN</b>; hiểu ảnh hưởng của <b>k</b>.','Tính <b>hồi quy tuyến tính</b> bằng bình phương tối thiểu.','Chạy một vòng <b>k-means</b>.'],['Các kiểu học','k-NN','Hồi quy','k-means','Tự kiểm tra']))
S.append(LT(c,B+' · 1','Học máy là gì?','<b>Học máy</b> (machine learning): chương trình <b>tự rút quy luật từ dữ liệu</b> thay vì được viết sẵn luật.',['Dữ liệu gồm <b>đặc trưng</b> (đầu vào) và có thể có <b>nhãn</b> (đáp án).','Giai đoạn: <b>huấn luyện</b> → <b>dự đoán</b> trên dữ liệu mới.'],None,'',(T(tr('Khái niệm','Ví dụ: dự đoán điểm thi',h=True)+tr('Đặc trưng','số giờ ôn')+tr('Nhãn','điểm thi')+tr('Mẫu','một học sinh'))+KEY('Một bảng dữ liệu = nhiều <b>mẫu</b>; mỗi mẫu có <b>đặc trưng</b> (+ nhãn).')),None,fs=20,dnt='Máy học từ dữ liệu'))
S.append(S2(c,B+' · 1','Ba kiểu học',card('Nhận ra qua dữ liệu',T(tr('Kiểu','Dấu hiệu',h=True)+tr('<b>Có giám sát</b>','mỗi mẫu <b>có nhãn</b> (10 000 ảnh gán “mèo/chó”)')+tr('<b>Không giám sát</b>','<b>không nhãn</b>; tìm cấu trúc ẩn, <b>phân cụm</b> khách hàng')+tr('<b>Tăng cường</b>','tác tử thử – nhận <b>phần thưởng</b> (tối đa hoá thưởng)'))),KEY('Có nhãn → giám sát; chia nhóm không nhãn → <b>không giám sát</b>.')))
S.append(LT(c,B+' · 1','Phân loại hay hồi quy?','<b>Phân loại</b>: nhãn là <b>lớp rời rạc</b> (mèo/chó, spam/không).',['<b>Hồi quy</b>: nhãn là <b>số liên tục</b> (điểm thi, giá nhà).','Cả hai đều là học <b>có giám sát</b>; <b>phân cụm</b> là không giám sát.'],None,'',(T(tr('Bài toán','Loại',h=True)+tr('Lọc thư rác','phân loại')+tr('Dự đoán điểm thi từ số giờ ôn','hồi quy')+tr('Chia khách thành nhóm','phân cụm'))),None,fs=20,dnt='Đầu ra quyết định'))
S.append(S2(c,B+' · 2','k-NN: bỏ phiếu theo láng giềng',card('Ý tưởng',STEPS(['Tính <b>khoảng cách</b> từ điểm mới tới mọi điểm huấn luyện (Euclid).','Chọn <b>k điểm gần nhất</b>.','<b>Bỏ phiếu đa số</b> nhãn của k điểm đó.']),P('k-NN <b>không có giai đoạn huấn luyện lâu</b>: chỉ lưu dữ liệu, tính khoảng cách khi dự đoán.')),KEY('Khoảng cách Euclid: <b>√((x₁−x₂)² + (y₁−y₂)²)</b>.')))
S.append(PR('2','Bài mẫu: dự đoán nhãn cho (4,4)',"import math\nA=[(1,1),(2,1),(1,2),(3,3)]\nB=[(6,5),(7,7),(6,6)]\npts=[(p,'A') for p in A]+[(p,'B') for p in B]\nq=(4,4)\nds=sorted((math.dist(p,q),l,p) for p,l in pts)\nfor d,l,p in ds[:4]: print(p,l,round(d,3))\nfor k in (1,3,7):\n    from collections import Counter\n    print('k=',k,Counter(l for _,l,_ in ds[:k]).most_common(1)[0][0])",P('Ba điểm gần nhất: (3,3) A, (6,5) B, (6,6) B.','<b>k=1</b> → A; <b>k=3</b> → B; <b>k=7</b> (toàn bộ) → A (4 A so với 3 B).'),'<b>Đổi k</b> có thể đổi kết quả.',16,22))
S.append(S2(c,B+' · 2','Chọn k thế nào?',card('Ảnh hưởng của k',T(tr('k','Hệ quả',h=True)+tr('<b>k = 1</b>','một điểm <b>nhiễu</b> gần nhất quyết định → dễ <b>quá khớp</b>')+tr('k lớn','mượt hơn, có thể bỏ sót chi tiết')+tr('k = số mẫu','luôn ra <b>lớp đa số</b>')),P('Thường chọn k <b>lẻ</b> để tránh hoà phiếu.')),KEY('k = 1 trên dữ liệu nhiễu: rủi ro <b>quá khớp</b>.')))
S.append(LT(c,B+' · 3','Hồi quy tuyến tính','Chọn <b>w, b</b> sao cho tổng bình phương sai số nhỏ nhất.',['<b>w = Σ(x−x̄)(y−ȳ) / Σ(x−x̄)²</b>; <b>b = ȳ − w·x̄</b>.'],None,'',(KEY('Điểm “kéo” (ngoại lai) làm <b>đổi độ dốc</b>.')),None,fs=20,dnt='Đường thẳng ŷ = w·x + b'))
S.append(PR('3','Bài mẫu: x = 1..5, y = 3; 5; 7; 9; 11,5',"xs=[1,2,3,4,5]; ys=[3,5,7,9,11.5]\nmx=sum(xs)/5; my=sum(ys)/5\nw=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)\nb=my-w*mx\nprint('w =',round(w,3),' b =',round(b,3))\nprint('y(6) =',round(w*6+b,2))",P('Điểm cuối 11,5 làm độ dốc <b>nhỉnh hơn 2,00</b>.','Dự đoán tại x = 6 khoảng <b>13,4</b>.'),'Đáp án: <b>w ≈ 2,10; y(6) ≈ 13,4</b>.',20,24))
S.append(S2(c,B+' · 4','k-means: phân cụm không nhãn',card('Hai bước lặp lại',STEPS(['<b>Gán</b> mỗi điểm vào cụm có <b>tâm gần nhất</b>.','<b>Cập nhật tâm</b> = trung bình toạ độ các điểm trong cụm.','Lặp đến khi tâm không đổi.']),P('Cần <b>chọn k</b> trước; kết quả phụ thuộc <b>tâm ban đầu</b>. Là học <b>không giám sát</b> vì không có nhãn.')),KEY('Tâm mới = <b>trung bình</b> từng toạ độ.')))
S.append(PR('4','Bài mẫu: k=2, tâm đầu (1,1) và (9,9)',"pts=[(1,1),(2,2),(1,3),(8,8),(9,7),(8,9)]\nc=[(1,1),(9,9)]\ncl=[[],[]]\nfor p in pts:\n    i=min((0,1),key=lambda j:(p[0]-c[j][0])**2+(p[1]-c[j][1])**2)\n    cl[i].append(p)\nnew=[(round(sum(x for x,_ in g)/len(g),2),round(sum(y for _,y in g)/len(g),2)) for g in cl]\nprint(cl)\nprint(new)",P('Ba điểm đầu thuộc cụm 1; ba điểm sau thuộc cụm 2.','Tâm mới: <b>(1,33; 2,00)</b> và <b>(8,33; 8,00)</b>.'),'Không nhầm thứ tự x, y.',17,22))
S.append(SELF(c,B+' · 5','Tự kiểm tra 1: loại học','Công ty có hàng triệu hồ sơ khách chưa gán nhãn, muốn tự chia nhóm. Dùng kiểu học nào?','',P('<b>Học không giám sát (phân cụm)</b>: không có nhãn.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra 2: k-NN','Với k = 1 trên dữ liệu nhiều nhiễu, rủi ro nào?','',P('<b>Quá khớp</b>: một điểm nhiễu gần nhất quyết định kết quả.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) k-NN cần giai đoạn huấn luyện lâu để xây công thức. (b) k = số mẫu huấn luyện: luôn dự đoán lớp đa số. (c) k-means là học có giám sát. (d) Hồi quy dự đoán nhãn rời rạc. (e) Dự đoán điểm thi từ số giờ ôn là học có giám sát.','',P('(a) <b>Sai</b>.','(b) <b>Đúng</b>.','(c) <b>Sai</b>: không giám sát.','(d) <b>Sai</b>: số liên tục.','(e) <b>Đúng</b>.'),20))
S+=END(c,B,['Có nhãn → <b>có giám sát</b>; không nhãn → <b>không giám sát</b>; thưởng → <b>tăng cường</b>.','Phân loại: lớp rời rạc; <b>hồi quy</b>: số liên tục.','<b>k-NN</b>: k điểm gần nhất, bỏ phiếu; k=1 dễ quá khớp.','Hồi quy: <b>w = Σ(x−x̄)(y−ȳ)/Σ(x−x̄)²</b>.','<b>k-means</b>: gán rồi cập nhật tâm = trung bình.'],[('Tâm mới','trung bình toạ độ'),('k = 1','dễ quá khớp'),('Chia nhóm không nhãn','k-means'),('Dự đoán số','hồi quy')],'Nhầm hồi quy với phân loại; tính tâm bằng tổng; chọn k bằng số mẫu.',['<b>Chuẩn hoá</b> đặc trưng trước k-NN.','<b>Khoảng cách</b> Manhattan.','Chọn k bằng kiểm định chéo.'],['<b>Cây quyết định</b>.','<b>Mạng nơ-ron</b>.','<b>Elbow method</b> cho k-means.'],
 [('Học có nhãn?',),('Học tối đa thưởng?',),('k-means thuộc loại?',),('Dự đoán điểm thi?',),('k-NN dự đoán theo?',)],
 [('<b>Có giám sát</b>.',),('<b>Tăng cường</b>.',),('<b>Không giám sát</b>.',),('<b>Hồi quy</b>.',),('<b>Đa số k láng giềng</b>.',)],
 [('Mức 1. Phân biệt đặc trưng và nhãn.',),('Mức 1. Lọc thư rác là phân loại hay hồi quy?',),('Mức 2. k-NN với k = 3 cho (4,4) ra nhãn gì?',),('Mức 2. Tính tâm mới của 3 điểm (1,1),(2,2),(1,3).',),('Mức 3 (HSG). Vì sao k = 1 dễ quá khớp?',),('Mức 3 (HSG). Hồi quy x=1..4, y=2,4,6,8: w, b?',)],
 [('Đặc trưng = đầu vào; nhãn = đáp án.',),('Phân loại.',),('B (hai trong ba láng giềng là B).',),('(1,33; 2,00).',),('Một điểm nhiễu quyết định.',),(RUN("xs=[1,2,3,4];ys=[2,4,6,8]\nmx=2.5;my=5\nw=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)\nprint('w =',w,'b =',my-w*mx)"),)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Học máy là gì?',EXP(c,T,'Ví dụ: máy học quy luật từ dữ liệu',
 '<b>Học máy</b>: máy <b>tự rút ra quy luật từ dữ liệu</b> thay vì được viết quy tắc cố định.',
 'x = [1, 2, 3, 4]\ny = [2, 4, 6, 8]\n# học hệ số k trong y = k * x\nk = sum(a * b for a, b in zip(x, y)) / sum(a * a for a in x)\nprint("k học được =", k)\nprint("dự đoán x = 10:", k * 10)',
 'Chưa ai bảo "y gấp đôi x" nhưng máy tìm ra k = 2 từ dữ liệu rồi dự đoán đúng 20.'))
after(S,'Ba kiểu học',EXP(c,T,'Ví dụ: ba kiểu học',
 'Học <b>có giám sát</b> (có nhãn), <b>không giám sát</b> (không nhãn), <b>tăng cường</b> (thưởng/phạt).',
 'kieu = {"phân loại thư rác (có nhãn)": "có giám sát", "gom khách hàng thành nhóm": "không giám sát", "robot học đi bằng thưởng": "tăng cường"}\nfor v, k in kieu.items():\n    print(v, "->", k)',
 'Dấu hiệu nhận biết: có nhãn → có giám sát; chỉ có dữ liệu thô → không giám sát; có phần thưởng → tăng cường.'))
after(S,'Phân loại hay hồi quy?',EXP(c,T,'Ví dụ: đầu ra là nhãn hay là số?',
 '<b>Phân loại</b>: đầu ra là <b>nhãn</b> (rời rạc); <b>hồi quy</b>: đầu ra là <b>số liên tục</b>.',
 'bai_toan = {"thư là rác hay không": "nhãn", "giá nhà (triệu đồng)": "số", "loại hoa": "nhãn", "nhiệt độ ngày mai": "số"}\nfor b, d in bai_toan.items():\n    print(b, "->", "phân loại" if d == "nhãn" else "hồi quy")',
 'Chỉ cần hỏi "đầu ra là gì?": nhãn thì phân loại, số thì hồi quy.'))
after(S,'k-NN: bỏ phiếu theo láng giềng',EXP(c,T,'Ví dụ: k-NN bỏ phiếu',
 '<b>k-NN</b>: tìm <b>k điểm gần nhất</b> rồi <b>bỏ phiếu</b> lấy nhãn nhiều nhất.',
 'import math\ndu_lieu = [((1, 1), "đỏ"), ((2, 1), "đỏ"), ((4, 5), "xanh"), ((5, 5), "xanh"), ((3, 3), "đỏ")]\np = (3.6, 4)\nds = sorted(du_lieu, key=lambda d: math.dist(d[0], p))\nfor d in ds[:3]:\n    print(d, round(math.dist(d[0], p), 2))\nnhan = [n for _, n in ds[:3]]\nprint("k = 3 ->", max(set(nhan), key=nhan.count))',
 'Ba láng giềng gần nhất gồm hai "xanh" và một "đỏ", nên điểm mới được xếp "xanh".'))
after(S,'Chọn k thế nào?',EXP(c,T,'Ví dụ: k khác nhau cho kết quả khác',
 'Chọn <b>k lẻ</b> để tránh hoà; k quá nhỏ dễ bị nhiễu, k quá lớn làm mờ ranh giới.',
 'import math\nd = [((1,1),"đỏ"),((2,1),"đỏ"),((4,5),"xanh"),((5,5),"xanh"),((3,3),"đỏ")]\np = (3.6, 4)\nds = sorted(d, key=lambda x: math.dist(x[0], p))\nfor k in (1, 3, 5):\n    nhan = [n for _, n in ds[:k]]\n    print("k =", k, "->", max(set(nhan), key=nhan.count))',
 'k = 1 theo láng giềng gần nhất (xanh); k = 5 là cả tập dữ liệu nên chỉ còn đa số "đỏ": kết quả đổi theo k.'))
after(S,'Hồi quy tuyến tính',EXP(c,T,'Ví dụ: hồi quy tuyến tính đơn giản',
 '<b>Hồi quy tuyến tính</b> tìm đường thẳng <b>y = a·x + b</b> khớp dữ liệu nhất để dự đoán số.',
 'x = [50, 60, 70, 80]        # diện tích m2\ny = [1.5, 1.8, 2.1, 2.4]    # giá tỉ đồng\nn = len(x)\nmx, my = sum(x) / n, sum(y) / n\na = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)\nb = my - a * mx\nprint("y =", round(a, 3), "* x +", round(b, 3))\nprint("dự đoán 100 m2:", round(a * 100 + b, 2), "tỉ")',
 'Mỗi m² tăng thêm 0,03 tỉ; từ đường thẳng này dự đoán nhà 100 m² giá 3,0 tỉ.'))
after(S,'k-means: phân cụm không nhãn',EXP(c,T,'Ví dụ: k-means gom nhóm',
 '<b>k-means</b> gom dữ liệu <b>không nhãn</b> thành k cụm bằng cách lặp: gán điểm về tâm gần nhất rồi tính lại tâm.',
 'import math\npts = [1, 2, 3, 10, 11, 12]\ntam = [1, 12]\nfor _ in range(2):\n    cum = {0: [], 1: []}\n    for p in pts:\n        cum[0 if abs(p - tam[0]) <= abs(p - tam[1]) else 1].append(p)\n    tam = [sum(cum[i]) / len(cum[i]) for i in (0, 1)]\n    print(cum, tam)',
 'Hai cụm {1,2,3} và {10,11,12} hình thành sau một lượt; các tâm 2 và 11 không đổi nên thuật toán hội tụ.'))

mkdeck('a2.html','AI 2 · Học máy cơ bản',S)

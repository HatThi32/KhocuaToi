# -*- coding: utf-8 -*-
exec(open('lib5.py',encoding='utf-8').read())
_card=card
def card(t,*a): return _card(t,''.join(a))
c='q_a3';B='AI 3'
def PR(tag,title,code,desc,note='',fs=19,ofs=22):
    o=RUN(code)
    return S2(c,B+' · '+tag,title,card('Ý chính',desc)+CODE(code,fs),RES(OUT(o,ofs),'Kết quả chạy Python thật')+(KEY(note) if note else ''))
S=[]
S.append(TITLE('TIN HỌC · AI 3','ĐÁNH GIÁ MÔ HÌNH,<br>QUÁ KHỚP','Chia dữ liệu huấn luyện – kiểm định – kiểm tra, quá khớp và chưa khớp, rò rỉ dữ liệu, ma trận nhầm lẫn, accuracy, precision, recall, F1 và bẫy dữ liệu mất cân bằng.',['train/test','quá khớp','rò rỉ','precision','recall']))
S.append(goals(c,B,['Giải thích vì sao <b>chia dữ liệu</b> thành 3 tập.','Nhận ra <b>quá khớp</b> và <b>chưa khớp</b> qua số liệu.','Nhận diện <b>rò rỉ dữ liệu</b>.','Đọc <b>ma trận nhầm lẫn</b>; tính <b>accuracy, precision, recall, F1</b>.','Hiểu bẫy <b>accuracy cao trên dữ liệu mất cân bằng</b>.'],['Chia dữ liệu','Quá khớp','Rò rỉ dữ liệu','Ma trận nhầm lẫn','Bẫy mất cân bằng']))
S.append(S2(c,B+' · 1','Vì sao phải chia dữ liệu?',card('Ba tập với ba vai trò',T(tr('Tập','Dùng để',h=True)+tr('<b>Huấn luyện</b>','mô hình <b>học</b>')+tr('<b>Kiểm định</b>','<b>chỉnh tham số</b> (ví dụ chọn k)')+tr('<b>Kiểm tra</b>','đánh giá cuối, <b>dữ liệu chưa thấy</b>'))),KEY('Mục đích: đo <b>khả năng tổng quát hoá</b> trên dữ liệu chưa thấy.')))
S.append(S2(c,B+' · 2','Quá khớp và chưa khớp',card('Đọc qua điểm số',T(tr('Huấn luyện','Kiểm tra','Kết luận',h=True)+tr('99%','62–70%','<b>quá khớp</b> (học thuộc)')+tr('thấp','thấp','<b>chưa khớp</b> (mô hình quá đơn giản)')+tr('cao','cao','tốt')),P('Hướng khắc phục quá khớp: <b>thêm dữ liệu</b>, <b>đơn giản hoá mô hình</b>, <b>kiểm định chéo</b>.')),KEY('Chênh lệch lớn giữa huấn luyện và kiểm tra là <b>dấu hiệu quá khớp</b>.')))
S.append(LT(c,B+' · 3','Rò rỉ dữ liệu','<b>Chuẩn hoá cả tập</b> (trung bình, độ lệch chuẩn tính trên cả huấn luyện lẫn kiểm tra) rồi mới chia → <b>rò rỉ</b>: kết quả <b>lạc quan</b>.',['Dùng <b>tập kiểm tra để chỉnh tham số</b> → đánh giá không khách quan.','Cách đúng: <b>chia trước</b>; tham số chuẩn hoá tính <b>chỉ trên tập huấn luyện</b>, rồi áp sang tập kiểm tra.'],None,'',(KEY('Quy tắc: <b>chia tập trước, xử lí sau</b>.')),None,fs=20,dnt='Thông tin kiểm tra lọt vào huấn luyện'))
S.append(S2(c,B+' · 4','Ma trận nhầm lẫn',card('Bốn ô',T(tr('','Dự đoán dương','Dự đoán âm',h=True)+tr('Thật dương','<b>TP</b>','<b>FN</b> (bỏ sót)')+tr('Thật âm','<b>FP</b> (báo nhầm)','<b>TN</b>')),P('<b>Dương</b> là lớp ta quan tâm (thư rác, bệnh).')),KEY('FN: dương thật bị <b>bỏ sót</b>; FP: âm thật bị <b>báo nhầm</b>.')))
S.append(S2(c,B+' · 4','Bốn chỉ số',card('Công thức',T(tr('Chỉ số','Công thức','Ý nghĩa',h=True)+tr('Accuracy','(TP+TN)/tổng','tỉ lệ đoán đúng')+tr('Precision','TP/(TP+FP)','trong số <b>báo dương</b>, bao nhiêu đúng')+tr('Recall','TP/(TP+FN)','trong số <b>dương thật</b>, bắt được bao nhiêu')+tr('F1','2PR/(P+R)','trung bình điều hoà'))),KEY('Recall = độ nhạy; <b>tỉ lệ âm tính giả = 1 − recall</b>.')))
S.append(PR('4','Bài mẫu: TP=40, FP=10, FN=20, TN=30',"TP,FP,FN,TN=40,10,20,30\nn=TP+FP+FN+TN\nP=TP/(TP+FP); R=TP/(TP+FN)\nprint('accuracy',(TP+TN)/n)\nprint('precision',P)\nprint('recall',round(R,3))\nprint('F1',round(2*P*R/(P+R),3))\nprint('bỏ sót',FN)",P('Accuracy = 70/100 = <b>70%</b>; precision = 40/50 = <b>80%</b>.','Recall = 40/60 ≈ <b>66,7%</b> (không phải 80%).','<b>20</b> thư rác bị bỏ sót (FN).'),'Đừng nhầm precision với recall.',17,22))
S.append(PR('4','Bài mẫu: 40 thư rác, báo 30, đúng 24',"TP=24; FP=30-24; FN=40-24; TN=100-TP-FP-FN\nprint('P',TP/30,'R',TP/40)\nprint('FN',FN,'TN',TN)\nprint('accuracy',(TP+TN)/100)",P('Precision = 24/30 = <b>0,8</b>; recall = 24/40 = <b>0,6</b>.','FN = 40 − 24 = <b>16</b>; TN = 54; accuracy = <b>0,78</b>.'),'Accuracy không bằng precision.',20,24))
S.append(PR('5','Bẫy: 95% âm tính, mô hình luôn đoán “âm”',"n=100; pos=5\nTP=0; FN=pos; TN=n-pos; FP=0\nprint('accuracy',(TP+TN)/n)\nprint('recall',TP/(TP+FN))\nprint('precision','không xác định (không báo dương nào)')",P('Accuracy = <b>95%</b> nhưng <b>recall = 0</b>: bỏ sót mọi ca dương.','Dữ liệu <b>mất cân bằng</b> → cần xét <b>precision, recall, F1</b>.'),'Đáp án: accuracy 95% nhưng recall lớp dương = 0.',19,24))
S.append(S2(c,B+' · 5','Chọn chỉ số theo bài toán',card('Cái giá của sai lầm',T(tr('Bài toán','Ưu tiên',h=True)+tr('Chẩn đoán bệnh hiểm','<b>recall</b> cao (đừng bỏ sót)')+tr('Lọc thư rác (không mất thư quan trọng)','<b>precision</b> cao')+tr('Cân bằng hai mặt','<b>F1</b>'))),KEY('Chọn chỉ số theo <b>hậu quả</b> của FN và FP.')))
S.append(SELF(c,B+' · 6','Tự kiểm tra 1: quá khớp','Mô hình 98% trên huấn luyện, 70% trên kiểm tra. Nguyên nhân thường gặp?','',P('<b>Quá khớp</b>: học thuộc dữ liệu huấn luyện, khó tổng quát hoá.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra 2: tính chỉ số','TP=24, FP=6, FN=16, TN=54. Tính precision, recall, accuracy.','',P('Precision = 24/30 = <b>0,8</b>; recall = 24/40 = <b>0,6</b>; accuracy = 78/100 = <b>0,78</b>.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','(a) Chuẩn hoá cả tập rồi chia là cách đúng. (b) Dùng tập kiểm tra chỉnh tham số giúp đánh giá khách quan. (c) Accuracy 95% luôn là mô hình tốt. (d) Recall = TP/(TP+FN). (e) 99% huấn luyện, 70% kiểm tra là dấu hiệu quá khớp.','',P('(a) <b>Sai</b>: rò rỉ.','(b) <b>Sai</b>: rò rỉ.','(c) <b>Sai</b>: xét mất cân bằng.','(d) <b>Đúng</b>.','(e) <b>Đúng</b>.'),20))
S+=END(c,B,['3 tập: <b>huấn luyện / kiểm định / kiểm tra</b>.','Huấn luyện cao, kiểm tra thấp = <b>quá khớp</b>.','<b>Chia trước</b>, chuẩn hoá chỉ trên huấn luyện (tránh rò rỉ).','Precision = TP/(TP+FP); recall = TP/(TP+FN); accuracy = (TP+TN)/n.','Dữ liệu mất cân bằng: accuracy <b>đánh lừa</b>.'],[('Bỏ sót dương thật','FN'),('Báo nhầm','FP'),('Tính tham số chuẩn hoá','chỉ trên huấn luyện'),('95% âm, luôn đoán âm','recall = 0')],'Nhầm precision và recall; chuẩn hoá trước khi chia; tin accuracy khi mất cân bằng.',['<b>Kiểm định chéo</b> k-fold.','<b>Đường cong ROC</b>.','<b>Regularization</b>.'],['<b>AUC</b>.','<b>Học từ dữ liệu mất cân bằng</b> (lấy mẫu lại).','<b>Learning curve</b>.'],
 [('Báo nhầm âm thành dương?',),('Bỏ sót dương thật?',),('Chỉ số khi không được bỏ sót?',),('Tránh rò rỉ bằng cách?',),('Chênh lệch lớn huấn luyện–kiểm tra?',)],
 [('<b>FP</b>.',),('<b>FN</b>.',),('<b>Recall</b>.',),('<b>Chia trước</b>.',),('<b>Quá khớp</b>.',)],
 [('Mức 1. Viết công thức precision và recall.',),('Mức 1. Vì sao cần tập kiểm tra riêng?',),('Mức 2. TP=40, FP=10, FN=20, TN=30: tính 4 chỉ số.',),('Mức 2. Nêu 3 cách giảm quá khớp.',),('Mức 3 (HSG). Dữ liệu 95% âm, mô hình đoán toàn âm: kết luận?',),('Mức 3 (HSG). Vì sao chuẩn hoá cả tập trước khi chia gây lạc quan?',)],
 [('P = TP/(TP+FP); R = TP/(TP+FN).',),('Đánh giá trên dữ liệu chưa thấy.',),('0,70; 0,80; 0,667; F1 ≈ 0,727.',),('Thêm dữ liệu, đơn giản hoá, kiểm định chéo.',),('Accuracy 95%, recall 0: vô dụng.',),('Thông tin tập kiểm tra ảnh hưởng huấn luyện.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Vì sao phải chia dữ liệu?',EXP(c,T,'Ví dụ: chia dữ liệu huấn luyện và kiểm tra',
 'Chia dữ liệu: <b>huấn luyện</b> (để học) và <b>kiểm tra</b> (để đánh giá trên dữ liệu <b>chưa thấy</b>).',
 'import random\nrandom.seed(0)\ndl = list(range(10))\nrandom.shuffle(dl)\nhuan_luyen, kiem_tra = dl[:8], dl[8:]\nprint(len(huan_luyen), len(kiem_tra))\nprint("giao nhau:", set(huan_luyen) & set(kiem_tra))',
 'Hai tập không giao nhau: mô hình không được "nhìn trước" đề kiểm tra nên điểm đánh giá đáng tin.'))
after(S,'Quá khớp và chưa khớp',EXP(c,T,'Ví dụ: học thuộc lòng là quá khớp',
 '<b>Quá khớp</b>: tốt trên dữ liệu huấn luyện nhưng <b>kém trên dữ liệu mới</b>. <b>Chưa khớp</b>: kém ở cả hai.',
 'hl = {1: "a", 2: "b", 3: "c"}            # học thuộc lòng\nkt = {4: "a", 5: "b"}\nhl_dung = sum(hl.get(k) == v for k, v in hl.items()) / len(hl)\nkt_dung = sum(hl.get(k) == v for k, v in kt.items()) / len(kt)\nprint("trên dữ liệu học:", hl_dung)\nprint("trên dữ liệu mới:", kt_dung)',
 'Học thuộc lòng được 100% trên dữ liệu học nhưng 0% trên dữ liệu mới: đó là dấu hiệu quá khớp.'))
after(S,'Rò rỉ dữ liệu',EXP(c,T,'Ví dụ: rò rỉ làm điểm số đẹp giả',
 '<b>Rò rỉ dữ liệu</b>: thông tin của tập kiểm tra lọt vào lúc huấn luyện làm điểm số <b>cao giả</b>.',
 'dl = [1, 2, 3, 4, 5]\nkiem_tra = [4, 5]\nhuan_luyen_dung = [1, 2, 3]\nhuan_luyen_ro = dl            # lẫn cả tập kiểm tra\nprint("sạch :", [x in huan_luyen_dung for x in kiem_tra])\nprint("rò rỉ:", [x in huan_luyen_ro for x in kiem_tra])',
 'Khi rò rỉ, mô hình "đã thấy" đề kiểm tra nên điểm gần tuyệt đối nhưng không phản ánh năng lực thật.'))
after(S,'Ma trận nhầm lẫn',EXP(c,T,'Ví dụ: lập ma trận nhầm lẫn',
 'Ma trận nhầm lẫn đếm <b>TP, FP, FN, TN</b>.',
 'that = [1, 1, 0, 0, 1, 0, 1, 0]\ndoan = [1, 0, 0, 1, 1, 0, 1, 0]\ntp = sum(t == 1 and d == 1 for t, d in zip(that, doan))\nfp = sum(t == 0 and d == 1 for t, d in zip(that, doan))\nfn = sum(t == 1 and d == 0 for t, d in zip(that, doan))\ntn = sum(t == 0 and d == 0 for t, d in zip(that, doan))\nprint("TP =", tp, "FP =", fp, "FN =", fn, "TN =", tn)',
 'TP là đoán đúng dương, FP đoán dương sai, FN bỏ sót, TN đoán đúng âm; bốn số cộng bằng 8 mẫu.'))
after(S,'Bốn chỉ số',EXP(c,T,'Ví dụ: Accuracy, Precision, Recall, F1',
 'Accuracy = (TP+TN)/tổng; Precision = TP/(TP+FP); Recall = TP/(TP+FN); F1 là trung bình điều hoà của Precision và Recall.',
 'tp, fp, fn, tn = 3, 1, 1, 3\nacc = (tp + tn) / (tp + fp + fn + tn)\nprec = tp / (tp + fp)\nrec = tp / (tp + fn)\nf1 = 2 * prec * rec / (prec + rec)\nprint(acc, prec, rec, f1)',
 'Với TP=3, FP=1, FN=1, TN=3 cả bốn chỉ số đều bằng 0,75.'))
after(S,'Chọn chỉ số theo bài toán',EXP(c,T,'Ví dụ: dữ liệu mất cân bằng làm Accuracy đánh lừa',
 'Khi một lớp rất hiếm, <b>Accuracy</b> có thể cao giả; cần <b>Recall/Precision/F1</b>.',
 'that = [0] * 95 + [1] * 5\ndoan = [0] * 100          # luôn đoán "không bệnh"\nacc = sum(t == d for t, d in zip(that, doan)) / 100\ntp = sum(t == 1 and d == 1 for t, d in zip(that, doan))\nrecall = tp / sum(that)\nprint("accuracy =", acc, "recall =", recall)',
 'Luôn đoán "không bệnh" cũng đúng 95% nhưng bỏ sót hết người bệnh (recall = 0): với bài toán y tế phải chọn Recall.'))

mkdeck('a3.html','AI 3 · Đánh giá mô hình, quá khớp',S)

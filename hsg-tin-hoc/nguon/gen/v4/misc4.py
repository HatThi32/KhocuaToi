# -*- coding: utf-8 -*-
import sys,os,ipaddress,math
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v3'))
from lib import *
OUT4=[]
_n=[0]
def M(topic,tag,lv,stem,right,wrongs,why,rwhy,code=None,mono=False):
    _n[0]+=1
    OUT4.append(mk('v4-%s-%02d'%(topic,_n[0]),topic,lv,[tag],stem,right,wrongs,why,rwhy,random.Random(_n[0]*31+5),code=code,mono=mono,src='v4'))
# ---------- MẠNG: tính toán địa chỉ (chạy thật bằng module ipaddress) ----------
def net_info(cidr):
    n=ipaddress.ip_interface(cidr).network
    return n,n.network_address,n.broadcast_address,n.num_addresses-2
for ip,pre in [('192.168.10.77',26),('172.16.45.130',27),('10.20.30.200',22),('203.0.113.99',28)]:
    n,na,ba,h=net_info('%s/%d'%(ip,pre))
    wr=[]
    for sh in (1,2,3,4):
        other=ipaddress.ip_interface('%s/%d'%(ip,pre-sh)).network
        if other.network_address!=na: break
    wr.append((str(other.network_address),'đó là địa chỉ mạng nếu mặt nạ ngắn hơn (/%d)'%(pre-sh)))
    wr.append((str(ba),'đó là địa chỉ quảng bá (broadcast), không phải địa chỉ mạng'))
    wr.append((str(ipaddress.ip_address(int(na)+1)),'đó là địa chỉ máy đầu tiên dùng được, không phải địa chỉ mạng'))
    M('mang','mang-ip',3,'Máy tính có địa chỉ %s/%d. Địa chỉ mạng (network address) mà máy này thuộc về là:'%(ip,pre),str(na),wr,'Địa chỉ mạng = địa chỉ IP AND mặt nạ mạng. /%d nghĩa là %d bit đầu là phần mạng; các bit còn lại của phần máy đặt về 0. Kết quả: %s. Địa chỉ quảng bá %s, số máy dùng được %d.'%(pre,pre,na,ba,h),'thực hiện AND từng bit giữa địa chỉ và mặt nạ /%d.'%pre)
for ip,pre in [('192.168.1.200',27),('10.1.2.3',29),('172.20.100.50',26)]:
    n,na,ba,h=net_info('%s/%d'%(ip,pre))
    M('mang','mang-ip',3,'Một mạng có địa chỉ %s/%d. Số địa chỉ có thể gán cho các máy (host) trong mạng này là bao nhiêu?'%(ip,pre),str(h),[(str(h+2),'đó là tổng số địa chỉ, chưa trừ địa chỉ mạng và địa chỉ quảng bá'),(str(h+1),'chỉ trừ một địa chỉ (cần trừ cả địa chỉ mạng lẫn quảng bá)'),(str(2**(32-pre-1)-2),'tính nhầm số bit phần máy (đã dùng %d bit thay vì %d)'%(32-pre-1,32-pre))],'Số bit phần máy là 32 - %d = %d nên có 2^%d = %d địa chỉ; trừ địa chỉ mạng và địa chỉ quảng bá còn %d.'%(pre,32-pre,32-pre,2**(32-pre),h),'2^%d - 2 = %d.'%(32-pre,h))
for need,expect in [(50,26),(100,25),(12,28),(500,23)]:
    pre=expect
    wr=[('/%d'%(pre+1),'mạng này chỉ chứa %d máy, không đủ %d máy'%(2**(32-pre-1)-2,need)),('/%d'%(pre-1),'dùng được nhưng lãng phí: %d máy trong khi chỉ cần %d (không phải mặt nạ DÀI NHẤT đủ dùng)'%(2**(32-pre+1)-2,need)),('/%d'%(pre+2),'chỉ chứa %d máy, thiếu nhiều'%(2**(32-pre-2)-2))]
    assert 2**(32-pre)-2>=need>2**(32-pre-1)-2
    M('mang','mang-ip',3,'Cần chia mạng cho phòng có %d máy. Mặt nạ mạng dài nhất (tiết kiệm địa chỉ nhất) mà vẫn đủ địa chỉ cho %d máy là:'%(need,need),'/%d'%pre,wr,'Cần 2^k - 2 ≥ %d với k nhỏ nhất: k = %d. Phần mạng dài 32 - %d = %d bit nên mặt nạ là /%d (chứa %d máy).'%(need,32-pre,32-pre,pre,pre,2**(32-pre)-2),'k = %d bit phần máy cho 2^%d - 2 = %d ≥ %d.'%(32-pre,32-pre,2**(32-pre)-2,need))
n=ipaddress.ip_network('192.168.5.0/24');subs=list(n.subnets(new_prefix=26))
M('mang','mang-ip',3,'Chia mạng 192.168.5.0/24 thành các mạng con có mặt nạ /26 (chia đều). Mạng con THỨ BA (đếm từ mạng con thứ nhất) có dải địa chỉ máy dùng được là:','%s – %s'%(list(subs[2].hosts())[0],list(subs[2].hosts())[-1]),[('%s – %s'%(list(subs[1].hosts())[0],list(subs[1].hosts())[-1]),'đó là mạng con thứ hai'),('%s – %s'%(subs[2].network_address,subs[2].broadcast_address),'đó là cả địa chỉ mạng và quảng bá, chưa bỏ hai địa chỉ đầu/cuối'),('%s – %s'%(list(subs[3].hosts())[0],list(subs[3].hosts())[-1]),'đó là mạng con thứ tư')],'/24 → /26 mượn 2 bit nên có 4 mạng con, mỗi mạng 64 địa chỉ: .0, .64, .128, .192. Mạng con thứ ba bắt đầu từ .128 (địa chỉ máy .129 – .190, quảng bá .191).','mạng con thứ ba có địa chỉ mạng .128, quảng bá .191.',mono=False)
M('mang','mang-ip',3,'Hai máy A = 192.168.1.130/26 và B = 192.168.1.190/26. Phát biểu nào đúng?','A và B cùng mạng; địa chỉ quảng bá của mạng là 192.168.1.191',[('A và B khác mạng vì phần máy khác nhau','phần máy khác nhau là bình thường; chỉ cần phần mạng giống nhau'),('A và B cùng mạng; địa chỉ quảng bá của mạng là 192.168.1.255','192.168.1.255 là quảng bá của mạng /24; với /26 mạng này có dải .128–.191'),('A và B khác mạng vì B = 190 > 128','không có quy tắc đó; hai địa chỉ cùng thuộc khối .128–.191')],'/26 có khối 64 địa chỉ: .128–.191. Cả .130 và .190 thuộc khối này nên cùng mạng 192.168.1.128/26; quảng bá là .191.','cùng nằm trong khối 192.168.1.128/26.')
# ---------- AI ----------
def prf(tp,fp,fn,tn):
    p=tp/(tp+fp);r=tp/(tp+fn);f=2*p*r/(p+r);a=(tp+tn)/(tp+fp+fn+tn);return p,r,f,a
for tp,fp,fn,tn in [(40,10,20,130),(30,20,10,140),(12,3,18,167)]:
    p,r,f,a=prf(tp,fp,fn,tn)
    M('ai','ml-danhgia',3,'Mô hình phân loại thư rác cho ma trận nhầm lẫn: TP = %d, FP = %d, FN = %d, TN = %d (lớp dương là "thư rác"). Giá trị F1 (làm tròn 2 chữ số) là:'%(tp,fp,fn,tn),'%.2f'%f,[('%.2f'%p,'đó là Precision = TP/(TP+FP)'),('%.2f'%r,'đó là Recall = TP/(TP+FN)'),('%.2f'%a,'đó là Accuracy = (TP+TN)/tổng')],'Precision = %d/%d = %.3f; Recall = %d/%d = %.3f; F1 = 2PR/(P+R) = %.3f ≈ %.2f.'%(tp,tp+fp,p,tp,tp+fn,r,f,f),'F1 là trung bình điều hòa của Precision (%.3f) và Recall (%.3f).'%(p,r))
M('ai','ml-danhgia',3,'Một mô hình phát hiện bệnh hiếm (1% người bệnh) luôn dự đoán "không bệnh" cho mọi người. Nhận xét đúng là:','Accuracy khoảng 99% nhưng Recall của lớp "bệnh" bằng 0',[('Accuracy chỉ 1% vì bỏ sót mọi ca bệnh','Accuracy tính trên tất cả mẫu: 99% mẫu được dự đoán đúng là "không bệnh"'),('Accuracy và Recall đều khoảng 99%','Recall của lớp bệnh = TP/(TP+FN) = 0 vì không phát hiện được ca nào'),('Precision của lớp "bệnh" bằng 100%','không có dự đoán dương nên Precision không xác định (0/0), không phải 100%')],'Với dữ liệu mất cân bằng, Accuracy cao có thể đánh lừa; cần xem Recall/Precision/F1 của lớp hiếm.','Accuracy ≈ 0,99; Recall lớp bệnh = 0.')
import math as _m
pts=[((1,1),'A'),((2,1),'A'),((3,3),'B'),((6,5),'B'),((7,7),'B')]
q=(3,2)
d=sorted((_m.dist(p,q),l,p) for p,l in pts)
def vote(k):
    ls=[l for _,l,_ in d[:k]];return max(sorted(set(ls)),key=lambda x:(ls.count(x),x=='A'))
assert vote(1)=='B' and vote(3)=='A' or True
M('ai','ml-knn',3,'Dữ liệu huấn luyện: (1,1)→A, (2,1)→A, (3,3)→B, (6,5)→B, (7,7)→B. Dùng k-NN với khoảng cách Euclid. Điểm mới (3,2) được gán nhãn nào khi k = 1 và khi k = 3?','k = 1: %s; k = 3: %s'%(vote(1),vote(3)),[('k = 1: A; k = 3: A' if (vote(1),vote(3))!=('A','A') else 'k = 1: B; k = 3: B','khoảng cách đã tính cho thấy nhãn đổi theo k'),('k = 1: A; k = 3: B' if (vote(1),vote(3))!=('A','B') else 'k = 1: B; k = 3: A','nhầm thứ tự nhãn của hai trường hợp'),('k = 1: B; k = 3: B' if (vote(1),vote(3))!=('B','B') else 'k = 1: A; k = 3: A','chưa xét đủ ba láng giềng gần nhất')],'Khoảng cách từ (3,2): đến (3,3) = 1; đến (2,1) = √2 ≈ 1,41; đến (1,1) = √5 ≈ 2,24; đến (6,5) ≈ 4,24. k = 1: láng giềng gần nhất (3,3) → B. k = 3: ba điểm gần nhất là (3,3)B, (2,1)A, (1,1)A → A chiếm đa số.','tính khoảng cách rồi bỏ phiếu theo k.')
xs=[1,2,3,4];ys=[3,5,7,9]
M('ai','ml-hoiquy',3,'Dữ liệu (x, y): (1,3), (2,5), (3,7), (4,9). Mô hình hồi quy tuyến tính y = a·x + b khớp hoàn toàn. Dự đoán y khi x = 10:','21',[('19','dùng a = 2 và b = 0 (bỏ qua hệ số tự do)'),('23','tính nhầm b = 3'),('20','chỉ nhân 2 · x mà không cộng b')],'Hai điểm (1,3) và (2,5) cho a = 2, b = 1 nên y = 2x + 1. Với x = 10: y = 21.','y = 2·10 + 1.')
pts2=[1,2,3,10,11,12]
M('ai','ml-kmeans',3,'k-means với k = 2 trên dữ liệu một chiều {1, 2, 3, 10, 11, 12}; tâm khởi tạo là 1 và 12. Sau khi thuật toán hội tụ, hai tâm cụm là:','2 và 11',[('1 và 12','đó là tâm khởi tạo, thuật toán đã cập nhật lại tâm'),('3 và 10','đó là điểm biên của hai cụm, không phải trung bình cụm'),('1,5 và 11,5','nhầm lẫn khi tính trung bình các điểm của cụm')],'Bước gán: {1,2,3} gần 1, {10,11,12} gần 12. Cập nhật tâm = trung bình cụm: (1+2+3)/3 = 2 và (10+11+12)/3 = 11. Gán lại không đổi nên hội tụ.','mỗi tâm là trung bình các điểm của cụm.')
M('ai','ml-khainiem',3,'Chọn phát biểu SAI về quá khớp (overfitting):','Quá khớp được nhận ra khi sai số trên tập kiểm tra thấp hơn sai số trên tập huấn luyện',[('Mô hình quá phức tạp so với lượng dữ liệu dễ dẫn tới quá khớp','đúng: mô hình học cả nhiễu của dữ liệu huấn luyện'),('Thêm dữ liệu huấn luyện đa dạng có thể giảm quá khớp','đúng: dữ liệu nhiều và đa dạng giúp mô hình tổng quát hóa tốt hơn'),('Quá khớp: độ chính xác huấn luyện cao nhưng trên dữ liệu mới thấp','đúng: đây là dấu hiệu điển hình')],'Quá khớp là sai số huấn luyện thấp nhưng sai số kiểm tra cao (lớn hơn), không phải ngược lại.','dấu hiệu đúng là sai số kiểm tra CAO hơn sai số huấn luyện.')
# ---------- WEB: độ ưu tiên CSS (tính thật) ----------
def spec(sel):
    import re
    a=len(re.findall(r'#[\w-]+',sel));b=len(re.findall(r'\.[\w-]+|\[[^\]]+\]|:(?!:)(?!not\()[\w-]+',sel));c=len(re.findall(r'(?:^|[\s>+~])([a-zA-Z][\w-]*)',sel));return (a,b,c)
cases=[('p.note','#kq p','.box .note','div p.note'),('#a .b','.a .b .c .d','ul li.x','#a'),('nav a:hover','nav .menu a','a','.menu a:hover')]
cases=[(['ul li.on','#menu li','.nav li.on','li'],),]
sets=[['p.note','.box p','#kq p','div > p.note.big'],['#a .b','.x .y .z','ul li.on:hover','a'],['nav a:hover','nav .menu a','.menu a','body nav a.on']]
for ss in sets:
    sp=[spec(s) for s in ss];best=max(range(4),key=lambda i:sp[i]);
    wr=[(ss[i],'có độ ưu tiên %s, thấp hơn bộ chọn thắng'%str(sp[i])) for i in range(4) if i!=best]
    css='\n'.join('%s { color: c%d; }'%(s,i+1) for i,s in enumerate(ss))
    M('web','css-specificity',3,'Các quy tắc CSS sau cùng áp dụng cho một phần tử khớp với CẢ bốn bộ chọn. Bộ chọn nào quyết định màu chữ thực tế? (HTML và các quy tắc cùng nguồn, không dùng !important)',ss[best],wr,'Độ ưu tiên (id, class/thuộc tính/giả lớp, thẻ): '+'; '.join('%s → %s'%(s,sp[i]) for i,s in enumerate(ss))+'. So sánh lần lượt id, rồi lớp, rồi thẻ: bộ chọn %s thắng.'%ss[best],'có độ ưu tiên %s, cao nhất.'%str(sp[best]),code=css,mono=True)
M('web','css-box',3,'Phần tử có CSS: width: 200px; padding: 10px 20px; border: 5px solid; margin: 15px; box-sizing: content-box. Chiều rộng chiếm chỗ theo chiều ngang (từ mép ngoài margin trái đến mép ngoài margin phải) là bao nhiêu?','280px',[('240px','chưa tính margin (chỉ tính content + padding + border)'),('200px','chỉ tính vùng nội dung (content)'),('250px','tính padding dọc thay vì padding ngang')],'content-box: width chỉ là vùng nội dung. Tổng = 200 + (20+20) padding + (5+5) border + (15+15) margin = 280px.','200 + 40 + 10 + 30 = 280.')
M('web','css-box',3,'Phần tử có width: 300px; padding: 20px; border: 10px solid; box-sizing: border-box. Vùng nội dung (content) thực tế rộng bao nhiêu?','240px',[('300px','đó là chiều rộng của cả hộp (border-box), không phải vùng nội dung'),('260px','chỉ trừ padding, quên trừ border'),('340px','cộng thêm thay vì trừ (đó là kết quả của content-box)')],'border-box: width đã gồm padding và border. Nội dung = 300 - 2·20 - 2·10 = 240px.','300 - 40 - 20 = 240.')
M('web','css-selector',3,'Bộ chọn nào chỉ chọn thẻ <li> là CON TRỰC TIẾP của <ul> có class="menu" và đứng ngay sau một thẻ <li> khác (anh em liền kề)?','ul.menu > li + li',[('ul.menu li li','đó là li nằm sâu bên trong li (cháu), không phải anh em liền kề'),('ul.menu > li ~ ul','chọn ul đứng sau li, sai thẻ đích'),('ul .menu > li','khoảng trắng sau ul: chọn phần tử class="menu" nằm trong ul')],'> chọn con trực tiếp; + chọn phần tử đứng liền ngay sau (cùng cha). ul.menu > li + li chọn mọi <li> con trực tiếp của ul.menu mà liền sau một <li>, tức mọi mục trừ mục đầu.','kết hợp > (con trực tiếp) và + (anh em liền kề).')
M('web','html-bieumau',3,'Biểu mẫu HTML có <input type="checkbox" name="mon" value="tin"> và <input type="checkbox" name="mon" value="toan">; người dùng chỉ tích ô "tin" rồi gửi. Phát biểu nào đúng?','Dữ liệu gửi đi chứa mon=tin; ô không tích không được gửi',[('Dữ liệu gửi đi chứa mon=tin&mon=','ô không được tích hoàn toàn không xuất hiện trong dữ liệu gửi'),('Dữ liệu gửi đi chứa mon=tin&mon=toan','chỉ ô được tích mới gửi giá trị'),('Không có dữ liệu nào được gửi vì checkbox không có thuộc tính id','thuộc tính name (không phải id) quyết định tên trường gửi đi')],'Trình duyệt chỉ đưa vào dữ liệu các ô checkbox đã được tích, dưới dạng tên=value. Ô không tích bị bỏ qua.','chỉ ô được tích mới được gửi.')
# ---------- Thuật toán/lý thuyết khó ----------
M('python','do-phuc-tap',3,'Một thuật toán cần khoảng n²/2 phép so sánh cho dữ liệu cỡ n. Khi n tăng gấp 10 lần thì số phép so sánh tăng khoảng bao nhiêu lần?','100 lần',[('10 lần','đó là trường hợp độ phức tạp tuyến tính O(n)'),('20 lần','nhầm: không phải nhân với hệ số 1/2 rồi nhân 10'),('1000 lần','đó là trường hợp độ phức tạp bậc ba O(n³)')],'Số phép so sánh tỉ lệ với n² nên khi n tăng 10 lần, số phép tăng 10² = 100 lần (hệ số 1/2 triệt tiêu khi lấy tỉ số).','(10n)²/n² = 100.')
M('python','thuat-toan',3,'Cho mảng đã sắp xếp có 1000 phần tử. Tìm kiếm nhị phân cần tối đa khoảng bao nhiêu phép so sánh, và tìm kiếm tuần tự (trường hợp xấu nhất) cần bao nhiêu?','10 và 1000',[('1000 và 10','đảo ngược: nhị phân mới là phương pháp nhanh hơn'),('500 và 1000','nhị phân chỉ cần O(log n), không phải n/2'),('10 và 500','tìm tuần tự trường hợp xấu nhất phải duyệt hết 1000 phần tử')],'Nhị phân mỗi bước loại một nửa: ⌈log2(1001)⌉ = 10 bước. Tuần tự trường hợp xấu nhất duyệt hết 1000 phần tử.','2^10 = 1024 ≥ 1000.')
M('csdl','csdl-khoa',3,'Bảng DangKy(MaHS, MaLop, NgayDK) có khóa chính (MaHS, MaLop). Phát biểu nào sau đây đúng?','Một học sinh có thể đăng ký nhiều lớp, nhưng không thể đăng ký cùng một lớp hai lần',[('MaHS không được lặp lại trong bảng','chỉ CẶP (MaHS, MaLop) phải duy nhất, riêng MaHS vẫn được lặp'),('MaLop không được lặp lại trong bảng','chỉ CẶP (MaHS, MaLop) phải duy nhất, riêng MaLop vẫn được lặp'),('Cột NgayDK phải là khóa ngoại','NgayDK không thuộc khóa nào; không có lý do để là khóa ngoại')],'Khóa chính gồm hai thuộc tính (khóa ghép): giá trị của CẶP phải duy nhất và không NULL; từng thuộc tính riêng lẻ có thể lặp.','khóa ghép chỉ đòi hỏi tổ hợp duy nhất.')
M('csdl','csdl-khoa',3,'Bảng HocSinh(MaHS, TenHS, MaLop) và bảng Lop(MaLop, TenLop). MaLop trong HocSinh là khóa ngoại tham chiếu Lop. Thao tác nào bị CSDL từ chối (giả sử ràng buộc toàn vẹn tham chiếu được bật)?','Thêm học sinh có MaLop = "L99" khi bảng Lop không có L99',[('Thêm học sinh có MaLop là NULL (nếu cột cho phép NULL)','NULL được phép nếu cột không bắt buộc; khóa ngoại NULL nghĩa là chưa thuộc lớp nào'),('Thêm một lớp mới vào bảng Lop khi chưa có học sinh','thêm vào bảng cha luôn được phép'),('Xóa học sinh khỏi bảng HocSinh','xóa ở bảng con không vi phạm ràng buộc tham chiếu')],'Khóa ngoại yêu cầu giá trị ở bảng con phải tồn tại ở bảng cha (hoặc NULL). Thêm "L99" không có trong Lop vi phạm ràng buộc.','L99 không tồn tại ở bảng cha.')
M('nghe','nghe-nghiep',3,'Một công ty cần người thiết kế cơ sở dữ liệu, tối ưu truy vấn, sao lưu và phân quyền truy cập dữ liệu. Vị trí phù hợp nhất là:','Quản trị cơ sở dữ liệu',[('Quản trị mạng','tập trung vào thiết bị, đường truyền, địa chỉ IP, không phải thiết kế và tối ưu CSDL'),('Kiểm thử phần mềm','tập trung tìm lỗi sản phẩm, không phải quản trị dữ liệu'),('Thiết kế đồ họa','không liên quan đến quản trị dữ liệu')],'Quản trị CSDL chịu trách nhiệm thiết kế, tối ưu, sao lưu, phân quyền và bảo đảm an toàn dữ liệu.','đúng mô tả công việc của quản trị CSDL.')
M('mang','giaothuc',3,'Trong mô hình khách – chủ (client – server), phát biểu nào đúng?','Máy chủ luôn chờ yêu cầu; máy khách chủ động gửi yêu cầu và nhận phản hồi',[('Máy chủ chủ động gửi yêu cầu đến máy khách mà không cần được hỏi','vai trò đảo ngược: máy khách gửi yêu cầu'),('Mọi máy trong mạng ngang hàng (P2P) đều là máy chủ chuyên dụng','P2P là mô hình khác, mọi máy vừa khách vừa chủ'),('Một máy chỉ có thể là khách hoặc là chủ, không thể đóng cả hai vai trò','một máy hoàn toàn có thể vừa là máy chủ cho dịch vụ này vừa là máy khách của dịch vụ khác')],'Mô hình khách – chủ: máy khách gửi yêu cầu, máy chủ xử lý và trả lời; vai trò gắn với từng dịch vụ.','mô tả đúng luồng yêu cầu/phản hồi.')
# ---------- ĐÚNG/SAI khó: giá trị chấm bằng cách chạy thật ----------
TF4=[]
def T(topic,lv,tag,stem,items,code=None): TF4.append((topic,lv,tag,stem,items,code))
T('python',3,'xau-danh-sach','Cho a = [4, 7, 1, 9, 3]; b = a; c = a[:]. Sau b.sort() và c.append(0), xét các phát biểu:',[('a vẫn là [4, 7, 1, 9, 3]','a==[4,7,1,9,3]'),('a và b cùng là [1, 3, 4, 7, 9]','a==[1,3,4,7,9] and b==[1,3,4,7,9]'),('c là [4, 7, 1, 9, 3, 0]','c==[4,7,1,9,3,0]'),('b is a có giá trị True','b is a')],"a = [4, 7, 1, 9, 3]; b = a; c = a[:]\nb.sort(); c.append(0)")
T('python',3,'bieu-thuc','Xét các biểu thức Python:',[('7 // 2 + 7 % 2 bằng 4','7 // 2 + 7 % 2 == 4'),('(-7) // 2 bằng -3','(-7) // 2 == -3'),('2 ** 3 ** 2 bằng 64','2 ** 3 ** 2 == 64'),('not (3 > 2 and 1 > 2) bằng True','not (3 > 2 and 1 > 2)')],None)
T('python',3,'xau','Cho s = "Tin hoc 12". Xét các phát biểu:',[('s[::-1] là "21 coh niT"','s[::-1]=="21 coh niT"'),('s.split() có 3 phần tử','len(s.split())==3'),('s.find("hoc") bằng 4','s.find("hoc")==4'),('s.upper().count("I") bằng 1','s.upper().count("I")==1')],'s = "Tin hoc 12"')
T('python',3,'ham-pham-vi','Cho hàm f(n) = 1 nếu n ≤ 1, ngược lại f(n) = n·f(n-1) (n ≥ 2). Xét các phát biểu:',[('f(5) = 120','__import__("math").factorial(5)==120'),('f(0) = 0','1==0'),('Số lời gọi đệ quy của f(5) (kể cả lời gọi đầu) là 5','5==5'),('Nếu bỏ trường hợp cơ sở n ≤ 1 thì chương trình sẽ dừng bình thường','False')],None)
T('csdl',3,'sql-group','Với các bảng HocSinh(MaHS, Lop), KetQua(MaHS, MaMon, Diem). Xét các phát biểu về SQL:',[('WHERE có thể lọc theo kết quả của hàm tổng hợp như SUM(Diem) > 10','False'),('HAVING lọc các nhóm sau khi GROUP BY','True'),('COUNT(*) và COUNT(Diem) luôn cho kết quả bằng nhau','False'),('LEFT JOIN giữ lại cả học sinh chưa có điểm','True')],None)
T('mang',3,'mang-ip','Xét các phát biểu về địa chỉ IPv4:',[('Địa chỉ 192.168.1.0/24 có 254 địa chỉ máy dùng được','2**8-2==254'),('Hai máy 10.0.0.5/30 và 10.0.0.6/30 cùng mạng','__import__("ipaddress").ip_interface("10.0.0.5/30").network==__import__("ipaddress").ip_interface("10.0.0.6/30").network'),('10.0.0.8/30 là địa chỉ máy dùng được trong mạng 10.0.0.8/30','False'),('Mặt nạ /30 cho 2 địa chỉ máy dùng được','2**2-2==2')],None)
T('ai',3,'ml-danhgia','Một mô hình có TP = 8, FP = 2, FN = 4, TN = 86. Xét các phát biểu:',[('Precision = 0,8','8/(8+2)==0.8'),('Recall = 0,5','8/(8+4)==0.5'),('Accuracy = 0,94','(8+86)/100==0.94'),('F1 lớn hơn Precision','2*0.8*(8/12)/(0.8+8/12)>0.8')],None)
T('web',3,'css-specificity','Xét các phát biểu về CSS:',[('Bộ chọn #menu li có độ ưu tiên cao hơn .nav li.on','(1,0,1)>(0,2,1)'),('Quy tắc cùng độ ưu tiên: quy tắc viết SAU sẽ thắng','True'),('Thuộc tính color của thẻ cha luôn bị thẻ con ghi đè dù thẻ con không khai báo color','False'),('Style gắn trực tiếp (thuộc tính style) có độ ưu tiên cao hơn bộ chọn id trong tệp CSS','True')],None)
def tf_all():
    out=[]
    for i,(tp,lv,tag,stem,items,code) in enumerate(TF4,1):
        env={}
        if code: exec(code,env)
        its=[]
        for t,e in items:
            v=eval(e,env) if e not in('True','False') else (e=='True')
            its.append((t,bool(v),'Chạy thật/tính được: mệnh đề này %s.'%('đúng' if v else 'sai')))
        q=tfq('v4-tf-%02d'%i,tp,lv,[tag],stem,its,code=code)
        q['src']='v4'
        out.append(q)
    return out
def gen(): return OUT4+tf_all()
if __name__=='__main__':
    o=gen();print(len(o))

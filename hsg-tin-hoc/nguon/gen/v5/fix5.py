# -*- coding: utf-8 -*-
"""Rà soát ngân hàng câu hỏi (v5): sửa câu sai dữ kiện, thiếu ngữ cảnh, phương án nhiễu ngây ngô, lời giải trống. Chạy lại nhiều lần không sao."""
import re
def apply(b):
    B={q['id']:q for q in b['q']}; done=set()
    def st(i,a,c):
        q=B[i]
        if c in q['stem']: return
        assert a in q['stem'],(i,q['stem']); q['stem']=q['stem'].replace(a,c); done.add(i)
    def op(i,old,new,why=None):
        q=B[i]
        if new in q['options']: return
        k=q['options'].index(old); q['options'][k]=new; done.add(i)
        if why: q['optWhy'][k]=why
    def wrongs(i,ws,right=None,rw=None,why=None):
        """thay 3 phương án nhiễu (giữ vị trí đáp án)"""
        q=B[i]; it=iter(ws)
        for k in range(4):
            if k==q['key']:
                if right: q['options'][k]=right
                if rw: q['optWhy'][k]='Đúng: '+rw
            else:
                t,w=next(it); q['options'][k]=t; q['optWhy'][k]='Sai: '+w
        if why: q['why']=why
        assert len(set(q['options']))==4,i; done.add(i)
    # --- Sai dữ kiện / thiếu ngữ cảnh ---
    st('h-sql-47','khách Khoa và Hà bị mất','khách Khoa và Dũng bị mất')
    q=B['bn_a-python-cau-truc-du-lieu-tf11']
    q['items'][0]['why']='Lần đầu st = [a, b, c], lấy ra c rồi b; lần sau st = [a, d, e], lấy ra e rồi d. Vậy kq là "cbed", không phải "cbfe".'
    q['items'][1]['why']='Sau hai lần lấy ra, st còn [a]; cuối cùng thêm f nên st chứa "af", không phải "ad".'
    st('cs12-mang-mang-ip-2','Mặt nạ mạng con ngắn nhất (nhiều host nhất không lãng phí quá mức) vẫn đủ địa chỉ là','Mặt nạ mạng con nào vừa đủ địa chỉ vừa ít lãng phí nhất')
    op('cs12-mang-mang-ip-2','255.255.255.192 (/26, 30 host)','255.255.255.192 (/26, 62 host)','Sai: /26 có 62 host, đủ nhưng dư nhiều hơn /27.')
    B['cs12-mang-mang-ip-2']['why']='/27 có 2⁵ − 2 = 30 địa chỉ dùng được, vừa đủ cho 25 thiết bị; /28 chỉ có 14 (thiếu), còn /26 có 62 (dư nhiều).'
    for i in('v4-mang-05','v4-mang-06','v4-mang-07'): st(i,'Một mạng có địa chỉ','Một máy tính có địa chỉ'); st(i,'trong mạng này','trong mạng chứa máy đó')
    st('cs11-python-do-phuc-tap-5','Thuật toán sắp xếp chọn có thời gian chạy O(n²), với n = 100 000 phần tử.','Thuật toán sắp xếp chọn thực hiện n(n − 1)/2 phép so sánh, với n = 100 000 phần tử.')
    st('bn_b-python-do-phuc-tap-24','Quy hoạch động chia cây tre ở trên (hai vòng lặp lồng nhau, vòng trong dừng sớm khi chênh lệch vượt V)','Một dãy N số được chia thành các đoạn liên tiếp sao cho chênh lệch lớn nhất – nhỏ nhất trong mỗi đoạn không vượt V. Thuật toán quy hoạch động dùng hai vòng lặp lồng nhau, vòng trong dừng sớm khi chênh lệch vượt V. Thuật toán này')
    for i in('sql-DA-18','sql-DB-18','sql-DA-19','sql-DB-19'):
        if 'MariaDB' not in B[i]['stem']: st(i,'khi bật ONLY_FULL_GROUP_BY?','khi bật ONLY_FULL_GROUP_BY trên MariaDB?')
    st('ai-4',' (liên hệ đến độ nhạy)','')
    op('cs12-ai-mo-phong-22','23/365 ≈ 6,3% nhân đôi ≈ 12,6%','12,6%','Sai: gấp đôi 23/365 không phải là cách tính số cặp trùng nhau.')
    op('web-html-lienket-11','href="https://BT/bai1.html" mà không cần tên miền thật','href="../BT/bai1.html"','Sai: ../ đi lên thư mục cha, trong khi BT nằm cùng cấp với index.html.')
    op('more2-web-html-media-45','<embed>','<section>','Sai: section chỉ chia nội dung trang thành các phần.')
    op('more2-web-html-media-45','<object>','<link>','Sai: link liên kết tệp ngoài như tệp CSS, không tạo khung.')
    st('more2-web-css-khung-35','các khối khối (block)','các phần tử khối (block)')
    op('csdl-csdl-khoa-24','SDT vì có thể thay đổi','SDT (số điện thoại)','Sai: số điện thoại có thể đổi, có thể trùng (người nhà dùng chung) hoặc để trống.')
    op('csdl-csdl-khoa-24','Cặp (TenKT, SDT) vì chắc chắn khác nhau','Cặp (TenKT, SDT)','Sai: vẫn có thể trùng hoặc thay đổi; khoá nên ngắn gọn và ổn định.')
    op('h-sql-35','(1) WHERE; (2) ','(1) HAVING; (2) ALL','Sai: ALL đếm cả các lần lặp lại cùng một nhạc sĩ nên không bảo đảm 3 nhạc sĩ khác nhau.')
    # --- 7 câu 5 phương án -> 4 phương án như đề thật ---
    for i,rm in{'h-sql-04':'Hà,1,1; Khoa,0,1 (thứ tự đổi chỗ: Khoa trước)','h-sql-24':'(không có dòng nào)','h-web-01':'đỏ','h-web-02':'xanh dương','h-web-03':'tím','h-web-04':'cam','h-sql-32':"(1) MAX; (2) h2.Lop = 'Lop'"}.items():
        q=B[i]
        if len(q['options'])==5:
            k=q['options'].index(rm); assert k!=q['key']; q['options'].pop(k); q['optWhy'].pop(k); q['key']-=k<q['key']; done.add(i)
    # --- Lời giải phương án bị trống / máy móc ---
    q=B['sql-B8-07']; q['optWhy']=["Chọn câu này (đúng yêu cầu hỏi): MaHS như 'HS001' có chữ cái nên là xâu kí tự.",'Không chọn: phát biểu đúng, 9.00 là số thập phân.',"Không chọn: phát biểu đúng, '2024-2025' là xâu kí tự.",'Không chọn: phát biểu đúng, MaKQ là các số 1, 2, 3…']
    for q in b['q']:
        ow=q.get('optWhy') or []
        if ow and ow[q['key']]=='': ow[q['key']]='Đúng: chạy thật cho đúng kết quả yêu cầu.'; done.add(q['id'])
        for k,w in enumerate(ow):
            m={'Sai (đã kiểm chứng bằng thực thi).':1,'Đúng (đã kiểm chứng bằng thực thi).':1}.get(w)
            if m and q['id'] in('sql-DA-18','sql-DB-18','sql-DA-19','sql-DB-19'):
                o=q['options'][k]
                ow[k]=('Đúng: ' if k==q['key'] else 'Sai: ')+'ở truy vấn (1) mọi cột ngoài hàm tổng hợp đều có trong GROUP BY nên chạy được; truy vấn (2) có một cột không nằm trong GROUP BY nên bị báo lỗi.'
    SW={'S1':'Thứ tự các mệnh đề luôn là SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY. Đảo thứ tự là lỗi cú pháp.',
     'S2':'Phép nối phải so khớp khoá ngoài với khoá chính tương ứng; nối sai cột hoặc thiếu điều kiện nối sẽ cho kết quả sai.',
     'S3':'Hàm tổng hợp (SUM, COUNT, AVG, MAX, MIN) không được đặt trong WHERE. Điều kiện trên giá trị tổng hợp phải đặt trong HAVING hoặc dùng truy vấn con.',
     'S4':'WHERE lọc từng dòng trước khi gom nhóm, HAVING lọc nhóm sau khi gom. Điều kiện trên cột thường (trạm, năm, tên môn…) đặt ở WHERE.',
     'S5':'Bí danh (AS) khai báo trong SELECT, có thể dùng lại trong ORDER BY nhưng không khai báo AS ở ORDER BY hay dùng trong WHERE.',
     'S6':'Truy vấn con so sánh bằng =, > phải trả về đúng một giá trị và phải có đủ điều kiện (môn, lớp, năm) như truy vấn ngoài.',
     'S7':'SUM cộng giá trị, COUNT đếm số dòng, COUNT(DISTINCT cột) đếm số giá trị khác nhau. Đọc kĩ yêu cầu để chọn đúng hàm.',
     'S8':'Mã, số điện thoại, mã vạch là định danh nên dùng kiểu xâu; số lượng, tiền, điểm cần tính toán nên dùng kiểu số; ngày dùng kiểu DATE.',
     'S9':'Khoá chính xác định duy nhất mỗi bản ghi; khoá ngoài là trường tham chiếu tới khoá chính của bảng khác.',
     'S10':'Cột trong SELECT không nằm trong hàm tổng hợp thì cần có trong GROUP BY; viết đủ các cột này là cách an toàn trên mọi hệ quản trị CSDL.'}
    for q in b['q']:
        if q['type']=='mcq' and not q['why'].strip() and q['tags'][0] in SW: q['why']=SW[q['tags'][0]]; done.add(q['id'])
    TW={'py-tf-55':['Các ước của 6 là 1, 2, 3, 6; tổng bằng 12.','Vòng lặp chạy tới n (range(1, n + 1)) nên cộng cả chính n.','Số nguyên tố p chỉ có hai ước là 1 và p.','range(1, 1) rỗng nên vòng lặp không chạy, không có phép chia nào; f(0) = 0.'],
     'py-tf-56':['m = 2 (15 < 23) rồi m = 4 (a[4] = 23): tìm thấy sau 2 lần, kết quả là (4, 2).','Tìm 4: m = 2 rồi m = 0, cũng 2 lần, bằng số lần khi tìm 23.','m = 2 (15 > 5), m = 0 (4 < 5), m = 1 (8 > 5): sau 3 lần thì l > r nên trả về −1.','Tìm kiếm nhị phân bỏ đi một nửa dãy dựa vào thứ tự; dãy chưa sắp xếp có thể bỏ nhầm nửa chứa phần tử cần tìm.'],
     'py-tf-57':['Duyệt từng kí tự: b 1 lần, a 3 lần, n 2 lần.','Chỉ có 3 kí tự khác nhau nên có 3 khoá; 6 là độ dài của xâu.','Từ điển Python giữ thứ tự thêm khoá: b, a, n.','Xâu rỗng nên vòng lặp không chạy, trả về {}.'],
     'py-tf-58':['a[2:] = [3, 4, 5] ghép với a[:2] = [1, 2].','k %= 3 cho k = 0 nên a[0:] + a[:0] là danh sách như ban đầu.','Phép cắt và phép + tạo danh sách mới, danh sách a không đổi.','len([]) = 0 nên k %= 0 gây lỗi ZeroDivisionError.'],
     'py-tf-59':['121 đọc xuôi và ngược như nhau và là số lẻ.','2332 đối xứng nhưng là số chẵn nên điều kiện sau dấu and sai.','Đó là 11, 33, 55, 77, 99.','Chữ số đầu (cũng là cuối) có 5 cách chọn lẻ, chữ số giữa có 10 cách: 5 × 10 = 50 số.'],
     'py-tf-60':['g dùng x = 7 của hàm f bao ngoài: 7 * 2 = 14.','h dùng x = 5 của chương trình chính: 5 * 2 = 10.','x = 7 trong f là biến cục bộ, không làm đổi x bên ngoài.','g tìm x ở hàm bao ngoài gần nhất (f) trước, gặp x = 7.'],
     'v4-tf-01':['b và a là cùng một danh sách nên b.sort() làm a thành [1, 3, 4, 7, 9].','b = a không tạo bản sao; hai tên cùng chỉ một danh sách.','a[:] là bản sao tạo trước khi sắp xếp, sau đó thêm 0 vào cuối.','is kiểm tra có phải cùng một đối tượng hay không; ở đây là cùng một đối tượng.'],
     'v4-tf-02':['7 // 2 = 3, 7 % 2 = 1, tổng bằng 4.','Phép // làm tròn xuống: −3,5 thành −4.','** tính từ phải sang: 2 ** (3 ** 2) = 2 ** 9 = 512.','1 > 2 sai nên cả biểu thức and sai, not cho True.'],
     'v4-tf-03':['s[::-1] lấy các kí tự từ cuối về đầu.','Tách theo dấu cách: "Tin", "hoc", "12".','T, i, n, dấu cách ở vị trí 0–3 nên "hoc" bắt đầu từ vị trí 4.','"TIN HOC 12" chỉ có một chữ I.'],
     'v4-tf-04':['5 × 4 × 3 × 2 × 1 = 120.','0 ≤ 1 nên rơi vào trường hợp cơ sở, trả về 1.','Các lời gọi f(5), f(4), f(3), f(2), f(1).','Không có trường hợp cơ sở thì hàm gọi mãi, Python báo lỗi RecursionError.'],
     'v4-tf-05':['Điều kiện trên hàm tổng hợp phải đặt trong HAVING.','HAVING áp dụng cho từng nhóm, sau khi gom nhóm.','COUNT(Diem) bỏ qua các dòng có Diem là NULL.','LEFT JOIN giữ mọi dòng của bảng bên trái.'],
     'v4-tf-06':['2⁸ − 2 = 254.','Mạng 10.0.0.4/30 có hai địa chỉ máy là .5 và .6.','10.0.0.8 là địa chỉ mạng nên không gán cho máy.','2² − 2 = 2.'],
     'v4-tf-07':['8/(8 + 2) = 0,8.','8/(8 + 4) ≈ 0,67.','(8 + 86)/100 = 0,94.','F1 = 2·0,8·0,67/(0,8 + 0,67) ≈ 0,73, nhỏ hơn 0,8.'],
     'v4-tf-08':['#menu li có 1 id (trọng số 101), .nav li.on chỉ có 2 lớp và 1 phần tử (21).','Đúng theo nguyên tắc xếp tầng của CSS.','Thẻ con không khai báo color thì kế thừa màu của thẻ cha.','CSS viết trực tiếp trong thẻ thắng bộ chọn id khi không có !important.']}
    for i,w in TW.items():
        for it,x in zip(B[i]['items'],w): it['why']=x
        done.add(i)
    # --- Phương án nhiễu quá ngây ngô -> nhiễu hợp lí ---
    W=wrongs
    W('v3-nghe-03',[('Thay mật khẩu bằng mã gửi về điện thoại, không cần mật khẩu nữa','2FA thêm một lớp, không bỏ mật khẩu.'),('Mã hoá toàn bộ dữ liệu lưu trong tài khoản','2FA bảo vệ bước đăng nhập, không mã hoá dữ liệu.'),('Tự động đổi mật khẩu sau mỗi lần đăng nhập','Mật khẩu vẫn giữ nguyên.')])
    W('v3-nghe-07',[('Kĩ thuật viên bảo trì máy tính','nghề này sửa chữa, bảo trì thiết bị.'),('Quản trị mạng','nghề này vận hành hệ thống mạng.'),('Biên tập viên video','nghề này tạo sản phẩm đa phương tiện.')])
    W('v3-nghe-08',[('Thiết kế giao diện và nội dung trang web','thuộc nghề thiết kế web.'),('Lắp đặt, cấu hình switch và router','thuộc nghề quản trị mạng.'),('Thay thế linh kiện hỏng của máy trạm','thuộc nghề sửa chữa, bảo trì máy tính.')])
    W('v3-nghe-09',[('Thiết kế giao diện cho các trang web','thuộc nghề thiết kế web.'),('Nhập dữ liệu và lập báo cáo thống kê','thuộc công việc xử lí dữ liệu.'),('Viết tài liệu hướng dẫn sử dụng phần mềm','không phải nhiệm vụ chính của an ninh mạng.')])
    W('v3-nghe-11',[('Có tên tác giả, ngày đăng và nguồn dẫn rõ ràng','đây là dấu hiệu của tin đáng tin cậy.'),('Được nhiều cơ quan báo chí chính thống cùng đưa','tin được nhiều nguồn chính thống xác nhận thường đáng tin.'),('Nêu số liệu kèm đường dẫn tới báo cáo gốc','có thể kiểm chứng được nên không phải đặc điểm tin giả.')])
    W('v3-nghe-15',[('Phần mềm diệt virus, tường lửa','đây là công cụ bảo vệ máy tính.'),('Phần mềm nguồn mở, phần mềm miễn phí','miễn phí hay nguồn mở không có nghĩa là độc hại.'),('Phần mềm điều khiển thiết bị (driver)','driver giúp hệ điều hành làm việc với thiết bị.')])
    W('v3-nghe-18',[('Thành thạo một ngôn ngữ lập trình và chỉ dùng ngôn ngữ đó','công nghệ thay đổi nhanh nên cần học thêm.'),('Làm việc độc lập, hạn chế trao đổi với nhóm','sản phẩm CNTT thường do nhóm thực hiện.'),('Ghi nhớ chính xác mọi câu lệnh, không cần tra cứu','biết tra cứu tài liệu quan trọng hơn học thuộc.')])
    W('v3-mang-06',[('Mọi máy có vai trò ngang nhau, không cần máy chủ','đó là mạng ngang hàng.'),('Máy chủ gửi yêu cầu, máy khách xử lí và trả kết quả','đảo ngược vai trò.'),('Mỗi máy chủ chỉ phục vụ được một máy khách tại một thời điểm','một máy chủ phục vụ nhiều máy khách.')])
    W('v3-mang-08',[('Modem','modem chuyển đổi tín hiệu để nối với nhà cung cấp Internet.'),('Repeater','repeater khuếch đại tín hiệu để kéo dài đường truyền.'),('Card mạng','card mạng nằm trong từng máy, không phải thiết bị nối các máy.')])
    W('v3-mang-23',[('Để máy tính không cần dùng phần mềm diệt virus nữa','cập nhật không thay thế phần mềm diệt virus.'),('Để tăng tốc độ đường truyền Internet của máy','tốc độ mạng phụ thuộc nhà cung cấp và thiết bị.'),('Để dữ liệu cá nhân được tự động sao lưu','sao lưu là công việc riêng.')])
    W('v3-ai-08',[('Dữ liệu huấn luyện có quá nhiều mẫu','nhiều mẫu đa dạng thường giúp mô hình tốt hơn.'),('Dữ liệu được chia thành tập huấn luyện và tập kiểm thử','đây là cách làm đúng.'),('Mô hình được huấn luyện trên máy tính cấu hình thấp','cấu hình chỉ ảnh hưởng thời gian huấn luyện.')])
    W('v3-ai-12',[('Thay bác sĩ đưa ra kết luận cuối cùng cho mọi ca bệnh','bác sĩ vẫn là người quyết định.'),('Chẩn đoán chính xác mà không cần dữ liệu huấn luyện','học máy phải có dữ liệu.'),('Bảo đảm kết quả chẩn đoán đúng tuyệt đối','mô hình luôn có thể sai.')])
    W('v3-ai-19',[('Tăng số lần chạy mô phỏng cho đến khi kết quả như mong muốn','chọn kết quả theo ý muốn là sai phương pháp.'),('Bỏ các dữ liệu thực tế khác với kết quả mô phỏng','phải xem lại mô hình, không được bỏ dữ liệu.'),('Chuyển kết quả thành biểu đồ để dễ quan sát','biểu đồ giúp dễ xem nhưng không chứng tỏ mô hình đúng.')])
    W('v3-ai-20',[('Làm lộ mật khẩu Wi-Fi của người xem video','deepfake không lấy mật khẩu Wi-Fi.'),('Làm giảm chất lượng của ảnh gốc trong máy','ảnh gốc không bị thay đổi.'),('Tự động lây nhiễm virus sang máy người xem','deepfake là nội dung giả, không phải virus.')])
    W('v3-ai-21',[('Không ai, vì AI tự đưa ra quyết định','luôn phải có người chịu trách nhiệm.'),('Chính hệ thống AI đã đưa ra gợi ý','AI là công cụ, không có tư cách chịu trách nhiệm.'),('Những người đã cung cấp dữ liệu huấn luyện','họ không phải là người ra quyết định.')])
    W('v3-ai-04',[('Mô hình kém trên cả dữ liệu huấn luyện lẫn dữ liệu mới','đó là chưa khớp (underfitting).'),('Mô hình tốt trên cả dữ liệu huấn luyện lẫn dữ liệu mới','đó là mô hình tổng quát hoá tốt.'),('Mô hình kém trên dữ liệu huấn luyện nhưng tốt trên dữ liệu mới','trường hợp này rất hiếm và không phải quá khớp.')])
    W('v3-ai-14',[('Danh sách phát được quản trị viên sắp sẵn cho mọi người dùng','khi đó ai cũng thấy gợi ý giống nhau.'),('Thứ tự thời gian đăng của các video','sắp theo thời gian không cần học máy.'),('Dung lượng của video và tốc độ mạng','yếu tố này chỉ quyết định chất lượng phát.')])
    W('nghe-nghe-20',[('Vì mỗi người phải tự làm lại toàn bộ sản phẩm để so sánh','nhóm chia việc chứ không làm trùng nhau.'),('Vì mỗi máy tính chỉ chạy được phần việc của một người','không liên quan tới số người làm.'),('Vì làm nhóm thì không cần kiểm thử sản phẩm','vẫn phải kiểm thử.')])
    W('nghe-nghe-22',[('Quản trị hệ thống chỉ làm với phần cứng, không dùng phần mềm','quản trị viên dùng nhiều phần mềm giám sát, cấu hình.'),('Quản trị hệ thống không cần kiến thức về mạng','kiến thức mạng là bắt buộc.'),('Quản trị hệ thống viết phần mềm còn phát triển phần mềm thì vận hành','đảo ngược hai công việc.')])
    W('more2-nghe-nghe-61',[('AI sẽ thay thế toàn bộ công việc trong ngành CNTT','AI thay đổi công việc nhưng cũng tạo ra nhu cầu mới.'),('Nhu cầu quản trị mạng giảm dần vì mạng tự vận hành','thiết bị và nguy cơ tấn công tăng nên nhu cầu tăng.'),('Chỉ các công ty phần mềm mới cần nhân lực CNTT','mọi ngành đều cần nhân lực CNTT.')])
    W('more2-nghe-nghe-63',[('Thiết kế đồ hoạ và dựng video','thuộc nghề đa phương tiện.'),('Kế toán và lập báo cáo tài chính','không phải kiến thức cốt lõi của an toàn thông tin.'),('Lắp ráp và vệ sinh linh kiện máy tính','thuộc nghề sửa chữa, bảo trì.')])
    W('more2-nghe-nghe-66',[('Vì chương trình được viết bằng ngôn ngữ nói','chương trình viết bằng ngôn ngữ lập trình.'),('Vì người làm CNTT không cần viết tài liệu','thực tế vẫn phải viết tài liệu.'),('Vì khách hàng luôn mô tả yêu cầu đầy đủ ngay từ đầu','ngược lại, yêu cầu thường phải trao đổi nhiều lần.')])
    W('more2-nghe-nghe-71',[('Quản trị mạng, lắp đặt đường truyền','thuộc nghề quản trị mạng.'),('Thiết kế đồ hoạ, xử lí ảnh và video','thuộc nghề đa phương tiện.'),('Sửa chữa phần cứng, thay thế linh kiện','thuộc nghề sửa chữa, bảo trì.')])
    W('v3-web-13',[('Quy tắc nằm trước trong tệp CSS','quy tắc viết sau mới được áp dụng.'),('Quy tắc có bộ chọn ngắn hơn','độ dài bộ chọn không quyết định.'),('Cả hai quy tắc đều bị bỏ qua','trình duyệt luôn chọn một quy tắc.')])
    W('v3-web-12',[('Đổi màu liên kết khi đang nhấn giữ chuột','đó là a:active.'),('Đổi màu liên kết đã được truy cập','đó là a:visited.'),('Đổi màu mọi liên kết ngay khi tải trang','đó là quy tắc a không có lớp giả.')])
    op('v3-web-08','Mọi thẻ <div> chứa chữ p','Mọi thẻ <div> nằm bên trong <p>','Sai: đảo ngược quan hệ cha – con.')
    return done

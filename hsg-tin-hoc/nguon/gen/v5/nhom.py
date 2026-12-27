# -*- coding: utf-8 -*-
"""Gom câu hỏi CÙNG Ý (khác mã nhưng hỏi cùng kiến thức) vào một nhóm 'g' để đề thi thử không lấy hai câu cùng nhóm
và lần thi sau tránh cả nhóm đã gặp. Chạy trong build.py. Xem nhóm: python3 gen/v5/nhom.py"""
import re,collections as C
# (chủ đề, tên nhóm, mẫu trên ĐỀ, mẫu trên ĐÁP ÁN ĐÚNG)  – phải khớp cả hai
R=[
('ai','quakhop',r'','quá khớp|overfit|kém trên dữ liệu mới'),('ai','quakhop',r'quá khớp|overfit',''),
('ai','tachtap',r'chia.*(huấn luyện|kiểm)|tách.*(huấn luyện|kiểm)','đánh giá'),('ai','tilechia',r'2500 mẫu|75%',''),
('ai','khonggs',r'chưa.*(nhãn|định nghĩa|biết trước)|KHÔNG giám sát|Thư viện trường','phân cụm|nhóm'),('ai','khonggs',r'Học không giám sát thường',''),
('ai','giamsat',r'giám sát|nhãn|GIÁ BÁN|ghi âm','có giám sát|kèm nhãn|có kèm nhãn|gán nhãn'),
('ai','lamsach',r'[Ll]àm sạch|85 \(thang|chuẩn bị dữ liệu','thiếu|trùng|sai|kiểm thử'),('ai','chuV',r'chữ V|3V|dữ liệu lớn',''),
('ai','thienlech',r'nhận di?ện khuôn mặt cho|khuôn mặt hoạt động kém|thiên kiến|giọng Quảng Nam',''),
('ai','matcanbang',r'','[Aa]ccuracy (là 90|95|khoảng 99)'),('ai','f1',r'F1',''),('ai','dochinhxac',r'[Đđ]ộ chính xác','%|đúng chia tổng'),
('ai','montecarlo',r'Monte Carlo.*(giảm|tăng)|sai số ngẫu nhiên',''),('ai','kmeans',r'k-means',''),('ai','knn',r'k-NN|láng giềng|\(1,1\)→A',''),('ai','hoiquy',r'[Hh]ồi quy',''),
('ai','aihep',r'AI (chỉ biết|tổng quát)|chỉ biết chơi cờ',''),('ai','goiyvideo',r'gợi ý video|khuyến nghị',''),('ai','tudonghoa',r'coi là ứng dụng của trí tuệ|tự động hoá.? và|KHÔNG phải là ứng dụng của trí',''),
('ai','xetulai',r'tự lái',''),('ai','kiemchungAI',r'(AI sinh|AI tạo sinh|phát triển và sử dụng AI)','[Kk]iểm chứng'),('ai','hocmaylagi',r'Học máy là gì|khác lập trình truyền thống',''),
('ai','khimophong',r'mô phỏng','an toàn|nguy hiểm|rủi ro|cháy rừng'),('ai','kiemchungMP',r'mô phỏng','thực tế'),('ai','khdllagi',r'[Kk]hoa học dữ liệu',''),
('mang','thutuDNS',r'(gõ|Khi gõ).*vào trình duyệt',''),('mang','matnavua',r'[Mm]ặt nạ mạng.*(đủ|dài nhất)',''),('mang','dns',r'DNS|tên miền',''),('mang','nhanthu',r'thư',r'SMTP|IMAP'),
('mang','hubswitch',r'[Hh]ub',''),('mang','switchla',r'cùng một mạng LAN thường',''),('mang','router',r'','[Rr]outer|WAN'),('mang','modem',r'modem',''),
('mang','tuonglua',r'[Tt]ường lửa',''),('mang','capquang',r'cáp quang|350 m',''),('mang','capquang',r'100 m|300 m',''),('mang','thoigian',r'(Tải|Sao chép|truyền).*(MB|GB)',''),
('mang','iprieng',r'riêng \(private\)',''),('mang','khachchu',r'khách – chủ|về server',''),('mang','mayin',r'máy in',''),('mang','demswitch',r'(cổng|Switch).*(cổng|Switch)','cổng'),
('mang','diachimang',r'[Đđ]ịa chỉ mạng',''),('mang','sohost',r'(Số địa chỉ|bao nhiêu địa chỉ|số địa chỉ)',''),('mang','matnavua',r'[Mm]ặt nạ mạng.*(đủ|dài nhất)',''),
('mang','wrkgroup',r'','(workgroup|Workgroup|domain|Domain)'),('mang','thuthietke',r'thiết kế mạng|THIẾT KẾ LOGIC|bước .chọn hệ',''),('mang','chiasett',r'thư mục|chia sẻ tệp',''),
('mang','modiong',r'(3G|5G|10 Gb/s)',''),('mang','giaothuc',r'(về giao thức mạng|hai giao thức IP)',''),('mang','https',r'','HTTPS'),('mang','goitin',r'gói tin','xen kẽ'),
('nghe','2fa',r'2FA',''),('nghe','phishing',r'([Ee]mail|QR).*(xác nhận|nhập)|giả danh ngân hàng',''),('nghe','saoluu',r'[Ss]ao lưu dữ liệu|[Bb]ản sao lưu',''),
('nghe','banquyen',r'vi phạm (đạo đức|bản quyền)|giấy phép hạn chế',''),('nghe','dba',r'','[Qq]uản trị cơ sở dữ liệu|CSDL|sao lưu|[Gg]iám sát hiệu|truy vấn chậm'),('nghe','dba',r'[Qq]uản trị (cơ sở dữ liệu|viên cơ sở)',''),
('nghe','phantichdl',r'','[Pp]hân tích dữ liệu'),('nghe','phantichdl',r'phân tích dữ liệu',''),('nghe','qtm',r'','[Qq]uản trị (mạng|hệ thống)'),('nghe','qtm',r'(Người|người) quản trị mạng',''),
('nghe','suachua',r'sửa chữa',''),('nghe','suachua',r'','[Ss]ửa chữa'),('nghe','nguonmo',r'mã nguồn mở|[Mm]ã nguồn mở|nguồn mở nghĩa',''),('nghe','antt',r'an toàn thông tin|an ninh mạng',''),
('nghe','anhnguoikhac',r'ảnh người khác',''),('nghe','ghinguon',r'[Tt]rích dẫn|trung thực','nguồn'),('nghe','cc',r'Creative Commons|CC BY',''),('nghe','tingia',r'[Tt]in giả|lan truyền tin',''),
('nghe','nhanvan',r'nhân văn|văn minh|công kích',''),('nghe','dlcanhan',r'[Dd]ữ liệu cá nhân|số căn cước',''),('nghe','ltv',r'','[Ll]ập trình viên'),('nghe','ltv',r'lập trình viên chủ yếu|phát triển phần mềm\?',''),
('nghe','kisuai',r'[Kk]ĩ sư AI|huấn luyện mô hình trí tuệ',''),('nghe','kiemthu',r'kiểm thử phần mềm',''),('nghe','lamnhom',r'(làm việc nhóm|ngành CNTT\?|lâu dài)',''),('nghe','nhucau',r'nhu cầu (tuyển|nhân)|xu hướng nhân lực',''),('nghe','chungchi',r'[Cc]hứng chỉ',''),
('web','required',r'','required'),('web','required',r'required',''),('web','alt',r'','^alt$'),('web','alt',r'Thuộc tính alt',''),('web','blank',r'','_blank'),('web','colspan',r'colspan=|gộp (hai|3|ba)|Tổng cộng',''),
('web','hover',r':hover|di chuột|đưa con trỏ',''),('web','displaynone',r'display: none|biến mất',''),('web','absolute',r'absolute',''),('web','fixed',r'fixed',''),('web','justify',r'','justify|trục chính'),
('web','media',r'@media',''),('web','gople',r'margin-bottom',''),('web','boxorder',r'[Mm]ô hình hộp.*(trong|gồm)',''),('web','cssngoai',r'','(tệp ngoài|Tệp [.]css|<link rel)'),('web','cssngoai',r'dùng chung một tệp CSS|<link rel="stylesheet" href="s.css">',''),
('web','olul',r'[Dd]anh sách (có|đánh)|danh sách có đánh',''),('web','iframe',r'','iframe'),('web','iframe',r'iframe',''),('web','radio',r'radio','name'),('web','title',r'<title>',''),
('web','cungtrong',r'cùng (trọng số|độ cụ thể).*(áp dụng|cùng chọn)|CÙNG bộ chọn|h1\{text-align:left\}',''),('web','select',r'','<select>|<option'),('web','textarea',r'','<textarea>'),('web','label',r'<label|Thẻ label',''),
('web','iddn',r'id trong HTML|cùng id trong',''),('web','anchor',r'','href="#'),('web','controls',r'controls|thanh điều khiển',''),('web','readonly',r'readonly|không sửa được',''),('web','congcu',r'phần mềm tạo trang web như|Google Sites giúp',''),
('web','truocxb',r'[Tt]rước khi (công bố|xuất bản)',''),('web','flexwrap',r'','flex-wrap'),('web','h1',r'','<h1>'),('web','caption',r'','caption'),('web','p2lop',r'\.a\.b"',''),('web','cauncon',r'"?div p|bất kì cấp nào',''),('web','li+li',r'li \+ li|anh em liền kề',''),
('web','concon',r'"div > p"|div > p',''),('web','borderbox',r'border-box',''),('web','contentbox',r'content-box',''),('web','imgsrc',r'chèn ảnh đúng',''),('web','firstletter',r'first-line|chữ cái đầu tiên',''),('web','kethua',r'kế thừa từ|body \{ color',''),('web','xungdot',r'(quyết định màu chữ|Màu chữ cuối cùng|khớp cả ba quy tắc|hiển thị màu chữ nào|hiển thị với màu)',''),
('web','demchon',r'chọn được bao nhiêu phần tử',''),('web','trongso',r'có trọng số:|trọng số lớn nhất|độ ưu tiên cao nhất',''),
('csdl','ktxau',r'(MaPT|MaSach|SDT|Ma_Vach|mã vạch).*[Kk]iểu|Cột Ma_Vach|Trường SDT',''),('csdl','ktso',r'(SoGio|SoNgay) lưu',''),('csdl','kieusai',r'kiểu dữ liệu.*SAI|SAI về kiểu',''),
('csdl','khoachinh',r'KHOÁ CHÍNH|khoá chính (là Ma|nào)|làm khoá chính',''),('csdl','khoangoai',r'KHOÁ NGOÀI|[Kk]hoá ngoại của',''),('csdl','ofgb',r'ONLY_FULL',''),('csdl','update',r'UPDATE|tăng giá 10%',''),
('csdl','quyen',r'[Pp]hân quyền|quyền CREATE',''),('csdl','fkvp',r'(khoá ngoài idNhacsi|khóa ngoại tham chiếu|vi phạm ràng buộc)',''),
('csdl','maxmon',r"điểm (môn 'TIN'|Tin|môn TIN).*cao nhất",''),('csdl','tongngay',r'[Tt]ổng (số ngày|ngày).*(10 ngày|từ 10)|TỔNG số ngày',''),('csdl','tonggio5',r'[Tt]ổng.*giờ.*(5|6|8) giờ trở lên',''),('csdl','loc3sach',r'(KHÁC NHAU|khác nhau) trở lên',''),
('csdl','theloaior',r"thể loại 'Tin học' (HOẶC|hoặc)",''),('csdl','diemtblop',r'lớp có điểm trung bình|lớp có học sinh sinh trước',''),('csdl','luotnam',r'(Số lượt|số lần được mượn).*2026',''),('csdl','tongkhach',r'(TỔNG|tổng) số giờ thuê của (khách|từng)|mã khách và tổng số giờ',''),('csdl','minmaxK002',r'K002.*SoGio|SoGio.*K002',''),
('csdl','chuaco',r'CHƯA (bán|có|từng)|chưa (thuê|mượn|có)',''),
('python','bigosmall',r'Đoạn mã nào sau đây có thời gian',''),('python','nhandien',r'cài đặt thuật toán nào|sắp xếp danh sách a gồm n phần tử theo',''),('python','tcvephan',r'Bộ kiểm thử nào',''),('python','nhiphan1000',r'phần tử.*tối đa.*so sánh|so sánh.*tối đa',''),
('python','suanp',r'tìm kiếm nhị phân trên danh sách sắp xếp TĂNG',''),
]
# câu bị khớp nhầm: tách riêng (None) hoặc chuyển nhóm
SUA={'mang-giaothuc-33':None,'v3-mang-04':None,'bn_b-mang-thietbi-7':None,'bn_b-mang-thietbi-8':None,'v3-mang-09':None,'v5-mang-05':None,'ksm-7.14':None,'v5-nghe-12':None,'nghe-nghe-17':None,
 'web-html-cautruc-3':None,'more2-web-css-uutien-4':None,'more2-web-html-bang-43':None,'v5-csdl-10':None,'h-sql-42':None,'h-sql-04':None,'ksm-6.10':'mang:thuthietke','ksm-7.22':None,'nghe-nghe-15':'nghe:chungchi','nghe-nghe-20':None,
 'web-html-lienket-13':None,'v5-web-14':None,'more2-web-css-pseudo-16':None,'v5-csdl-12':None}
def gan(Q):
    G=C.defaultdict(list)
    for q in Q:
        if q['type']!='mcq':continue
        a=q['options'][q['key']]
        for i,(t,n,rs,ra) in enumerate(R):
            if q['topic']==t and (not rs or re.search(rs,q['stem'],re.S)) and (not ra or re.search(ra,a,re.S)):G[t+':'+n].append(q['id']);break   # chỉ nhận nhóm đầu tiên khớp
    out={}
    for k,v in G.items():
        for i in v:out[i]=k
    for i,k in SUA.items():
        if k:out[i]=k
        else:out.pop(i,None)
    return out
def ap(b):
    m=gan(b['q'])
    for q in b['q']:
        q.pop('g',None)
        if q['id'] in m:q['g']=m[q['id']]
        elif q['type']!='open':q['g']=('' if not q['id'].startswith('v4') else 'v4')+'c'+str(q['cl'])+(':tf' if q['type']=='tf' else '')
    return b
if __name__=='__main__':
    import json,os
    b=ap(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','bank.json'),encoding='utf-8')))
    B={q['id']:q for q in b['q']};G=C.defaultdict(list)
    for q in b['q']:
        if q.get('g'):G[q['topic'],q['type'],q['g']].append(q)
    print('số nhóm theo chủ đề',C.Counter((k[0],k[1]) for k in G))
    for k,v in G.items():
        if len(v)>1:
            print('##',k[2],len(v))
            if k[2][0]!='c' or not k[2][1:].isdigit():
                for q in v:print('   ',q['id'],q['stem'][:75].replace('\n',' '))

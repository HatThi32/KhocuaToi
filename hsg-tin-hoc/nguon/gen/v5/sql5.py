# -*- coding: utf-8 -*-
import sqlite3,re
from lib5 import M,T
D='csdl'
DBS={
'banhang':[
 dict(name='KhachHang',cols=['MaKH','TenKH','ThanhPho'],rows=[['KH01','An','Đà Nẵng'],['KH02','Bình','Huế'],['KH03','Chi','Đà Nẵng'],['KH04','Dũng','Hội An'],['KH05','Hà','Đà Nẵng']]),
 dict(name='SanPham',cols=['MaSP','TenSP','LoaiSP','DonGia'],rows=[['SP01','Bút bi','Bút','5000'],['SP02','Bút chì','Bút','4000'],['SP03','Vở 96 trang','Vở','12000'],['SP04','Thước kẻ','Dụng cụ','8000'],['SP05','Máy tính cầm tay','Dụng cụ','450000'],['SP06','Tẩy','Dụng cụ','3000']]),
 dict(name='HoaDon',cols=['MaHD','MaKH','NgayLap'],rows=[['1','KH01','2025-12-28'],['2','KH01','2026-01-10'],['3','KH02','2026-01-15'],['4','KH03','2026-02-02'],['5','KH01','2026-03-05'],['6','KH04','2026-03-20']]),
 dict(name='ChiTiet',cols=['MaHD','MaSP','SoLuong'],rows=[['1','SP05','1'],['2','SP01','10'],['2','SP03','5'],['3','SP05','1'],['4','SP03','2'],['4','SP02','3'],['5','SP03','4'],['5','SP04','2'],['6','SP01','20']])],
'phongkham':[
 dict(name='BENH_NHAN',cols=['MaBN','HoTenBN','NamSinh'],rows=[['BN01','Lê An','1985'],['BN02','Trần Bình','2015'],['BN03','Võ Chi','1972'],['BN04','Đỗ Dung','2018'],['BN05','Hồ Giang','1990']]),
 dict(name='BAC_SI',cols=['MaBS','HoTenBS','ChuyenKhoa'],rows=[['BS01','Nguyễn Hải','Nội'],['BS02','Phạm Lan','Nhi'],['BS03','Trương Minh','Mắt'],['BS04','Bùi Oanh','Nội']]),
 dict(name='KHAM_BENH',cols=['MaKB','MaBN','MaBS','ChanDoan','NgayKham'],rows=[['1','BN01','BS01','Viêm họng','2026-01-05'],['2','BN01','BS01','Viêm phế quản','2026-01-20'],['3','BN03','BS01','Cao huyết áp','2026-02-01'],['4','BN02','BS02','Sốt siêu vi','2026-02-03'],['5','BN04','BS02','Viêm họng','2026-02-10'],['6','BN02','BS02','Viêm họng','2026-03-01'],['7','BN05','BS01','Viêm họng','2026-03-02'],['8','BN01','BS03','Cận thị','2026-03-15'],['9','BN02','BS02','Tái khám','2026-03-20']])]}
def con(n):
    c=sqlite3.connect(':memory:');c.create_function('YEAR',1,lambda s:int(s[:4]))
    for t in DBS[n]:
        num=[all(re.fullmatch(r'\d+',r[i]) for r in t['rows']) for i in range(len(t['cols']))]
        c.execute(f"create table {t['name']}({','.join(a+(' int' if k else ' text') for a,k in zip(t['cols'],num))})")
        for r in t['rows']:c.execute(f"insert into {t['name']} values({','.join('?'*len(r))})",r)
    return c
def ex(n,s):
    try:return con(n).execute(s.strip().rstrip(';')).fetchall()
    except Exception as e:return 'ERR '+str(e)
def fm(r):return dict(cols=[],rows=[[('' if x is None else str(x)) for x in y] for y in r],more=0)
def S(tag,lv,n,stem,right,rw,ws,why,expect,my=()):
    """ws: [(sql,why)]; my: chỉ số các phương án sai mà MySQL/MariaDB báo lỗi (SQLite dễ tính hơn)"""
    r=ex(n,right);assert r==expect,(stem,r)
    for k,(w,_) in enumerate(ws):
        x=ex(n,w);assert k in my or x!=r,(stem,w,x)
    cu=con(n).execute(right.strip().rstrip(';'));cols=[d[0] for d in cu.description]
    res=dict(cols=cols,rows=[[str(x) for x in y] for y in r],more=0)
    M(D,tag,lv,stem,right,rw,ws,why,co=True,db=n,mono=True,res=res)
bh='Trong cơ sở dữ liệu quản lí bán hàng gồm các bảng KhachHang (MaKH, TenKH, ThanhPho), SanPham (MaSP, TenSP, LoaiSP, DonGia), HoaDon (MaHD, MaKH, NgayLap), ChiTiet (MaHD, MaSP, SoLuong). '
pk='Trong cơ sở dữ liệu phòng khám gồm các bảng BENH_NHAN (MaBN, HoTenBN, NamSinh), BAC_SI (MaBS, HoTenBS, ChuyenKhoa), KHAM_BENH (MaKB, MaBN, MaBS, ChanDoan, NgayKham). '
J='''FROM KhachHang INNER JOIN HoaDon ON KhachHang.MaKH = HoaDon.MaKH
INNER JOIN ChiTiet ON HoaDon.MaHD = ChiTiet.MaHD
INNER JOIN SanPham ON ChiTiet.MaSP = SanPham.MaSP
'''
H='SELECT KhachHang.MaKH, KhachHang.TenKH, SUM(ChiTiet.SoLuong * SanPham.DonGia) AS TongTien\n'+J
G='GROUP BY KhachHang.MaKH, KhachHang.TenKH\n'
S('sql-group',3,'banhang',bh+"Câu lệnh SQL nào sau đây liệt kê mã, tên khách hàng ở 'Đà Nẵng' và tổng tiền mua trong năm 2026, chỉ lấy khách có tổng tiền từ 100000 đồng trở lên?",
 H+"WHERE KhachHang.ThanhPho = 'Đà Nẵng' AND YEAR(HoaDon.NgayLap) = 2026\n"+G+'HAVING SUM(ChiTiet.SoLuong * SanPham.DonGia) >= 100000;','điều kiện thành phố và năm lọc từng dòng ở WHERE; điều kiện tổng tiền lọc nhóm ở HAVING.',
 [(H+"WHERE KhachHang.ThanhPho = 'Đà Nẵng' OR YEAR(HoaDon.NgayLap) = 2026\n"+G+'HAVING SUM(ChiTiet.SoLuong * SanPham.DonGia) >= 100000;','dùng OR nên lấy cả khách ở nơi khác và cả hoá đơn năm 2025.'),
  (H+"WHERE KhachHang.ThanhPho = 'Đà Nẵng' AND YEAR(HoaDon.NgayLap) = 2026 AND SUM(ChiTiet.SoLuong * SanPham.DonGia) >= 100000\n"+G.strip()+';','không được đặt hàm SUM trong WHERE.'),
  (H+"WHERE KhachHang.ThanhPho = 'Đà Nẵng' AND YEAR(HoaDon.NgayLap) = 2026\nHAVING SUM(ChiTiet.SoLuong * SanPham.DonGia) >= 100000\n"+G.strip()+';','HAVING phải đứng sau GROUP BY.')],
 'Cách làm: gạch chân từng điều kiện trong yêu cầu. Điều kiện trên từng dòng → WHERE; điều kiện trên tổng, số lượng, trung bình → HAVING.',[('KH01','An',174000)])
S('sql-join',2,'banhang',bh+'Câu lệnh SQL nào sau đây liệt kê tên các sản phẩm CHƯA bán được lần nào?',
 'SELECT SanPham.TenSP\nFROM SanPham LEFT JOIN ChiTiet ON SanPham.MaSP = ChiTiet.MaSP\nWHERE ChiTiet.MaSP IS NULL;','LEFT JOIN giữ mọi sản phẩm; sản phẩm chưa bán có các cột của ChiTiet là NULL.',
 [('SELECT SanPham.TenSP\nFROM SanPham INNER JOIN ChiTiet ON SanPham.MaSP = ChiTiet.MaSP\nWHERE ChiTiet.MaSP IS NULL;','INNER JOIN đã loại hết sản phẩm chưa bán nên không có dòng nào.'),
  ('SELECT SanPham.TenSP\nFROM SanPham LEFT JOIN ChiTiet ON SanPham.MaSP = ChiTiet.MaSP\nWHERE ChiTiet.MaSP = NULL;','so sánh = NULL không bao giờ đúng, phải dùng IS NULL.'),
  ('SELECT SanPham.TenSP\nFROM SanPham LEFT JOIN ChiTiet ON SanPham.MaSP = ChiTiet.MaSP\nWHERE ChiTiet.SoLuong = 0;','sản phẩm chưa bán không có dòng nào trong ChiTiet, không phải có SoLuong bằng 0.')],
 'Mẫu tìm "chưa có": LEFT JOIN rồi lọc IS NULL ở cột của bảng bên phải.',[('Tẩy',)])
S('sql-aggregate',1,'banhang',bh+"Câu lệnh SQL nào sau đây cho biết ngày mua hàng gần nhất của khách có mã 'KH01'?",
 "SELECT MAX(NgayLap) FROM HoaDon WHERE MaKH = 'KH01';",'ngày gần nhất là ngày lớn nhất trong các hoá đơn của khách.',
 [("SELECT MIN(NgayLap) FROM HoaDon WHERE MaKH = 'KH01';",'MIN cho ngày mua đầu tiên.'),("SELECT NgayLap FROM HoaDon WHERE MaKH = 'KH01';",'liệt kê mọi ngày mua, không chọn ngày gần nhất.'),("SELECT COUNT(NgayLap) FROM HoaDon WHERE MaKH = 'KH01';",'COUNT cho số hoá đơn, không phải ngày.')],
 'Với kiểu ngày, giá trị lớn hơn là ngày muộn hơn.',[('2026-03-05',)])
S('sql-subquery',2,'banhang',bh+'Câu lệnh SQL nào sau đây cho biết tên sản phẩm có đơn giá cao nhất?',
 'SELECT TenSP FROM SanPham\nWHERE DonGia = (SELECT MAX(DonGia) FROM SanPham);','truy vấn con tìm giá cao nhất, truy vấn ngoài tìm sản phẩm có đúng giá đó.',
 [('SELECT TenSP FROM SanPham\nWHERE DonGia = MAX(DonGia);','hàm MAX không được đặt trực tiếp trong WHERE.'),('SELECT TenSP FROM SanPham\nORDER BY DonGia ASC LIMIT 1;','sắp xếp tăng dần nên lấy sản phẩm RẺ nhất.'),('SELECT MAX(TenSP) FROM SanPham;','MAX(TenSP) là tên đứng cuối theo thứ tự chữ cái, không liên quan đến giá.')],
 'Muốn lấy thông tin của dòng có giá trị lớn nhất, dùng truy vấn con với MAX.',[('Máy tính cầm tay',)])
S('sql-group',2,'banhang',bh+'Câu lệnh SQL nào sau đây đưa ra số khách hàng của từng thành phố, sắp xếp theo số khách giảm dần?',
 'SELECT ThanhPho, COUNT(*) AS SoKhach FROM KhachHang\nGROUP BY ThanhPho ORDER BY SoKhach DESC, ThanhPho;','gom nhóm theo thành phố, đếm số dòng mỗi nhóm rồi mới sắp xếp giảm dần.',
 [('SELECT ThanhPho, COUNT(*) AS SoKhach FROM KhachHang\nORDER BY SoKhach DESC, ThanhPho GROUP BY ThanhPho;','ORDER BY phải đứng cuối, sau GROUP BY.'),('SELECT ThanhPho, COUNT(*) AS SoKhach FROM KhachHang\nGROUP BY ThanhPho ORDER BY SoKhach, ThanhPho;','thiếu DESC nên sắp xếp tăng dần.'),('SELECT ThanhPho, SUM(MaKH) AS SoKhach FROM KhachHang\nGROUP BY ThanhPho ORDER BY SoKhach DESC, ThanhPho;','SUM cộng giá trị; muốn đếm phải dùng COUNT.')],
 'Thứ tự mệnh đề: GROUP BY → HAVING → ORDER BY.',[('Đà Nẵng',3),('Huế',1),('Hội An',1)] if ex('banhang','SELECT ThanhPho, COUNT(*) AS SoKhach FROM KhachHang GROUP BY ThanhPho ORDER BY SoKhach DESC, ThanhPho')[1][0]=='Huế' else [('Đà Nẵng',3),('Hội An',1),('Huế',1)])
S('sql-group',3,'phongkham',pk+'Câu lệnh SQL nào sau đây liệt kê mã các bác sĩ đã khám cho từ 3 bệnh nhân KHÁC NHAU trở lên?',
 'SELECT MaBS FROM KHAM_BENH\nGROUP BY MaBS\nHAVING COUNT(DISTINCT MaBN) >= 3;','DISTINCT bảo đảm một bệnh nhân khám nhiều lần chỉ được đếm một lần.',
 [('SELECT MaBS FROM KHAM_BENH\nGROUP BY MaBS\nHAVING COUNT(MaBN) >= 3;','đếm số LƯỢT khám: bác sĩ BS02 có 4 lượt nhưng chỉ khám 2 bệnh nhân.'),('SELECT MaBS FROM KHAM_BENH\nGROUP BY MaBS, MaBN\nHAVING COUNT(*) >= 3;','tìm bác sĩ khám cùng một bệnh nhân từ 3 lần trở lên.'),('SELECT DISTINCT MaBS FROM KHAM_BENH\nWHERE COUNT(MaBN) >= 3;','COUNT không được đặt trong WHERE.')],
 'Bẫy của đề Đà Nẵng 2026: COUNT(cột) đếm cả giá trị lặp lại. Có chữ "khác nhau" thì phải nghĩ đến DISTINCT.',[('BS01',)])
S('sql-join',2,'phongkham',pk+"Câu lệnh SQL nào sau đây liệt kê họ tên các bệnh nhân (mỗi người một lần) đã khám với bác sĩ chuyên khoa 'Nội'?",
 "SELECT DISTINCT BENH_NHAN.HoTenBN\nFROM BENH_NHAN INNER JOIN KHAM_BENH ON BENH_NHAN.MaBN = KHAM_BENH.MaBN\nINNER JOIN BAC_SI ON KHAM_BENH.MaBS = BAC_SI.MaBS\nWHERE BAC_SI.ChuyenKhoa = 'Nội';",'nối ba bảng qua đúng hai cặp khoá, DISTINCT loại tên bị lặp.',
 [("SELECT BENH_NHAN.HoTenBN\nFROM BENH_NHAN INNER JOIN KHAM_BENH ON BENH_NHAN.MaBN = KHAM_BENH.MaBN\nINNER JOIN BAC_SI ON KHAM_BENH.MaBS = BAC_SI.MaBS\nWHERE BAC_SI.ChuyenKhoa = 'Nội';",'thiếu DISTINCT nên bệnh nhân khám nhiều lần bị lặp tên.'),
  ("SELECT DISTINCT BENH_NHAN.HoTenBN\nFROM BENH_NHAN INNER JOIN KHAM_BENH ON BENH_NHAN.MaBN = KHAM_BENH.MaBS\nINNER JOIN BAC_SI ON KHAM_BENH.MaBS = BAC_SI.MaBS\nWHERE BAC_SI.ChuyenKhoa = 'Nội';",'so khớp mã bệnh nhân với mã bác sĩ nên không có dòng nào khớp.'),
  ("SELECT DISTINCT BENH_NHAN.HoTenBN\nFROM BENH_NHAN INNER JOIN KHAM_BENH ON BENH_NHAN.MaBN = KHAM_BENH.MaBN\nWHERE KHAM_BENH.ChuyenKhoa = 'Nội';",'bảng KHAM_BENH không có trường ChuyenKhoa, phải nối thêm bảng BAC_SI.')],
 'Muốn lọc theo trường của bảng nào thì phải nối tới bảng đó.',ex('phongkham',"SELECT DISTINCT BENH_NHAN.HoTenBN FROM BENH_NHAN INNER JOIN KHAM_BENH ON BENH_NHAN.MaBN = KHAM_BENH.MaBN INNER JOIN BAC_SI ON KHAM_BENH.MaBS = BAC_SI.MaBS WHERE BAC_SI.ChuyenKhoa = 'Nội'"))
S('sql-subquery',3,'phongkham',pk+'Câu lệnh SQL nào sau đây cho biết họ tên bác sĩ có số lượt khám NHIỀU HƠN số lượt khám của bác sĩ có mã \'BS03\'?',
 "SELECT BAC_SI.HoTenBS\nFROM BAC_SI INNER JOIN KHAM_BENH ON BAC_SI.MaBS = KHAM_BENH.MaBS\nGROUP BY BAC_SI.MaBS, BAC_SI.HoTenBS\nHAVING COUNT(*) > (SELECT COUNT(*) FROM KHAM_BENH WHERE MaBS = 'BS03');",'truy vấn con đếm lượt khám của BS03, HAVING so sánh số lượt của từng bác sĩ với giá trị đó.',
 [("SELECT BAC_SI.HoTenBS\nFROM BAC_SI INNER JOIN KHAM_BENH ON BAC_SI.MaBS = KHAM_BENH.MaBS\nWHERE COUNT(*) > (SELECT COUNT(*) FROM KHAM_BENH WHERE MaBS = 'BS03')\nGROUP BY BAC_SI.MaBS, BAC_SI.HoTenBS;",'COUNT(*) không được đặt trong WHERE của truy vấn ngoài.'),
  ("SELECT BAC_SI.HoTenBS\nFROM BAC_SI INNER JOIN KHAM_BENH ON BAC_SI.MaBS = KHAM_BENH.MaBS\nGROUP BY BAC_SI.MaBS, BAC_SI.HoTenBS\nHAVING COUNT(*) > (SELECT COUNT(*) FROM KHAM_BENH);",'truy vấn con thiếu điều kiện nên đếm tất cả lượt khám, không bác sĩ nào vượt qua.'),
  ("SELECT BAC_SI.HoTenBS\nFROM BAC_SI INNER JOIN KHAM_BENH ON BAC_SI.MaBS = KHAM_BENH.MaBS\nGROUP BY BAC_SI.MaBS, BAC_SI.HoTenBS\nHAVING BAC_SI.MaBS > 'BS03';",'so sánh mã bác sĩ chứ không so sánh số lượt khám.')],
 'Giá trị để so sánh phải tính trước thì đặt trong truy vấn con; so sánh số đếm của nhóm thì đặt ở HAVING.',ex('phongkham',"SELECT HoTenBS FROM BAC_SI WHERE MaBS IN ('BS01','BS02')"))
S('sql-co-ban',1,'phongkham',pk+"Câu lệnh SQL nào sau đây liệt kê các lượt khám trong tháng 2 năm 2026?",
 "SELECT * FROM KHAM_BENH\nWHERE NgayKham BETWEEN '2026-02-01' AND '2026-02-28';",'BETWEEN lấy cả hai đầu mút, phủ đủ các ngày của tháng 2/2026.',
 [("SELECT * FROM KHAM_BENH\nWHERE NgayKham > '2026-02-01' AND NgayKham < '2026-02-28';",'bỏ sót ngày 01/02 (và ngày 28/02).'),("SELECT * FROM KHAM_BENH\nWHERE NgayKham >= '2026-02-01' OR NgayKham <= '2026-02-28';",'dùng OR nên mọi ngày đều thoả mãn.'),("SELECT * FROM KHAM_BENH\nWHERE NgayKham = '2026-02';","phép = chỉ khớp đúng một ngày; '2026-02' không phải một ngày.")],
 'Lọc theo khoảng ngày: dùng BETWEEN … AND … hoặc >= kết hợp AND <=.',ex('phongkham',"SELECT * FROM KHAM_BENH WHERE MaKB IN (3,4,5)"))
c=con('banhang');c.execute("UPDATE SanPham SET DonGia = DonGia * 1.1 WHERE LoaiSP = 'Bút'");assert [round(x[0]) for x in c.execute("select DonGia from SanPham")][:3]==[5500,4400,12000]
M(D,'sql-rangbuoc',2,bh+"Cửa hàng muốn tăng giá 10% cho tất cả sản phẩm loại 'Bút'. Câu lệnh nào sau đây thực hiện đúng?","UPDATE SanPham SET DonGia = DonGia * 1.1 WHERE LoaiSP = 'Bút';",'UPDATE sửa giá trị trường DonGia của các dòng thoả mãn điều kiện WHERE.',[("UPDATE SanPham SET DonGia = DonGia * 1.1;",'thiếu WHERE nên tăng giá TẤT CẢ sản phẩm.'),("INSERT INTO SanPham SET DonGia = DonGia * 1.1 WHERE LoaiSP = 'Bút';",'INSERT dùng để thêm bản ghi mới, không có mệnh đề WHERE.'),("UPDATE SanPham SET DonGia = 1.1 WHERE LoaiSP = 'Bút';",'đơn giá của các loại bút sẽ thành 1.1 đồng.')],'Trước khi chạy UPDATE hay DELETE, hãy kiểm tra kĩ mệnh đề WHERE.',co=True,db='banhang',mono=True)
M(D,'csdl-khoa',2,bh+'Phương án nào sau đây phù hợp nhất để làm khoá chính của bảng ChiTiet?','Cặp trường (MaHD, MaSP)','mỗi sản phẩm chỉ xuất hiện một dòng trong một hoá đơn nên cặp này xác định duy nhất mỗi dòng.',[('Cặp trường (MaHD, SoLuong)','hai sản phẩm trong cùng hoá đơn có thể có số lượng bằng nhau. Riêng hoá đơn có nhiều sản phẩm nên MaHD lặp lại.'),('Trường MaSP','một sản phẩm có trong nhiều hoá đơn nên MaSP lặp lại.'),('Cặp trường (MaSP, SoLuong)','hai hoá đơn có thể mua cùng sản phẩm với cùng số lượng; số lượng có thể trùng nhau giữa các dòng.')],'Khoá chính có thể gồm nhiều trường. Hãy thử tìm hai dòng trùng giá trị: nếu có thì không làm khoá chính được.',db='banhang')
M(D,'csdl-khoa',3,bh+'Một khách hàng mới, chưa có trong cơ sở dữ liệu, đến mua hàng. Thứ tự nhập dữ liệu vào các bảng nào sau đây KHÔNG vi phạm ràng buộc khoá ngoài?','KhachHang → HoaDon → ChiTiet','bảng được tham chiếu phải có dữ liệu trước: có khách mới lập được hoá đơn, có hoá đơn mới nhập được chi tiết.',[('HoaDon → KhachHang → ChiTiet','HoaDon tham chiếu MaKH chưa có trong KhachHang.'),('ChiTiet → HoaDon → KhachHang','ChiTiet tham chiếu MaHD chưa có trong HoaDon.'),('KhachHang → ChiTiet → HoaDon','ChiTiet tham chiếu MaHD chưa có trong HoaDon.')],'Nhập dữ liệu: bảng "cha" trước, bảng chứa khoá ngoài sau. Khi xoá thì làm ngược lại.',db='banhang')
M(D,'csdl-kieu',2,"Bảng HOC_SINH lưu các trường: MaDinhDanh ('048209001234'), HoTen ('Lê An'), ChieuCao (1.68), NgaySinh ('2009-05-14'). Phát biểu nào sau đây là SAI về kiểu dữ liệu của các trường?",'MaDinhDanh có kiểu số nguyên','mã định danh có thể bắt đầu bằng 0 và không dùng để tính toán nên phải là kiểu xâu kí tự.',[('HoTen có kiểu xâu kí tự','phát biểu đúng.'),('ChieuCao có kiểu số thực vì có phần thập phân','phát biểu đúng, vì có phần thập phân.'),('NgaySinh có kiểu ngày (DATE)','phát biểu đúng, giúp so sánh và sắp xếp theo thời gian.')],'Dãy chữ số không dùng để tính toán (mã định danh, số điện thoại, mã vạch) nên lưu kiểu xâu.',neg=True)
M(D,'csdl-khainiem',3,'Trong bảng HoaDon, một bạn lưu thêm cả tên, số điện thoại và địa chỉ của khách hàng, dù đã có bảng KhachHang. Hạn chế lớn nhất của cách làm này là gì?','Dữ liệu bị lặp lại, dễ không nhất quán khi khách đổi thông tin','phải sửa ở mọi hoá đơn của khách, sửa sót sẽ có hai số khác nhau cho cùng một người.',[('Không thể viết câu lệnh SELECT trên bảng HoaDon nữa','vẫn truy vấn được bình thường.'),('Bảng HoaDon không thể có khoá chính','MaHD vẫn là khoá chính.'),('Hệ quản trị cơ sở dữ liệu tự động xoá bảng KhachHang vì đã bị trùng','hệ QTCSDL không tự xoá bảng.')],'Mỗi thông tin chỉ nên lưu ở một nơi, các bảng khác dùng khoá ngoài để tham chiếu tới.')
M(D,'csdl-baomat',2,'Nhân viên thu ngân cần xem và thêm hoá đơn mới nhưng không được sửa hay xoá hoá đơn cũ. Câu lệnh phân quyền nào sau đây phù hợp?','GRANT SELECT, INSERT ON banhang.HoaDon TO thungan;','cấp đúng hai quyền cần dùng: xem và thêm.',[('GRANT ALL ON banhang.HoaDon TO thungan;','cấp mọi quyền, kể cả sửa và xoá.'),('GRANT SELECT, DELETE ON banhang.HoaDon TO thungan;','cho phép xoá nhưng lại không cho thêm hoá đơn.'),('REVOKE SELECT, INSERT ON banhang.HoaDon FROM thungan;','REVOKE là thu hồi quyền, không phải cấp quyền.')],'Nguyên tắc: chỉ cấp vừa đủ quyền cho công việc của từng người.',co=True,mono=True)
M(D,'csdl-baomat',2,'Máy chủ lưu cơ sở dữ liệu của trường bị hỏng ổ đĩa. Nhờ biện pháp nào sau đây nhà trường có thể lấy lại dữ liệu điểm của học sinh?','Sao lưu dữ liệu định kì sang thiết bị khác','có bản sao ở nơi khác thì khôi phục được khi thiết bị chính hỏng.',[('Đặt mật khẩu mạnh cho tài khoản quản trị','mật khẩu ngăn truy cập trái phép, không giúp khôi phục khi hỏng ổ đĩa.'),('Phân quyền chỉ đọc cho giáo viên','phân quyền tránh sửa nhầm, không chống hỏng thiết bị.'),('Lưu nhật kí những người đã đăng nhập hệ thống','nhật kí giúp truy vết, không chứa dữ liệu điểm.')],'Bảo mật (chống truy cập trái phép) khác với an toàn dữ liệu (không mất dữ liệu khi có sự cố).')
# ---- ĐÚNG / SAI ----
assert ex('phongkham',"SELECT COUNT(*) FROM KHAM_BENH WHERE MaBN='BN01'")==[(3,)]
q="SELECT BAC_SI.HoTenBS FROM BAC_SI LEFT JOIN KHAM_BENH ON BAC_SI.MaBS = KHAM_BENH.MaBS WHERE KHAM_BENH.MaKB IS NULL;"
assert ex('phongkham',q)==[('Bùi Oanh',)]
q2="SELECT ChanDoan, COUNT(*) FROM KHAM_BENH GROUP BY ChanDoan ORDER BY COUNT(*) DESC;"
assert ex('phongkham',q2)[0]==('Viêm họng',4)
T(D,'sql-join',3,pk+'Dưới đây là một số phát biểu về cơ sở dữ liệu trên:',[
 ("Chỉ dùng bảng KHAM_BENH thì biết được mã bác sĩ đã khám cho bệnh nhân 'BN01' nhưng chưa biết họ tên bác sĩ.",1,'KHAM_BENH chỉ chứa MaBS; muốn có HoTenBS phải liên kết với bảng BAC_SI.'),
 ('Cặp trường (MaBN, NgayKham) luôn dùng làm khoá chính của KHAM_BENH được vì mỗi bệnh nhân chỉ khám một lần mỗi ngày.',0,'Một bệnh nhân có thể khám hai chuyên khoa trong cùng một ngày; dùng MaKB làm khoá chính mới chắc chắn.'),
 ('Câu lệnh sau liệt kê họ tên các bác sĩ chưa khám cho bệnh nhân nào: '+q,1,'LEFT JOIN giữ mọi bác sĩ, IS NULL lọc ra người không có lượt khám.'),
 ('Câu lệnh sau cho biết chẩn đoán nào gặp ở nhiều bệnh nhân KHÁC NHAU nhất, xếp ở dòng đầu: '+q2,0,'COUNT(*) đếm số lượt khám, một bệnh nhân khám nhiều lần được đếm nhiều lần; phải dùng COUNT(DISTINCT MaBN).')],db='phongkham')
q3="SELECT SanPham.LoaiSP, SUM(ChiTiet.SoLuong) FROM SanPham INNER JOIN ChiTiet ON SanPham.MaSP = ChiTiet.MaSP GROUP BY SanPham.LoaiSP;"
assert dict(ex('banhang',q3))=={'Bút':33,'Dụng cụ':4,'Vở':11}
T(D,'sql-group',3,bh+'Xét các phát biểu sau:',[
 ('Muốn biết khách hàng nào đã mua một sản phẩm cụ thể, cần liên kết ít nhất ba bảng HoaDon, ChiTiet và KhachHang (nếu cần tên khách).',1,'ChiTiet cho biết hoá đơn có sản phẩm, HoaDon cho biết MaKH, KhachHang cho biết tên.'),
 ('Câu lệnh sau cho biết tổng số lượng đã bán của từng loại sản phẩm: '+q3,1,'Gom nhóm theo LoaiSP và cộng SoLuong của các dòng trong nhóm.'),
 ("Có thể xoá khách hàng 'KH01' khỏi bảng KhachHang mà không ảnh hưởng gì dù khách này đã có hoá đơn.",0,'HoaDon có khoá ngoài MaKH tham chiếu tới KH01 nên hệ QTCSDL từ chối xoá.'),
 ('Trường MaHD trong bảng ChiTiet vừa là một phần của khoá chính vừa là khoá ngoài.',1,'Khoá chính là (MaHD, MaSP); MaHD tham chiếu tới HoaDon.')],db='banhang')
T(D,'csdl-khainiem',2,'Trường em dùng một hệ quản trị cơ sở dữ liệu để quản lí điểm của học sinh. Giáo viên nhập điểm, phụ huynh chỉ xem điểm của con mình. Xét các phát biểu:',[
 ('Nên cấp cho giáo viên quyền xem, thêm, sửa điểm môn mình dạy và cho phụ huynh quyền chỉ xem.',1,'Phân quyền theo đúng nhu cầu sử dụng.'),
 ('Để thuận tiện, mọi giáo viên nên dùng chung một tài khoản quản trị.',0,'Dùng chung thì không truy vết được ai sửa điểm và ai cũng có toàn quyền.'),
 ('Hệ quản trị cơ sở dữ liệu cho phép nhiều giáo viên nhập điểm cùng lúc mà dữ liệu vẫn nhất quán.',1,'Kiểm soát truy cập đồng thời là một chức năng của hệ QTCSDL.'),
 ('Đã phân quyền chặt chẽ thì không cần sao lưu dữ liệu nữa.',0,'Phân quyền không giúp khôi phục khi hỏng thiết bị hay lỗi phần mềm.')])

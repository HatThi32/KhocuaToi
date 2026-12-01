# -*- coding: utf-8 -*-
def _S(cap,q,db,pre=''):
    st=[x.strip() for x in q.split(';') if x.strip()]
    o=SQLRUN(DBSETUP(db)+pre+(';'.join(st[:-1])+';' if len(st)>1 else ''),st[-1])
    ls=o.split('\n')
    if len(ls)>5: o='\n'.join(ls[:5]+['…'])
    return (cap,q,OUT(o,15),'Kết quả truy vấn')
XM_SQL={
'Lệnh: SELECT … FROM':dict(blocks=[_S('chọn vài cột','SELECT TenKT, SDT FROM KhachThue;','thuexe'),_S('cột tính toán và bí danh','SELECT MaLuot, SoGio * 15000 AS TienThue FROM LuotThue LIMIT 4;','thuexe'),_S('DISTINCT loại trùng','SELECT DISTINCT LoaiPT FROM PhuongTien;','thuexe')],
 warn='<b>Lỗi hay gặp:</b> viết <code>SELECT DISTINCT a, b</code> loại trùng theo <b>cả cặp</b> (a, b), không phải riêng a.'),
'Lệnh: WHERE và toán tử điều kiện':dict(blocks=[_S('lọc theo khoảng và danh sách',"SELECT MaLuot, Tram, SoGio FROM LuotThue WHERE SoGio BETWEEN 3 AND 5 AND Tram = 'DN01';",'thuexe'),_S('LIKE tìm theo mẫu',"SELECT TenKT FROM KhachThue WHERE TenKT LIKE '%h%';",'thuexe'),_S('OR cần ngoặc khi kết hợp AND',"SELECT MaLuot FROM LuotThue WHERE (SoGio = 2 OR SoGio = 8) AND Tram = 'DN01';",'thuexe')],
 warn='<b>Lỗi hay gặp:</b> <code>WHERE x = NULL</code> luôn không đúng; phải viết <code>x IS NULL</code>.'),
'Lệnh: ORDER BY và LIMIT':dict(blocks=[_S('3 lượt thuê dài nhất','SELECT MaLuot, SoGio FROM LuotThue ORDER BY SoGio DESC, MaLuot LIMIT 3;','thuexe'),_S('sắp xếp theo ngày tăng dần','SELECT MaLuot, NgayThue FROM LuotThue ORDER BY NgayThue LIMIT 4;','thuexe'),_S('lấy dòng nhỏ nhất','SELECT MaLuot, SoGio FROM LuotThue ORDER BY SoGio LIMIT 1;','thuexe')],
 warn='<b>Lỗi hay gặp:</b> ORDER BY mặc định là <b>ASC</b> (tăng dần); muốn lớn nhất trước phải thêm <b>DESC</b>.'),
'Lệnh: hàm tổng hợp':dict(blocks=[_S('đếm, tổng, trung bình','SELECT COUNT(*), SUM(SoGio), AVG(SoGio) FROM LuotThue;','thuexe'),_S('COUNT(*) khác COUNT(DISTINCT)','SELECT COUNT(MaKT), COUNT(DISTINCT MaKT) FROM LuotThue;','thuexe'),_S('kết hợp với WHERE',"SELECT MAX(SoGio), MIN(SoGio) FROM LuotThue WHERE Tram = 'DN01';",'thuexe')],
 warn='<b>Lỗi hay gặp:</b> <code>SELECT MaKT, COUNT(*)</code> không có GROUP BY là sai; hàm tổng hợp cần nhóm nếu kèm cột thường.'),
'Lệnh: GROUP BY và HAVING':dict(blocks=[_S('đếm số lượt mỗi khách','SELECT MaKT, COUNT(*) AS so_luot FROM LuotThue GROUP BY MaKT;','thuexe'),_S('tổng giờ mỗi trạm, chỉ trạm trên 8 giờ','SELECT Tram, SUM(SoGio) AS tong FROM LuotThue GROUP BY Tram HAVING SUM(SoGio) > 8;','thuexe'),_S('WHERE lọc dòng trước, HAVING lọc nhóm sau','SELECT MaKT, COUNT(*) FROM LuotThue WHERE SoGio >= 3 GROUP BY MaKT HAVING COUNT(*) >= 2;','thuexe')],
 warn='<b>Lỗi hay gặp:</b> viết <code>WHERE COUNT(*) &gt; 1</code> là <b>sai</b>; điều kiện trên hàm tổng hợp phải dùng HAVING.'),
'Lệnh: INNER JOIN':dict(blocks=[_S('nối nhạc sĩ với bản nhạc','SELECT N.tenNhacsi, B.tenBannhac FROM nhacsi N JOIN bannhac B ON N.idNhacsi = B.idNhacsi ORDER BY B.idBannhac LIMIT 4;','mymusic_hsg'),_S('nối ba bảng','SELECT C.tenCasi, B.tenBannhac FROM casi C JOIN banthuam T ON C.idCasi = T.idCasi JOIN bannhac B ON T.idBannhac = B.idBannhac WHERE C.idCasi = 1;','mymusic_hsg'),_S('JOIN rồi gom nhóm','SELECT N.tenNhacsi, COUNT(*) AS so_ban FROM nhacsi N JOIN bannhac B ON N.idNhacsi = B.idNhacsi GROUP BY N.idNhacsi, N.tenNhacsi;','mymusic_hsg')],
 warn='<b>Lỗi hay gặp:</b> quên <code>ON</code> → mỗi dòng bảng này ghép với <b>mọi</b> dòng bảng kia (tích Descartes).'),
'Lệnh: LEFT JOIN':dict(blocks=[_S('mọi khách kèm số lượt thuê','SELECT K.TenKT, COUNT(L.MaLuot) AS so_luot FROM KhachThue K LEFT JOIN LuotThue L ON K.MaKT = L.MaKT GROUP BY K.MaKT, K.TenKT;','thuexe'),_S('khách chưa thuê lần nào','SELECT K.TenKT FROM KhachThue K LEFT JOIN LuotThue L ON K.MaKT = L.MaKT WHERE L.MaLuot IS NULL;','thuexe'),_S('INNER JOIN làm mất khách chưa thuê','SELECT COUNT(DISTINCT K.MaKT) FROM KhachThue K JOIN LuotThue L ON K.MaKT = L.MaKT;','thuexe')],
 warn='<b>Lỗi hay gặp:</b> dùng <code>COUNT(*)</code> với LEFT JOIN đếm cả dòng NULL (kết quả ≥ 1); dùng <code>COUNT(cột_bảng_phải)</code>.'),
'Lệnh: truy vấn con':dict(blocks=[_S('lượt thuê dài hơn trung bình','SELECT MaLuot, SoGio FROM LuotThue WHERE SoGio > (SELECT AVG(SoGio) FROM LuotThue);','thuexe'),_S('khách có lượt thuê từ 4 giờ (IN)','SELECT TenKT FROM KhachThue WHERE MaKT IN (SELECT MaKT FROM LuotThue WHERE SoGio >= 4);','thuexe'),_S('khách chưa thuê (NOT IN)','SELECT TenKT FROM KhachThue WHERE MaKT NOT IN (SELECT MaKT FROM LuotThue);','thuexe')],
 warn='<b>Lỗi hay gặp:</b> dùng <code>=</code> với truy vấn con trả về <b>nhiều</b> dòng; khi đó phải dùng <code>IN</code>.'),
'Lệnh: INSERT, UPDATE, DELETE':dict(blocks=[_S('thêm một dòng',"INSERT INTO MonHoc VALUES ('ANH', 'Anh');\nSELECT * FROM MonHoc;",'quanly_diem'),_S('sửa có điều kiện',"UPDATE KetQua SET Diem = Diem + 0.5 WHERE MaKQ = 1;\nSELECT MaKQ, Diem FROM KetQua WHERE MaKQ <= 2;",'quanly_diem'),_S('xóa có điều kiện',"DELETE FROM MonHoc WHERE MaMon = 'VAN';\nSELECT * FROM MonHoc;",'quanly_diem')],
 warn='<b>Lỗi hay gặp:</b> <code>DELETE FROM MonHoc;</code> (thiếu WHERE) xóa <b>toàn bộ</b> bảng.'),
}

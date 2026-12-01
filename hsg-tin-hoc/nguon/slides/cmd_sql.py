exec(open('ex_sql.py',encoding='utf-8').read())
# -*- coding: utf-8 -*-
# Slide "LỆNH" SQL: cú pháp tô màu + giải thích từng mệnh đề + ví dụ chạy thật trên CSDL.
def sql_cmds(c,B,deck):
    n=[0]
    def tg():
        n[0]+=1; return B+' · Lệnh '+str(n[0])
    def SC(title,banner,syn,attrs,q,db,key='',pre='',lab='Kết quả truy vấn'):
        st=[x.strip() for x in q.split(';') if x.strip()]
        setup=DBSETUP(db)+pre+(';'.join(st[:-1])+';' if len(st)>1 else '')
        o=SQLRUN(setup,st[-1])
        code=(pre.strip()+'\n' if pre else '')+q
        return CMD(c,tg(),title,banner,syn,attrs,code,OUT(o,20),key,kind='sql',lab=lab,fs=20)
    L=[]
    if deck=='c3a':
        L.append(SC('Lệnh: SELECT … FROM','Truy vấn dữ liệu: chọn cột từ bảng',
         '[t:SELECT] [a:cột_1], [a:cột_2] [t:AS] [a:bí_danh]\n[t:FROM] [a:tên_bảng];',
         [('SELECT','liệt kê các cột (hoặc biểu thức) muốn hiển thị; dấu * là mọi cột.'),('AS','đặt tên (bí danh) cho cột kết quả.'),('FROM','bảng chứa dữ liệu.'),('DISTINCT','đứng sau SELECT để loại các dòng trùng.'),('Kết thúc','bằng dấu chấm phẩy ;')],
         "SELECT DISTINCT Tram, SoGio * 2 AS Gio_x2\nFROM LuotThue;",'thuexe',key='SELECT chỉ <b>đọc</b>, không làm thay đổi dữ liệu trong bảng.'))
        L.append(SC('Lệnh: WHERE và toán tử điều kiện','Lọc các dòng theo điều kiện',
         '[t:SELECT] … [t:FROM] [a:bảng]\n[t:WHERE] [a:điều_kiện];',
         [('So sánh','=  <>  <  <=  >  >=  (khác nhau là <>).'),('AND / OR / NOT','kết hợp điều kiện (AND trước OR; dùng ngoặc).'),('BETWEEN a AND b','từ a đến b, GỒM cả hai đầu.'),('IN (…)','thuộc một danh sách.'),("LIKE 'mẫu'",'% là chuỗi bất kì; _ là một kí tự.'),('IS NULL','kiểm tra giá trị thiếu (không dùng = NULL).')],
         "SELECT MaKT, SoGio FROM LuotThue\nWHERE SoGio BETWEEN 2 AND 4\n  AND Tram IN ('DN01', 'DN02');",'thuexe',key='<b>BETWEEN</b> lấy cả hai đầu mút.'))
        L.append(SC('Lệnh: ORDER BY và LIMIT','Sắp xếp và giới hạn số dòng',
         '[t:ORDER BY] [a:cột_1] [t:ASC|DESC], [a:cột_2]\n[t:LIMIT] [a:n];',
         [('ASC','tăng dần (mặc định).'),('DESC','giảm dần.'),('Nhiều khóa','sắp theo cột đầu; bằng nhau thì xét cột sau.'),('LIMIT n','chỉ lấy n dòng đầu của kết quả đã sắp.')],
         "SELECT MaLuot, SoGio FROM LuotThue\nORDER BY SoGio DESC, MaLuot\nLIMIT 3;",'thuexe',key='<b>ORDER BY</b> viết gần cuối; <b>LIMIT</b> viết sau cùng.'))
        L.append(SC('Lệnh: hàm tổng hợp','Gom nhiều dòng thành một giá trị',
         '[t:COUNT]([a:*])   [t:COUNT]([t:DISTINCT] [a:cột])   [t:SUM]([a:cột])   [t:AVG]([a:cột])   [t:MIN]   [t:MAX]',
         [('COUNT(*)','đếm số dòng (kể cả NULL).'),('COUNT(cột)','đếm giá trị khác NULL.'),('COUNT(DISTINCT cột)','đếm giá trị KHÁC NHAU.'),('SUM / AVG','tổng / trung bình (bỏ qua NULL).'),('MIN / MAX','nhỏ nhất / lớn nhất.')],
         "SELECT COUNT(*), COUNT(DISTINCT MaKT),\n       SUM(SoGio), MAX(SoGio)\nFROM LuotThue;",'thuexe',key='Hàm tổng hợp cho <b>một dòng</b> kết quả (khi chưa GROUP BY).'))
    if deck=='c3b':
        L.append(SC('Lệnh: GROUP BY và HAVING','Gom nhóm và lọc nhóm',
         '[t:SELECT] [a:cột_nhóm], [t:hàm_tổng_hợp](…)\n[t:FROM] [a:bảng]\n[t:WHERE] [a:lọc_dòng]\n[t:GROUP BY] [a:cột_nhóm]\n[t:HAVING] [a:lọc_nhóm];',
         [('GROUP BY','gom các dòng có cùng giá trị cột thành một nhóm.'),('WHERE','lọc DÒNG trước khi gom.'),('HAVING','lọc NHÓM sau khi gom, dùng với hàm tổng hợp.'),('Quy tắc','mọi cột trong SELECT (không nằm trong hàm tổng hợp) phải có trong GROUP BY.')],
         "SELECT MaKT, COUNT(*) AS so_luot\nFROM LuotThue\nGROUP BY MaKT\nHAVING COUNT(*) >= 2;",'thuexe',key='Thứ tự chạy: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.'))
    if deck=='c4a':
        L.append(SC('Lệnh: INNER JOIN','Ghép các bảng qua khóa',
         '[t:SELECT] [a:b1].[a:cột], [a:b2].[a:cột]\n[t:FROM] [a:bảng_1] [a:b1]\n[t:JOIN] [a:bảng_2] [a:b2] [t:ON] [a:b1].[a:khóa] = [a:b2].[a:khóa];',
         [('JOIN … ON','ghép dòng hai bảng khi điều kiện ON đúng (thường khóa ngoài = khóa chính).'),('Bí danh b1, b2','viết tắt tên bảng; bắt buộc khi tên cột trùng.'),('INNER JOIN','chỉ giữ dòng có đối ứng ở cả hai bảng.'),('Thiếu ON','sinh tích Descartes (mọi cặp dòng) — lỗi kinh điển.')],
         "SELECT N.tenNhacsi, B.tenBannhac\nFROM nhacsi N\nJOIN bannhac B ON N.idNhacsi = B.idNhacsi\nWHERE N.idNhacsi = 2;",'mymusic_hsg',key='Điều kiện nối: <b>khóa ngoài = khóa chính</b>.'))
        L.append(SC('Lệnh: LEFT JOIN','Giữ mọi dòng của bảng bên trái',
         '[t:FROM] [a:bảng_trái] [t:LEFT JOIN] [a:bảng_phải] [t:ON] [a:điều_kiện]\n[t:WHERE] [a:cột_phải] [t:IS NULL]',
         [('LEFT JOIN','giữ MỌI dòng bảng trái; dòng không khớp có cột phải là NULL.'),('Tìm “không có”','LEFT JOIN rồi WHERE cột_phải IS NULL: tìm dòng không có đối ứng.'),('Khác INNER','INNER JOIN loại hẳn dòng không khớp.')],
         "SELECT C.tenCasi\nFROM casi C\nLEFT JOIN banthuam T ON C.idCasi = T.idCasi\nWHERE T.idBanthuam IS NULL;",'mymusic_hsg',key='Dùng <b>IS NULL</b>, không dùng = NULL.'))
    if deck=='c4b':
        L.append(SC('Lệnh: truy vấn con','Truy vấn lồng trong truy vấn',
         '[t:SELECT] … [t:FROM] [a:bảng]\n[t:WHERE] [a:cột] [t:so_sánh|IN|NOT IN] ([t:SELECT] … [t:FROM] …);',
         [('Trả một giá trị','dùng với = &lt; &gt; (vd. so với AVG, MAX).'),('Trả một cột','dùng với IN / NOT IN.'),('Đặt trong ngoặc','( ) và chạy TRƯỚC truy vấn ngoài.'),('Dùng khi','điều kiện cần giá trị tính từ bảng, mà WHERE không gọi trực tiếp AVG được.')],
         "SELECT MaLuot, SoGio FROM LuotThue\nWHERE SoGio > (SELECT AVG(SoGio)\n               FROM LuotThue);",'thuexe',key='<b>WHERE</b> không dùng trực tiếp hàm tổng hợp → dùng <b>truy vấn con</b>.'))
    if deck=='c2':
        L.append(SC('Lệnh: INSERT, UPDATE, DELETE','Thêm, sửa, xóa dữ liệu',
         '[t:INSERT INTO] [a:bảng] [t:VALUES] ([a:v1], [a:v2]);\n[t:UPDATE] [a:bảng] [t:SET] [a:cột] = [a:giá_trị] [t:WHERE] [a:đk];\n[t:DELETE FROM] [a:bảng] [t:WHERE] [a:đk];',
         [('INSERT INTO','thêm một dòng; giá trị đúng thứ tự cột.'),('UPDATE … SET','sửa giá trị cột của các dòng thỏa WHERE.'),('DELETE FROM','xóa các dòng thỏa WHERE.'),('QUAN TRỌNG','thiếu WHERE thì UPDATE/DELETE tác động LÊN MỌI DÒNG!')],
         "UPDATE MonHoc SET TenMon = 'Tin học'\nWHERE MaMon = 'TIN';\nSELECT * FROM MonHoc;",'quanly_diem',pre='',key='Luôn có <b>WHERE</b> khi UPDATE / DELETE.'))
    if deck=='c5':
        L.append(CMD(c,tg(),'Lệnh: GRANT và REVOKE','Phân quyền người dùng',
         '[t:GRANT] [a:quyền] [t:ON] [a:bảng] [t:TO] [a:người_dùng];\n[t:REVOKE] [a:quyền] [t:ON] [a:bảng] [t:FROM] [a:người_dùng];',
         [('GRANT','CẤP quyền (SELECT, INSERT, UPDATE, DELETE, ALL…).'),('REVOKE','THU HỒI quyền đã cấp.'),('ON bảng','đối tượng được phân quyền.'),('TO / FROM','người dùng nhận / bị thu quyền.'),('Nguyên tắc','cấp quyền tối thiểu cần thiết.')],
         "GRANT SELECT ON HocSinh TO giaovien;\nREVOKE SELECT ON HocSinh FROM giaovien;",'',
         'Nhớ: GRANT … <b>TO</b>; REVOKE … <b>FROM</b>.',kind='sql'))
    return with_ex(c,B,L,XM_SQL)

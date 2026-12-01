exec(open('ex_py.py',encoding='utf-8').read())
# -*- coding: utf-8 -*-
# Slide "LỆNH" Python: cú pháp tô màu + giải thích từng thành phần + ví dụ + kết quả chạy thật.
def py_cmds(c,B,deck):
    n=[0]
    def tg():
        n[0]+=1; return B+' · Lệnh '+str(n[0])
    def PC(title,banner,syn,attrs,code,inp='',key='',lab='Kết quả chạy'):
        o=RUN(code,inp)
        return CMD(c,tg(),title,banner,syn,attrs,code,OUT(o,22),key,kind='py',lab=lab)
    L=[]
    if deck=='p1a':
        L.append(PC('Lệnh: print và input','Xuất và nhập dữ liệu',
         '[t:print]([a:giá_trị_1], [a:giá_trị_2], [a:sep]=[v:" "], [a:end]=[v:"\\n"])\n[a:biến] = [t:input]([a:"lời nhắc"])',
         [('print','in các giá trị ra màn hình, cách nhau bởi sep, kết thúc bằng end.',['<code>sep</code>: chuỗi đặt giữa các giá trị (mặc định một dấu cách)','<code>end</code>: chuỗi in sau cùng (mặc định xuống dòng)']),('input','hiện lời nhắc và đọc một DÒNG người dùng gõ; luôn trả về <b>xâu</b> (str).'),('Chú ý','muốn dùng như số phải ép kiểu: <code>int(input())</code>.')],
         'ten = input("Tên: ")\nprint("Chào", ten, sep=", ", end="!\\n")\nprint(1, 2, 3, sep="-")',inp='An\n',key='<b>input</b> luôn cho <b>xâu</b>; <b>print</b> mặc định cách bằng dấu cách và xuống dòng.'))
        L.append(PC('Lệnh: ép kiểu int, float, str','Đổi giá trị sang kiểu khác',
         '[t:int]([a:x])    [t:float]([a:x])    [t:str]([a:x])    [t:bool]([a:x])',
         [('int(x)','đổi sang số nguyên; với số thực thì CẮT phần thập phân (không làm tròn); với xâu phải là số nguyên hợp lệ.'),('float(x)','đổi sang số thực.'),('str(x)','đổi sang xâu để nối với xâu khác.'),('bool(x)','False nếu x là 0, "", [] hay None; còn lại True.')],
         'print(int("25") + 1)\nprint(int(3.9), float("2.5"))\nprint("Tuổi: " + str(16))\nprint(bool(0), bool("a"))',key='<b>int(3.9) = 3</b> (cắt bỏ), không phải 4.'))
    if deck=='p1b':
        L.append(PC('Lệnh: toán tử số học','Phép toán với số',
         '[a:a] [t:+] [a:b]   [t:-]   [t:*]   [t:/]   [t://]   [t:%]   [t:**]',
         [('/','chia, luôn cho số thực: <code>7 / 2 = 3.5</code>.'),('//','chia lấy phần NGUYÊN (làm tròn xuống): <code>7 // 2 = 3</code>.'),('%','chia lấy phần DƯ: <code>7 % 2 = 1</code>.'),('**','lũy thừa: <code>2 ** 3 = 8</code>.'),('Thứ tự','** trước; rồi * / // %; rồi + -; ngoặc ( ) ưu tiên nhất.')],
         'print(7 / 2, 7 // 2, 7 % 2)\nprint(2 ** 10, -7 // 2, -7 % 3)\nprint(2 + 3 * 4, (2 + 3) * 4)',key='<b>//</b> làm tròn <b>xuống</b> (−7 // 2 = −4); dấu của <b>%</b> theo số chia.'))
        L.append(PC('Lệnh: so sánh và logic','So sánh và kết hợp điều kiện',
         '[a:a] [t:==] [a:b]   [t:!=]   [t:<]   [t:<=]   [t:>]   [t:>=]\n[t:and]   [t:or]   [t:not]',
         [('==, !=','bằng, khác nhau (== so sánh, còn = là gán!).'),('<, <=, >, >=','so sánh thứ tự; xâu so sánh theo mã kí tự.'),('and','đúng khi CẢ HAI đúng.'),('or','đúng khi ÍT NHẤT MỘT đúng.'),('not','đảo đúng ↔ sai.')],
         'x = 7\nprint(x > 5 and x < 10)\nprint(x % 2 == 0 or x == 7)\nprint(not (x == 7), 1 < x < 10)',key='Python cho phép viết <b>1 &lt; x &lt; 10</b> như toán học.'))
    if deck=='p1c':
        L.append(PC('Lệnh: f-string','Nhúng giá trị vào xâu',
         '[t:f]"[v:văn bản] {[a:biểu_thức]:[a:định_dạng]} [v:văn bản]"',
         [('f đứng trước dấu nháy','bật chế độ nhúng; phần trong { } được tính rồi chèn vào.'),('{biểu_thức}','biến hoặc phép tính, ví dụ {a+b}.'),('{x:.2f}','định dạng: làm tròn 2 chữ số thập phân.'),('{x:5d}','rộng tối thiểu 5 kí tự, căn phải.')],
         'ten = "An"; d = 8.456\nprint(f"{ten} được {d:.1f} điểm")\nprint(f"Tổng: {3 + 4}")\nprint(f"[{42:5d}]")',key='<b>.2f</b> làm tròn 2 số lẻ khi in; không đổi giá trị biến.'))
    if deck=='p2a':
        L.append(PC('Lệnh: if – elif – else','Rẽ nhánh theo điều kiện',
         '[t:if] [a:điều_kiện_1]:\n    [v:khối lệnh 1]\n[t:elif] [a:điều_kiện_2]:\n    [v:khối lệnh 2]\n[t:else]:\n    [v:khối lệnh còn lại]',
         [('if','kiểm tra đầu tiên; dòng kết thúc bằng dấu hai chấm <b>:</b>.'),('elif','kiểm tra tiếp nếu các điều kiện trước SAI; có thể có nhiều elif.'),('else','chạy khi mọi điều kiện đều sai; không có điều kiện.'),('Thụt lề','khối lệnh phải thụt vào cùng số khoảng trắng (thường 4).'),('Chỉ một nhánh','chỉ MỘT khối trong chuỗi if/elif/else được chạy.')],
         'd = 7.5\nif d >= 8:\n    print("Giỏi")\nelif d >= 6.5:\n    print("Khá")\nelse:\n    print("Cần cố gắng")',key='Thiếu dấu <b>:</b> hoặc thụt lề sai → <b>lỗi cú pháp</b>.'))
    if deck=='p2b':
        L.append(PC('Lệnh: for và range','Vòng lặp biết trước số lần',
         '[t:for] [a:biến] [t:in] [t:range]([a:bắt_đầu], [a:kết_thúc], [a:bước]):\n    [v:khối lệnh]',
         [('range(n)','0, 1, …, n−1.'),('range(a, b)','a, a+1, …, b−1 (KHÔNG gồm b).'),('range(a, b, k)','bước nhảy k; k âm để đếm ngược: <code>range(5, 0, -1)</code>.'),('biến','nhận lần lượt từng giá trị trong mỗi vòng.'),('Duyệt','for cũng duyệt xâu, list: <code>for ch in "abc"</code>.')],
         'for i in range(1, 6, 2):\n    print(i, end=" ")\nprint()\nfor i in range(3, 0, -1):\n    print(i, end=" ")',key='<b>range(a, b)</b> dừng <b>trước</b> b.'))
        L.append(PC('Lệnh: break, continue, for…else','Điều khiển vòng lặp',
         '[t:break]       [t:continue]       [t:for] … [t:else]:',
         [('break','thoát NGAY vòng lặp chứa nó (chỉ một tầng).'),('continue','bỏ phần còn lại của vòng này, sang vòng kế tiếp.'),('else của for','chạy nếu vòng lặp kết thúc bình thường (KHÔNG bị break).')],
         'for i in range(1, 8):\n    if i % 2 == 0:\n        continue\n    if i > 5:\n        break\n    print(i, end=" ")\nelse:\n    print("hết")',key='Vòng bị <b>break</b> thì <b>else không chạy</b>.'))
    if deck=='p2c':
        L.append(PC('Lệnh: while','Vòng lặp theo điều kiện',
         '[t:while] [a:điều_kiện]:\n    [v:khối lệnh]\n    [v:(cập nhật biến điều kiện)]',
         [('điều_kiện','kiểm tra TRƯỚC mỗi vòng; sai ngay từ đầu thì không chạy lần nào.'),('Cập nhật','phải có lệnh làm điều kiện tiến tới sai, nếu không sẽ lặp VÔ HẠN.'),('Dùng khi','không biết trước số vòng: tách chữ số, nhập đến khi đúng.')],
         'n = 1234\ns = 0\nwhile n > 0:\n    s += n % 10\n    n //= 10\nprint(s)',key='Tách chữ số: <b>n % 10</b> lấy chữ số cuối, <b>n //= 10</b> bỏ chữ số cuối.'))
    if deck=='p3a':
        L.append(PC('Lệnh: chỉ số và cắt lát xâu','Truy cập kí tự trong xâu',
         '[a:s][[a:i]]       [a:s][[a:a]:[a:b]:[a:k]]       [t:len]([a:s])',
         [('s[i]','kí tự ở vị trí i; bắt đầu từ 0; s[-1] là kí tự cuối.'),('s[a:b]','từ a đến b−1; bỏ trống thì mặc định đầu/cuối.'),('s[a:b:k]','bước k; <code>s[::-1]</code> đảo ngược xâu.'),('len(s)','số kí tự (kể cả dấu cách).'),('Bất biến','không gán được s[0] = "x" (lỗi TypeError).')],
         's = "informatics"\nprint(s[0], s[-1], len(s))\nprint(s[2:6], s[:3], s[::2])\nprint(s[::-1])',key='Chỉ số từ <b>0</b>; cắt lát <b>không gồm</b> vị trí b.'))
        L.append(PC('Lệnh: các hàm xử lí xâu','Hàm thường dùng của xâu',
         '[a:s].[t:upper]()   [t:lower]()   [t:strip]()   [t:split]([a:sep])\n[a:sep].[t:join]([a:danh_sách])   [a:s].[t:replace]([a:cũ], [a:mới])   [a:s].[t:find]([a:t])',
         [('upper / lower','đổi hết sang chữ HOA / thường (trả về xâu mới).'),('strip()','xóa khoảng trắng hai đầu.'),('split(sep)','tách xâu thành list; không sep thì tách theo khoảng trắng.'),('join(ds)','ghép các xâu trong list, giữa là sep.'),('replace(cũ, mới)','thay mọi xuất hiện của cũ bằng mới.'),('find(t)','vị trí đầu tiên của t, không thấy trả −1.')],
         's = "  Tin hoc 12  "\nt = s.strip()\nprint(t.upper(), t.split())\nprint("-".join(t.split()))\nprint(t.replace("12", "11"), t.find("hoc"))',key='Hàm xâu <b>trả về xâu mới</b>, không sửa xâu gốc.'))
    if deck=='p3b':
        L.append(PC('Lệnh: các hàm của list','Thêm, xóa, tìm trong danh sách',
         '[a:a].[t:append]([a:x])   [t:insert]([a:i], [a:x])   [t:pop]([a:i])   [t:remove]([a:x])\n[a:a].[t:sort]()   [t:reverse]()   [t:index]([a:x])   [t:count]([a:x])',
         [('append(x)','thêm x vào cuối.'),('insert(i, x)','chèn x vào vị trí i.'),('pop(i)','lấy ra và trả về phần tử ở i (mặc định cuối).'),('remove(x)','xóa x đầu tiên tìm thấy.'),('sort()','sắp tăng dần TẠI CHỖ, trả về None.'),('index / count','vị trí đầu tiên / số lần xuất hiện của x.')],
         'a = [5, 2, 9, 2]\na.append(7); a.insert(1, 4)\nprint(a, a.pop(), a.count(2))\na.sort()\nprint(a, a.index(9))',key='<b>sort()</b> sửa trực tiếp và trả về <b>None</b>; muốn bản mới dùng <b>sorted(a)</b>.'))
        L.append(PC('Lệnh: dict và set','Từ điển và tập hợp',
         '[a:d] = {[v:khóa]: [v:giá_trị], …}   [a:d][[a:khóa]]   [a:d].[t:get]([a:khóa], [a:mặc_định])\n[a:s] = {[v:1], [v:2]}   [a:s].[t:add]([a:x])   [t:in]',
         [('dict','ánh xạ khóa → giá trị; truy cập nhanh theo khóa.'),('d[k] = v','thêm hoặc sửa; d[k] khi k chưa có sẽ báo KeyError.'),('d.get(k, m)','lấy giá trị, không có thì trả m (không lỗi).'),('set','tập hợp: không trùng, không thứ tự.'),('x in s','kiểm tra thuộc rất nhanh.')],
         'd = {"An": 9}\nd["Bình"] = 8\nprint(d.get("Chi", 0), len(d))\nfor k in d:\n    print(k, d[k])\nprint(len({1, 2, 2, 3}))',key='Đếm tần suất: <b>d[x] = d.get(x, 0) + 1</b>.'))
    if deck=='p3c':
        L.append(PC('Lệnh: ma trận (list lồng)','Danh sách hai chiều',
         '[a:m] = [[[v:1], [v:2]], [[v:3], [v:4]]]   [a:m][[a:i]][[a:j]]\n[[t:0] [t:for] _ [t:in] [t:range]([a:cột])] [t:for] _ [t:in] [t:range]([a:hàng])',
         [('m[i][j]','phần tử hàng i, cột j (đều bắt đầu từ 0).'),('len(m)','số hàng; len(m[0]) là số cột.'),('Khởi tạo','dùng list comprehension; KHÔNG dùng <code>[[0]*3]*3</code> (các hàng trỏ cùng một list).')],
         'm = [[0] * 3 for _ in range(2)]\nm[1][2] = 5\nprint(m, len(m), len(m[0]))\nfor row in m:\n    print(row)',key='<b>[[0]*3]*3</b> làm 3 hàng <b>dùng chung</b> một list.'))
    if deck=='p4a':
        L.append(PC('Lệnh: def và return','Định nghĩa hàm',
         '[t:def] [a:tên_hàm]([a:tham_số_1], [a:tham_số_2]=[v:mặc_định]):\n    [v:khối lệnh]\n    [t:return] [a:giá_trị]',
         [('def','từ khóa định nghĩa hàm; dòng kết thúc bằng <b>:</b>.'),('tham số','biến nhận giá trị khi gọi; có thể có giá trị mặc định.'),('return','trả kết quả và KẾT THÚC hàm; có thể trả nhiều giá trị (tuple).'),('Không return','hàm trả về None.'),('Gọi hàm','<code>tên_hàm(đối_số)</code>; đối số có thể truyền theo vị trí hoặc theo tên.')],
         'def tb(a, b=0):\n    return (a + b) / 2, a * b\nprint(tb(6, 4))\nprint(tb(8))\nx, y = tb(b=2, a=6)\nprint(x, y)',key='Biến tạo trong hàm là <b>cục bộ</b>; ngoài hàm không dùng được.'))
    if deck=='p4b':
        L.append(PC('Lệnh: try – except','Bắt và xử lí lỗi',
         '[t:try]:\n    [v:lệnh có thể gây lỗi]\n[t:except] [a:LoạiLỗi]:\n    [v:xử lí khi có lỗi]\n[t:finally]:\n    [v:luôn chạy]',
         [('try','đặt đoạn lệnh có thể lỗi.'),('except LoạiLỗi','chạy khi xảy ra đúng loại lỗi đó (ValueError, ZeroDivisionError, IndexError…).'),('finally','luôn chạy, dù có lỗi hay không.'),('Thứ tự','except đặt từ lỗi cụ thể đến lỗi chung.')],
         'try:\n    n = int("abc")\n    print(10 // n)\nexcept ValueError:\n    print("không phải số")\nexcept ZeroDivisionError:\n    print("chia 0")\nfinally:\n    print("xong")',key='Lệnh gây lỗi dừng ngay, các lệnh sau trong try <b>không chạy</b>.'))
    if deck=='p6b':
        L.append(PC('Lệnh: sort, sorted, key','Sắp xếp trong Python',
         '[a:a].[t:sort]([a:key]=[v:hàm], [a:reverse]=[v:True])\n[t:sorted]([a:iterable], [a:key]=[v:hàm], [a:reverse]=[v:True])',
         [('sort()','sắp xếp TẠI CHỖ list a, trả về None.'),('sorted(x)','trả về list MỚI đã sắp, giữ nguyên x.'),('reverse=True','sắp giảm dần.'),('key','hàm chọn khóa so sánh: <code>key=len</code>, <code>key=lambda p: p[1]</code>.'),('Ổn định','các phần tử bằng khóa giữ thứ tự ban đầu.')],
         'a = ["bb", "a", "ccc", "dd"]\nprint(sorted(a))\nprint(sorted(a, key=len, reverse=True))\na.sort(); print(a)',key='<b>sorted</b> không đổi bản gốc; <b>sort</b> đổi và trả về None.'))
    return with_ex(c,B,L,XM_PY)

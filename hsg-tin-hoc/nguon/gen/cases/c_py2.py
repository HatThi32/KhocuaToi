from lib import *
# ===== p3 =====
put('p3',0,
 py('Chỉ số dương và âm','s = "Tin hoc"\nprint(s[0], s[2], s[-1], s[-3])\nprint(len(s))',
  p=['Xâu "Tin hoc" có 7 kí tự, kể cả dấu cách. Hãy kẻ bảng chỉ số:','  T  i  n  ␣  h  o  c\n  0  1  2  3  4  5  6   (chỉ số dương)\n -7 -6 -5 -4 -3 -2 -1   (chỉ số âm)'],
  steps=['s[0] = "T"; s[2] = "n".','s[-1] = "c" (kí tự cuối); s[-3] = "h".','len(s) = 7; chỉ số hợp lệ từ -7 đến 6.'],
  err='s[7] gây IndexError vì chỉ số lớn nhất là 6.'),
 py('Cắt lát s[a:b]: lấy từ a đến TRƯỚC b','s = "0123456789"\nprint(s[2:5])\nprint(s[:3])\nprint(s[7:])\nprint(s[-3:])\nprint(s[3:100])',
  steps=['s[2:5]: vị trí 2,3,4 → "234".','Bỏ a: bắt đầu từ đầu. Bỏ b: đi tới cuối.','s[-3:]: ba kí tự cuối "789".','Cắt lát vượt quá độ dài KHÔNG báo lỗi, chỉ lấy phần có.'],why='Độ dài kết quả = b − a (khi hợp lệ): 5 − 2 = 3.'),
 py('Bước nhảy và đảo ngược','s = "0123456789"\nprint(s[::2])\nprint(s[1::3])\nprint(s[::-1])\nprint(s[8:2:-2])',
  steps=['s[::2]: bước 2 → 0,2,4,6,8.','s[1::3]: từ 1, bước 3 → 1,4,7.','s[::-1]: bước âm đảo chiều toàn xâu.','s[8:2:-2]: từ 8 lùi, bước 2, dừng trước vị trí 2 → 8,6,4.'],err='Với bước âm, quên đảo vị trí a, b (a phải lớn hơn b).'),
 py('Kiểm tra xâu đối xứng (palindrome)','def doi_xung(s):\n    return s == s[::-1]\nprint(doi_xung("radar"), doi_xung("tin"))\nprint(doi_xung("abba"))',steps=['s[::-1] là xâu đảo ngược.','So sánh với chính nó: bằng nhau thì đối xứng.']),
 py('Các hàm xử lí xâu hay gặp','s = "  Ha Noi, Hue  "\nprint(s.strip())\nprint(s.upper())\nprint(s.strip().split(", "))\nprint(s.count("H"), s.find("Hue"), s.replace("H", "h"))\nprint("-".join(["a", "b", "c"]))',
  steps=['strip() bỏ khoảng trắng hai đầu.','split(", ") cắt thành danh sách.','count đếm số lần xuất hiện; find trả về vị trí đầu tiên (hoặc -1).','replace trả về xâu MỚI; xâu gốc không đổi.','join nối các phần tử bằng chuỗi đứng trước dấu chấm.'],err='Tưởng s.replace(...) đổi trực tiếp s.'))
put('p3',1,
 py('Xâu bất biến: gán từng kí tự gây lỗi','s = "Tin"\ntry:\n    s[0] = "X"\nexcept TypeError as e:\n    print("Lỗi:", e)\ns = "X" + s[1:]\nprint(s)',
  steps=['Không sửa được từng kí tự của xâu.','Muốn đổi: tạo xâu mới bằng cắt lát và nối.']),
 py('Gán b = a không tạo bản sao','a = [1, 2, 3]\nb = a\nc = a[:]\nb.append(4)\nprint(a, b, c)\nprint(a is b, a is c)',
  steps=['b = a: b và a cùng là TÊN của một danh sách.','b.append(4) thêm vào danh sách chung nên a cũng thấy.','c = a[:] tạo bản sao độc lập nên không đổi.','is kiểm tra có phải cùng một đối tượng.'],err='Muốn bản sao mà viết b = a.'),
 py('Hàm làm thay đổi danh sách được truyền vào','def them(ds):\n    ds.append(99)\nx = [1]\nthem(x)\nprint(x)\ndef them2(ds):\n    ds = ds + [99]\ny = [1]\nthem2(y)\nprint(y)',
  steps=['them: ds cùng trỏ tới x, append sửa tại chỗ nên x đổi.','them2: ds + [99] tạo danh sách mới gán lại cho tên ds (cục bộ), y không đổi.'],why='Phân biệt "sửa tại chỗ" (append, sort) với "tạo đối tượng mới" (+, sorted).'),
 py('Các phương thức danh sách thay đổi tại chỗ','a = [5, 2, 8]\na.append(1)\na.insert(0, 9)\nprint(a)\na.remove(2)\nprint(a)\nx = a.pop()\nprint(x, a)\na.sort()\nprint(a)\nprint(sorted(a, reverse=True), a)',
  steps=['insert(0, 9) chèn vào đầu.','remove(2) xoá phần tử có GIÁ TRỊ 2 (lần đầu).','pop() xoá và trả về phần tử cuối.','sort() sắp xếp tại chỗ, trả về None; sorted(a) trả về danh sách mới.'],err='Viết a = a.sort() nên a thành None.'),
 py('Bản sao nông với danh sách lồng nhau','import copy\na = [[1, 2], [3]]\nb = a.copy()\nc = copy.deepcopy(a)\na[0].append(9)\nprint(b)\nprint(c)',steps=['copy() chỉ sao chép lớp ngoài; các danh sách con vẫn dùng chung.','deepcopy sao chép sâu, độc lập hoàn toàn.']))
put('p3',2,
 py('Chỉ số m[i][j]: hàng i, cột j','m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nprint(m[0][2], m[2][0], m[1][1])\nprint(m[1])\nprint([r[0] for r in m])',
  p=['Ma trận 3 × 3:','  1 2 3\n  4 5 6\n  7 8 9'],steps=['m[0][2]: hàng 0, cột 2 → 3.','m[1] là cả hàng 1: [4, 5, 6].','Lấy cột 0: duyệt từng hàng r rồi r[0].']),
 py('Đường chéo chính và đường chéo phụ','m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\nn = 3\nchinh = sum(m[i][i] for i in range(n))\nphu = sum(m[i][n - 1 - i] for i in range(n))\nprint(chinh, phu)',
  steps=['Chéo chính: i == j → 1 + 5 + 9 = 15.','Chéo phụ: i + j == n − 1 → m[0][2] + m[1][1] + m[2][0] = 3 + 5 + 7 = 15.']),
 py('Duyệt hai vòng lồng: tổng từng hàng và từng cột','m = [[1, 2, 3], [4, 5, 6]]\nfor i in range(len(m)):\n    print("hàng", i, sum(m[i]))\nfor j in range(len(m[0])):\n    print("cột", j, sum(m[i][j] for i in range(len(m))))',
  steps=['len(m) là số hàng; len(m[0]) là số cột.','sum(m[i]) tổng một hàng.','Tổng cột: cố định j, chạy i qua các hàng.']),
 py('Tạo ma trận đúng và sai','n = 3\nsai = [[0] * n] * n\nsai[0][0] = 5\nprint(sai)\nd = [[0] * n for _ in range(n)]\nd[0][0] = 5\nprint(d)',
  steps=['[[0]*n]*n tạo n tham chiếu tới CÙNG một hàng; sửa một chỗ thì mọi hàng đổi.','[[0]*n for _ in range(n)] tạo n hàng riêng biệt.'],err='Dùng [[0]*n]*n để tạo ma trận.'),
 py('Chuyển vị ma trận','m = [[1, 2, 3], [4, 5, 6]]\nt = [[m[i][j] for i in range(2)] for j in range(3)]\nprint(t)',steps=['Hàng j của t là cột j của m: t[j][i] = m[i][j].','Ma trận 2 × 3 thành 3 × 2.']))
# ===== p4 =====
put('p4',0,
 py('Hàm có tham số và giá trị trả về','def binh_phuong(x):\n    return x * x\nprint(binh_phuong(4))\nprint(binh_phuong(2) + binh_phuong(3))\ndef chao(ten):\n    print("Chào", ten)\nkq = chao("An")\nprint(kq)',
  steps=['def khai báo hàm; return trả giá trị về chỗ gọi.','Hàm gọi trong biểu thức được thay bằng giá trị trả về: 4 + 9 = 13.','Hàm không có return sẽ trả về None.'],err='Dùng print trong hàm rồi nhầm với return.'),
 py('Tham số mặc định và gọi theo tên','def luy_thua(a, b=2):\n    return a ** b\nprint(luy_thua(5))\nprint(luy_thua(2, 5))\nprint(luy_thua(b=3, a=2))',steps=['Không truyền b thì dùng mặc định 2.','Gọi theo tên cho phép đảo thứ tự.']),
 py('Hàm trả về nhiều giá trị','def min_max(ds):\n    return min(ds), max(ds)\nnho, lon = min_max([4, 9, 1])\nprint(nho, lon)\nprint(min_max([2, 7]))',steps=['Trả nhiều giá trị là trả về một bộ (tuple).','Có thể tách ngay thành hai biến.']),
 py('Phạm vi biến: biến cục bộ và toàn cục','x = 10\ndef f():\n    x = 5\n    return x\nprint(f(), x)\ndef g():\n    return x + 1\nprint(g())\ndef h():\n    global x\n    x = 99\nh()\nprint(x)',
  steps=['Trong f, x = 5 tạo biến CỤC BỘ, không đổi x toàn cục.','g chỉ đọc x nên dùng được x toàn cục.','h dùng global nên gán đổi được x ngoài.'],err='Gán x += 1 trong hàm mà không khai báo global gây UnboundLocalError.'),
 py('Lỗi UnboundLocalError điển hình','x = 10\ndef tang():\n    x += 1\n    return x\ntry:\n    tang()\nexcept UnboundLocalError as e:\n    print("Lỗi:", e)',steps=['Vì có phép gán x += 1 nên Python coi x là biến cục bộ.','Nhưng x cục bộ chưa có giá trị khi cộng → lỗi.']))
put('p4',1,
 py('Lỗi cú pháp, lỗi khi chạy, lỗi logic','print(10 / 2)\n# Lỗi logic: tính trung bình sai\na, b = 4, 6\nprint(a + b / 2)\nprint((a + b) / 2)',
  steps=['Lỗi cú pháp (SyntaxError): viết sai quy tắc, chương trình không chạy (ví dụ thiếu dấu hai chấm).','Lỗi khi chạy (runtime): chạy được rồi mới dừng, ví dụ chia cho 0.','Lỗi logic: chạy không báo lỗi nhưng kết quả sai. Dòng a + b / 2 cho 7.0, đúng phải là (a + b) / 2 = 5.0.'],why='Lỗi logic khó nhất vì không có thông báo; phải kiểm thử bằng dữ liệu mẫu.'),
 py('try – except bắt đúng loại lỗi','def chia(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return "Không chia được cho 0"\nprint(chia(6, 3))\nprint(chia(1, 0))\ntry:\n    n = int("abc")\nexcept ValueError:\n    print("Không phải số")',steps=['Nếu try xảy ra lỗi khớp, chuyển sang except tương ứng.','Mỗi loại lỗi một except; không bắt hết bằng except trống.']),
 py('else và finally','try:\n    n = int("12")\nexcept ValueError:\n    print("lỗi")\nelse:\n    print("không lỗi, n =", n)\nfinally:\n    print("luôn chạy")',steps=['else chạy khi KHÔNG có lỗi.','finally luôn chạy dù có lỗi hay không.']),
 py('Các lỗi thường gặp và tên của chúng','for code in ("1/0", "int(\'x\')", "[1,2][5]", "{}[\'k\']", "undefined_name"):\n    try:\n        eval(code)\n    except Exception as e:\n        print(type(e).__name__)',
  steps=['1/0 → ZeroDivisionError.','int("x") → ValueError (đúng kiểu nhưng giá trị không hợp lệ).','[1,2][5] → IndexError (chỉ số vượt).','{}["k"] → KeyError (khoá không có).','Tên chưa định nghĩa → NameError.'],why='Đề thi hay cho đoạn mã và hỏi loại lỗi sẽ xảy ra.'))
put('p4',2,
 py('Kiểm thử bằng assert với nhiều loại dữ liệu','def so_chan(ds):\n    return sum(1 for x in ds if x % 2 == 0)\nassert so_chan([2, 4, 5]) == 2\nassert so_chan([]) == 0\nassert so_chan([1, 3]) == 0\nprint("Qua mọi ca kiểm thử")',
  steps=['Ca bình thường: [2,4,5] cho 2.','Ca biên: danh sách rỗng cho 0.','Ca không có số chẵn cho 0.'],why='Chọn bộ kiểm thử gồm: ca thường, ca biên (rỗng, 1 phần tử, lớn nhất/nhỏ nhất), ca đặc biệt.'),
 py('assert thất bại báo AssertionError','def gap_doi(x):\n    return x + x\ntry:\n    assert gap_doi(3) == 7, "gấp đôi 3 phải là 6"\nexcept AssertionError as e:\n    print("Sai:", e)',steps=['Biểu thức sau assert sai nên báo lỗi với nội dung kèm theo.']),
 txt('Quy trình gỡ lỗi (debug)',['Khi chương trình cho kết quả sai, hãy làm theo thứ tự này.'],steps=['Chạy lại với dữ liệu nhỏ nhất tái hiện được lỗi.','In giá trị biến sau từng bước hoặc trace bằng tay.','Tìm dòng đầu tiên mà giá trị khác dự đoán.','Sửa một chỗ, chạy lại tất cả ca kiểm thử.']))
# ===== p5 =====
put('p5',0,
 txt('Độ phức tạp là gì: đo số phép toán theo n, không đo giây',['Cùng một thuật toán chạy nhanh hay chậm tuỳ máy, nhưng số phép toán theo kích thước dữ liệu n thì không đổi. Ta chỉ giữ số hạng lớn nhất và bỏ hệ số.'],
  code='3n² + 5n + 7   →  O(n²)\n100n + 5       →  O(n)\n7              →  O(1)\nlog₂ n + 4     →  O(log n)',lang='text',steps=['Bỏ số hạng bậc thấp (5n, 7).','Bỏ hệ số (3).'],err='Giữ hệ số 3 trong kết quả O(3n²).'),
 txt('Thứ tự tăng của các độ phức tạp',['Nhớ dãy từ nhanh tới chậm:'],code='O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ)',lang='text',
  steps=['n = 1000: log₂ n ≈ 10; n = 1000; n log n ≈ 10 000; n² = 1 000 000.','n² với n = 100 000 đã là 10¹⁰: quá chậm; cần thuật toán O(n log n).']),
 txt('Trường hợp tốt nhất, trung bình, xấu nhất',['Ví dụ tìm tuần tự x trong danh sách n phần tử.'],steps=['Tốt nhất: x ở đầu, 1 phép so sánh: O(1).','Xấu nhất: x ở cuối hoặc không có, n phép so sánh: O(n).','Trung bình: khoảng n/2 phép: O(n).'],why='Khi đề không nói rõ, mặc định đánh giá trường hợp xấu nhất.'))
put('p5',1,
 py('Một vòng lặp: O(n)','n = 10\nops = 0\nfor i in range(n):\n    ops += 1\nprint(ops)',steps=['Thân vòng chạy n lần → n phép → O(n).']),
 py('Hai vòng lồng độc lập: O(n²)','n = 10\nops = 0\nfor i in range(n):\n    for j in range(n):\n        ops += 1\nprint(ops)',steps=['Vòng trong luôn chạy n lần, ngoài n lần → n × n = 100 → O(n²).']),
 py('Vòng trong phụ thuộc i: vẫn O(n²)','n = 10\nops = 0\nfor i in range(n):\n    for j in range(i):\n        ops += 1\nprint(ops)',steps=['Tổng = 0 + 1 + … + 9 = 45 = n(n−1)/2.','Bỏ hệ số 1/2 và số hạng bậc thấp → O(n²).']),
 py('Vòng nhân đôi: O(log n)','n = 1000\ni = 1\nops = 0\nwhile i < n:\n    i *= 2\n    ops += 1\nprint(ops)',steps=['i: 1, 2, 4, 8, …, 1024: gấp đôi mỗi lần.','Số lần ≈ log₂ n = 10 → O(log n).'],err='Nhầm O(log n) với O(n) vì thấy có while.'),
 py('Hai khối nối tiếp: cộng rồi lấy số hạng lớn nhất','n = 8\nops = 0\nfor i in range(n):\n    ops += 1\nfor i in range(n):\n    for j in range(n):\n        ops += 1\nprint(ops)',steps=['Khối 1: n; khối 2: n². Tổng n + n² = 72.','Lấy số hạng lớn nhất → O(n²).']))
# ===== p6 =====
put('p6',0,
 py('Tìm kiếm nhị phân: theo dõi từng bước','a = [2, 5, 8, 12, 16, 23, 38]\nx = 23\ntrai, phai = 0, len(a) - 1\nbuoc = 0\nwhile trai <= phai:\n    giua = (trai + phai) // 2\n    buoc += 1\n    print("giữa =", giua, "a[giữa] =", a[giua])\n    if a[giua] == x:\n        print("thấy ở vị trí", giua, "sau", buoc, "bước")\n        break\n    elif a[giua] < x:\n        trai = giua + 1\n    else:\n        phai = giua - 1',
  p=['Điều kiện bắt buộc: danh sách đã sắp xếp.'],steps=['Lần 1: trái=0, phải=6 → giữa=3 (12). 12 < 23 nên bỏ nửa trái: trái=4.','Lần 2: giữa=5 (23): bằng x → tìm thấy.'],why='Mỗi bước loại một nửa, nên tối đa khoảng log₂ n bước.'),
 py('Nhị phân khi không có phần tử','a = [2, 5, 8, 12]\nx = 6\ntrai, phai = 0, len(a) - 1\nwhile trai <= phai:\n    giua = (trai + phai) // 2\n    print(trai, phai, giua)\n    if a[giua] == x:\n        break\n    elif a[giua] < x:\n        trai = giua + 1\n    else:\n        phai = giua - 1\nelse:\n    print("không có", x)',steps=['Khi trái > phải thì dừng: không còn khoảng nào để tìm.'],err='Đặt phai = giua thay vì giua − 1 có thể lặp vô hạn.'),
 txt('So sánh số bước tuần tự và nhị phân',['Với n phần tử:'],code='n = 1 000 000\ntuần tự : tối đa 1 000 000 phép so sánh\nnhị phân: tối đa  ≈ 20 phép (vì 2²⁰ ≈ 1 triệu)',lang='text',err='Dùng nhị phân trên dãy chưa sắp xếp cho kết quả sai.'))
put('p6',1,
 py('Sắp xếp chọn: trace từng lượt','a = [5, 3, 8, 1]\nn = len(a)\nfor i in range(n - 1):\n    k = i\n    for j in range(i + 1, n):\n        if a[j] < a[k]:\n            k = j\n    a[i], a[k] = a[k], a[i]\n    print("sau lượt", i + 1, a)',
  steps=['Lượt 1: tìm số nhỏ nhất (1, ở vị trí 3), đổi chỗ với vị trí 0 → [1,3,8,5].','Lượt 2: nhỏ nhất của phần còn lại là 3, đã đúng chỗ → không đổi.','Lượt 3: nhỏ nhất của [8,5] là 5, đổi → [1,3,5,8].'],why='Sắp xếp chọn luôn thực hiện n(n−1)/2 phép so sánh dù dữ liệu thế nào → O(n²).'),
 py('Sắp xếp nổi bọt: trace','a = [5, 1, 4, 2]\nn = len(a)\nfor i in range(n - 1):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n    print("sau lượt", i + 1, a)',steps=['Mỗi lượt so sánh cặp kề nhau, "nổi" số lớn nhất về cuối.','Sau lượt 1 số lớn nhất đã ở cuối; cần tối đa n − 1 lượt.']),
 py('Sắp xếp chèn: trace','a = [4, 3, 2, 5]\nfor i in range(1, len(a)):\n    x = a[i]\n    j = i - 1\n    while j >= 0 and a[j] > x:\n        a[j + 1] = a[j]\n        j -= 1\n    a[j + 1] = x\n    print("sau i =", i, a)',steps=['Phần bên trái i luôn đã sắp xếp.','Lấy a[i] chèn vào đúng chỗ bằng cách dịch các phần tử lớn hơn sang phải.']),
 txt('Chọn thuật toán nào?',['Cả ba đều O(n²) ở trường hợp xấu nhất.'],code='Chọn : luôn n(n−1)/2 so sánh, ít đổi chỗ nhất\nNổi bọt: dễ cài; nếu thêm cờ dừng sớm thì dãy đã sắp xếp chỉ O(n)\nChèn  : rất nhanh khi dãy gần sắp xếp (gần O(n))',lang='text'))
put('p6',2,
 txt('Đếm số lần đổi chỗ trong nổi bọt',['Ví dụ [3, 2, 1].'],steps=['Lượt 1: (3,2) đổi → [2,3,1]; (3,1) đổi → [2,1,3]. 2 lần.','Lượt 2: (2,1) đổi → [1,2,3]. 1 lần.','Tổng 3 lần = số cặp ngược (nghịch thế) của dãy.']),
 py('Hàm sort và sorted của Python','a = [4, 1, 3]\nprint(sorted(a), a)\nb = [("An", 9), ("Binh", 7), ("Chi", 9)]\nprint(sorted(b, key=lambda t: t[1], reverse=True))\na.sort()\nprint(a)',steps=['sorted trả về danh sách mới.','key chỉ rõ tiêu chí; sắp xếp ổn định nên An đứng trước Chi khi cùng điểm.']))
# ===== p7 =====
put('p7',0,
 py('Đệ quy tính giai thừa: gọi xuống rồi trả về','def gt(n):\n    if n == 0:\n        return 1\n    return n * gt(n - 1)\nprint(gt(4))',
  steps=['Điều kiện dừng: gt(0) = 1.','gt(4) = 4 * gt(3) = 4 * 3 * gt(2) = 4 * 3 * 2 * gt(1) = 4*3*2*1*gt(0).','Khi chạm điều kiện dừng, kết quả được nhân ngược lại: 24.'],err='Thiếu điều kiện dừng gây RecursionError.'),
 py('Dãy Fibonacci đệ quy và số lần gọi','dem = 0\ndef fib(n):\n    global dem\n    dem += 1\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\nprint(fib(6), dem)',steps=['fib(0)=0, fib(1)=1.','Gọi trùng lặp rất nhiều: fib(6) cần 25 lần gọi, tăng gần gấp đôi mỗi khi n tăng thêm 1.'],why='Đây là lí do Fibonacci đệ quy thuần có độ phức tạp mũ O(2ⁿ).'),
 py('Đệ quy tính tổng 1..n và tổng chữ số','def tong(n):\n    return 0 if n == 0 else n + tong(n - 1)\ndef tcs(n):\n    return 0 if n == 0 else n % 10 + tcs(n // 10)\nprint(tong(5), tcs(2468))',steps=['tong(5) = 5 + 4 + 3 + 2 + 1 = 15.','tcs(2468) = 8 + tcs(246) = 8 + 6 + 4 + 2 = 20.']),
 py('Đệ quy đảo xâu','def dao(s):\n    return s if len(s) <= 1 else dao(s[1:]) + s[0]\nprint(dao("abcd"))',steps=['dao("abcd") = dao("bcd") + "a" = (dao("cd") + "b") + "a" = ((dao("d") + "c") + "b") + "a" = "dcba".']))
put('p7',1,
 py('Chia để trị: tìm lớn nhất bằng cách chia đôi','def tim_max(a):\n    if len(a) == 1:\n        return a[0]\n    m = len(a) // 2\n    return max(tim_max(a[:m]), tim_max(a[m:]))\nprint(tim_max([3, 9, 2, 7, 5]))',steps=['Chia dãy làm hai nửa, giải từng nửa (bài toán nhỏ hơn).','Gộp: lấy max của hai kết quả.','Điều kiện dừng: dãy 1 phần tử.']),
 py('Luỹ thừa nhanh: chia đôi số mũ','def mu(a, n):\n    if n == 0:\n        return 1\n    t = mu(a, n // 2)\n    return t * t if n % 2 == 0 else t * t * a\nprint(mu(2, 10), mu(3, 5))',steps=['a^10 = (a^5)^2; a^5 = (a^2)^2 · a.','Chỉ cần khoảng log₂ n phép nhân thay vì n.']),
 txt('Ba bước của chia để trị',['Mẫu chung để nhận biết và trả lời tự luận.'],steps=['Chia: tách bài toán thành các bài toán con nhỏ hơn cùng dạng.','Trị: giải từng bài toán con (thường bằng đệ quy; nhỏ nhất thì giải trực tiếp).','Gộp: kết hợp lời giải các bài toán con.'],why='Ví dụ: tìm kiếm nhị phân, sắp xếp trộn, luỹ thừa nhanh.'))
# ===== p8 =====
put('p8',0,
 py('Ngăn xếp (LIFO): vào sau ra trước','st = []\nst.append(1)\nst.append(2)\nst.append(3)\nprint(st)\nprint(st.pop())\nprint(st.pop())\nprint(st)',steps=['append đẩy vào đỉnh (cuối danh sách).','pop lấy ra phần tử ở đỉnh: 3 rồi 2.','Phần tử vào sau cùng ra trước.']),
 py('Hàng đợi (FIFO): vào trước ra trước','from collections import deque\nq = deque()\nq.append("A")\nq.append("B")\nq.append("C")\nprint(q.popleft())\nprint(list(q))',steps=['append thêm vào cuối hàng.','popleft lấy ra ở ĐẦU hàng: A.','Dùng deque thay list.pop(0) vì lấy đầu list chậm O(n).']),
 py('Ứng dụng ngăn xếp: kiểm tra ngoặc đúng','def dung(s):\n    st = []\n    for c in s:\n        if c in "([":\n            st.append(c)\n        elif c in ")]":\n            if not st:\n                return False\n            t = st.pop()\n            if (c == ")" and t != "(") or (c == "]" and t != "["):\n                return False\n    return not st\nprint(dung("([])"), dung("(]"), dung("(("))',steps=['Gặp ngoặc mở: đẩy vào ngăn xếp.','Gặp ngoặc đóng: lấy ngoặc mở trên đỉnh, phải cùng loại.','Cuối cùng ngăn xếp rỗng mới đúng.']),
 py('Đảo xâu bằng ngăn xếp','st = []\nfor c in "abc":\n    st.append(c)\nkq = ""\nwhile st:\n    kq += st.pop()\nprint(kq)',steps=['Đẩy lần lượt a, b, c.','Lấy ra theo thứ tự ngược c, b, a.']),
 txt('Nhận biết nên dùng cấu trúc nào',['Hai câu hỏi giúp chọn nhanh.'],code='Việc xử lí theo "mới nhất trước" (hoàn tác, ngoặc, gọi hàm) → ngăn xếp\nViệc xử lí theo "đến trước, phục vụ trước" (xếp hàng, in ấn) → hàng đợi',lang='text'))

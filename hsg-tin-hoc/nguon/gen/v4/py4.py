# -*- coding: utf-8 -*-
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v3'))
from lib import *
S='Chương trình sau in ra kết quả nào?'
P=[]  # (id, tag, stem, code, [(mutant, lí do)], why)
def A(i,tag,code,muts,why,stem=S): P.append((i,tag,stem,code.strip('\n'),muts,why))
def sub(c,a,b): 
    assert a in c,(a,c); return c.replace(a,b,1)
c="""def them(x, ds=[]):
    ds.append(x)
    return ds
print(them(1), them(2), them(3, []), them(4))"""
A('mutdef','ham-pham-vi',c,[(sub(c,'ds=[]','ds=None').replace('    ds.append(x)','    ds = [] if ds is None else ds\n    ds.append(x)'),'nếu đối số mặc định được tạo mới mỗi lần gọi'),(sub(c,'them(4)','them(4, [])'),'nếu lần gọi cuối cũng truyền danh sách mới'),(sub(c,'them(3, [])','them(3)'),'nếu bỏ đối số thứ hai ở lần gọi thứ ba'),(sub(c,'print(them(1), them(2), them(3, []), them(4))','print(len(them(1)), len(them(2)), len(them(3, [])), len(them(4)))'),'nếu chỉ in độ dài danh sách')],'Giá trị mặc định ds=[] chỉ được tạo MỘT LẦN khi định nghĩa hàm, nên các lần gọi không truyền ds dùng chung một danh sách. Chú ý print đánh giá cả bốn lời gọi rồi mới in; danh sách dùng chung đã chứa cả 1, 2, 4.')
c="""hs = []
for i in range(3):
    hs.append(lambda: i * 10)
print([f() for f in hs])"""
A('closure','ham-pham-vi',c,[(sub(c,'lambda: i * 10','lambda i=i: i * 10'),'nếu mỗi hàm lưu giá trị i tại thời điểm tạo (đối số mặc định)'),(sub(c,'range(3)','range(1, 4)'),'nếu vòng lặp chạy từ 1 đến 3'),(sub(c,'i * 10','i + 10'),'nếu hàm cộng 10 thay vì nhân'),(sub(c,'[f() for f in hs]','[f() for f in hs[::-1]]'),'nếu gọi các hàm theo thứ tự ngược')],'Các lambda cùng tham chiếu biến i của vòng lặp, không lưu giá trị lúc tạo. Khi gọi, vòng lặp đã kết thúc với i = 2 nên cả ba hàm đều trả về 20.')
c="""a = [1, 2, 3]
b = a
b.append(4)
a = a + [5]
b += [6]
print(a, b)"""
A('alias','xau-danh-sach',c,[(sub(c,'b = a','b = a[:]'),'nếu b là bản sao độc lập của a'),(sub(c,'b += [6]','b = b + [6]'),'nếu b += [..] tạo danh sách mới thay vì sửa tại chỗ'),(sub(c,'a = a + [5]','a += [5]'),'nếu a cũng được nối tại chỗ'),(sub(c,'b.append(4)','b = b + [4]'),'nếu append được thay bằng phép nối tạo danh sách mới'),(sub(c,'a = a + [5]','a = a + [5, 5]'),'nếu nối hai số 5 vào a'),(sub(c,'b += [6]','b += [6, 6]'),'nếu nối hai số 6 vào b')],'b = a làm b và a cùng trỏ một danh sách; b.append(4) sửa danh sách chung. a = a + [5] tạo danh sách mới gán cho a (a tách khỏi b), còn b += [6] sửa tại chỗ danh sách cũ mà b giữ.')
c="""m = [[0] * 3] * 3
m[0][0] = 7
n = [[0] * 3 for _ in range(3)]
n[0][0] = 7
print(sum(r[0] for r in m), sum(r[0] for r in n))"""
A('rows','mang-2d',c,[(sub(c,'[[0] * 3] * 3','[[0] * 3 for _ in range(3)]'),'nếu m cũng được tạo bằng danh sách sinh'),(sub(c,'sum(r[0] for r in m)','m[0][0]'),'nếu chỉ lấy phần tử đã gán của m'),(sub(c,'sum(r[0] for r in n)','sum(r[0] for r in n) + 1'),'nếu cộng thừa 1'),(sub(c,'* 3] * 3','* 3] * 2'),'nếu m chỉ có hai hàng')],'[[0]*3]*3 nhân bản THAM CHIẾU tới cùng một hàng, nên gán m[0][0] làm đổi cả ba hàng: tổng cột đầu là 21. Với danh sách sinh, mỗi hàng là một danh sách riêng nên chỉ có n[0][0] đổi: tổng 7.')
c="""s = "abcdefghij"
print(s[::-3], s[1:-1:3], s[-4:-1][::-1])"""
A('slice2','xau',c,[(sub(c,'s[::-3]','s[::3]'),'nếu bước là +3'),(sub(c,'s[1:-1:3]','s[1:9:2]'),'nếu bước là 2'),(sub(c,'s[-4:-1][::-1]','s[-4:-1]'),'nếu không đảo ngược lát cắt'),(sub(c,'s[::-3]','s[-1:0:-3]'),'nếu dừng trước chỉ số 0')],'s[::-3] bắt đầu từ cuối, lùi 3: j,g,d,a. s[1:-1:3] lấy chỉ số 1,4,7: b,e,h. s[-4:-1] = "ghi", đảo thành "ihg".')
c="""dem = 0
def f(n):
    global dem
    dem += 1
    if n <= 2:
        return 1
    return f(n - 1) + f(n - 2)
print(f(7), dem)"""
A('fibcnt','de-quy',c,[(sub(c,'f(7)','f(6)'),'nếu gọi f(6)'),(sub(c,'dem += 1','dem += 2'),'nếu mỗi lời gọi tăng dem thêm 2'),(sub(c,'n <= 2','n <= 1'),'nếu điều kiện dừng là n <= 1'),(sub(c,'f(n - 2)','f(n - 3)'),'nếu nhánh thứ hai gọi f(n - 3)')],'f(n) trả về số Fibonacci thứ n (1, 1, 2, 3, 5, 8, 13). Số lời gọi T(n) = 1 + T(n-1) + T(n-2), T(1)=T(2)=1 nên T(7)=25: đệ quy không nhớ lặp lại rất nhiều lời gọi (độ phức tạp mũ).')
c="""def hanoi(n, a, b, c, ds):
    if n == 0:
        return
    hanoi(n - 1, a, c, b, ds)
    ds.append(a + b)
    hanoi(n - 1, c, b, a, ds)
ds = []
hanoi(4, 'A', 'C', 'B', ds)
print(len(ds), ds[0], ds[7], ds[-1])"""
A('hanoi','de-quy',c,[(sub(c,'hanoi(4','hanoi(3'),'nếu chỉ có 3 đĩa'),(sub(c,"ds[7]","ds[6]"),'nếu in phần tử thứ 7 (chỉ số 6)'),(sub(c,"ds.append(a + b)","ds.append(b + a)"),'nếu ghi cột đích trước cột nguồn'),(sub(c,"'A', 'C', 'B'","'A', 'B', 'C'"),'nếu đổi vai trò cột đích và cột trung gian')],'Tháp Hà Nội n đĩa cần 2^n - 1 lần chuyển: n = 4 cho 15. Phần tử đầu và cuối là nước đi đầu/cuối cùng theo thứ tự đệ quy; chạy thật chương trình để theo dõi.')
c="""t = "ba na na ba ba cam na"
d = {}
for w in t.split():
    d[w] = d.get(w, 0) + 1
kq = sorted(d.items(), key=lambda p: (-p[1], p[0]))
print(kq[0], kq[-1], len(kq))"""
A('wordcnt','cau-truc-du-lieu',c,[(sub(c,'(-p[1], p[0])','(p[1], p[0])'),'nếu sắp tăng dần theo số lần'),(sub(c,'(-p[1], p[0])','(-p[1],)'),'nếu hòa thì giữ thứ tự xuất hiện ban đầu'),(sub(c,'t.split()','t.split(" ")[:-1]'),'nếu bỏ sót từ cuối'),(sub(c,'-p[1], p[0]','-p[1], -len(p[0])'),'nếu hòa thì ưu tiên từ dài hơn'),(sub(c,'d.get(w, 0) + 1','d.get(w, 0) + 2'),'nếu mỗi từ được đếm thêm 2'),(sub(c,'print(kq[0], kq[-1], len(kq))','print(kq[1], kq[-1], len(kq))'),'nếu in phần tử thứ hai thay vì đầu tiên')],'Đếm: ba 3, na 3, cam 1. Khóa (-số lần, từ) sắp giảm dần theo số lần rồi tăng dần theo từ: ("ba",3) đứng trước ("na",3), "cam" cuối cùng; có 3 từ khác nhau.')
c="""kq = []
for n in range(2, 30):
    for d in range(2, n):
        if n % d == 0:
            break
    else:
        kq.append(n)
print(len(kq), kq[-3:], sum(kq) % 10)"""
A('forelse','vong-lap',c,[(sub(c,'range(2, 30)','range(2, 31)'),'nếu xét cả số 30'),(sub(c,'break\n    else:','pass\n    else:'),'nếu bỏ break (else luôn chạy)'),(sub(c,'range(2, n)','range(2, n // 2)'),'nếu chỉ thử ước đến n // 2 - 1'),(sub(c,'range(2, 30)','range(1, 30)'),'nếu bắt đầu từ n = 1')],'for ... else: khối else chạy khi vòng lặp KẾT THÚC mà không gặp break. Vì thế n được thêm vào kq khi không có ước nào trong [2, n): đó là các số nguyên tố nhỏ hơn 30 (10 số).')
c="""a = [5, 2, 8, 1, 9, 3]
dem = 0
for i in range(len(a) - 1):
    d = False
    for j in range(len(a) - 1 - i):
        if a[j] > a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]
            d = True
            dem += 1
    if not d:
        break
print(a, dem, i + 1)"""
A('bubble','sap-xep',c,[(sub(c,'a[j] > a[j + 1]','a[j] < a[j + 1]'),'nếu sắp giảm dần'),(sub(c,'dem += 1','dem += 2'),'nếu mỗi lần đổi chỗ tính 2'),(sub(c,'    if not d:\n        break\n',''),'nếu bỏ điều kiện dừng sớm'),(sub(c,'range(len(a) - 1 - i)','range(len(a) - 1)'),'nếu không bỏ qua phần đã nổi bọt')],'Sắp xếp nổi bọt: dem đếm số lần đổi chỗ (= số cặp nghịch thế), i + 1 là số lượt đã chạy tới lúc dừng (lượt không đổi chỗ vẫn tính).')
c="""a = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
x, l, r, b = 56, 0, len(a) - 1, 0
while l <= r:
    g = (l + r) // 2
    b += 1
    if a[g] == x:
        break
    if a[g] < x:
        l = g + 1
    else:
        r = g - 1
print(g, b)"""
A('bsearch','tim-kiem',c,[(sub(c,'x, l, r, b = 56','x, l, r, b = 72'),'nếu tìm 72'),(sub(c,'l = g + 1','l = g'),'nếu cập nhật l = g'),(sub(c,'(l + r) // 2','(l + r + 1) // 2'),'nếu chọn phần tử giữa lệch phải'),(sub(c,'b += 1','b += 2'),'nếu mỗi bước tính 2 phép so sánh')],'Tìm kiếm nhị phân: mỗi bước so với phần tử giữa rồi loại một nửa. In ra chỉ số tìm thấy g và số bước b (tối đa ⌈log2(n+1)⌉ = 4 bước với 10 phần tử).')
c="""kq = [i * j for i in range(1, 5) for j in range(i) if (i + j) % 2 == 1]
print(kq, sum(kq))"""
A('compr','xau-danh-sach',c,[(sub(c,'range(i)','range(1, i)'),'nếu j bắt đầu từ 1'),(sub(c,'== 1','== 0'),'nếu chọn tổng chẵn'),(sub(c,'range(1, 5)','range(1, 4)'),'nếu i chỉ đến 3'),(sub(c,'i * j','i + j'),'nếu tính tổng thay vì tích')],'Hai vòng for lồng nhau trong biểu thức sinh danh sách: i ngoài, j trong (j chạy 0..i-1). Giữ cặp có i + j lẻ, lấy tích i*j.')
c="""print(-7 // 2, -7 % 3, divmod(-17, 5), 7 // -2, 2 ** 3 ** 2 % 10)"""
A('floordiv','bieu-thuc',c,[(sub(c,'-7 // 2','int(-7 / 2)'),'nếu chia lấy phần nguyên theo hướng 0'),(sub(c,'2 ** 3 ** 2','(2 ** 3) ** 2'),'nếu lũy thừa kết hợp từ trái sang phải'),(sub(c,'divmod(-17, 5)','divmod(17, 5)'),'nếu bỏ dấu âm'),(sub(c,'-7 % 3','7 % -3'),'nếu đổi vị trí dấu âm')],'// làm tròn xuống (về -∞): -7 // 2 = -4. a % b có dấu của b: -7 % 3 = 2. divmod(-17,5) = (-4, 3). ** kết hợp từ PHẢI sang trái: 2 ** (3 ** 2) = 512.')
c="""a = [3, 8, 6, 5, 4, 10, 7]
for x in a:
    if x % 2 == 0:
        a.remove(x)
print(a)"""
A('remove','vong-lap',c,[(sub(c,'for x in a:','for x in a[:]:'),'nếu duyệt trên bản sao'),(sub(c,'== 0','== 1'),'nếu xóa phần tử lẻ'),(sub(c,'a.remove(x)','a.pop(0)'),'nếu xóa phần tử đầu mỗi lần'),(sub(c,'for x in a:','for x in a[::-1]:'),'nếu duyệt ngược trên bản sao')],'Xóa phần tử khi đang duyệt chính danh sách làm các phần tử còn lại dồn lên, vòng lặp bỏ qua phần tử đứng ngay sau phần tử bị xóa; vì vậy danh sách vẫn còn số chẵn.')
c="""def f():
    try:
        print('a', end='')
        return 'b'
    except ZeroDivisionError:
        print('c', end='')
    finally:
        print('d', end='')
    print('e', end='')
x = f()
print(x)
try:
    print(1 // 0, end='')
except ZeroDivisionError:
    print('X', end='')
else:
    print('Y', end='')
finally:
    print('Z')"""
A('tryfin','ngoai-le',c,[(sub(c,"return 'b'","1 // 0"),'nếu thân try gây lỗi chia cho 0'),(sub(c,'print(1 // 0, end=\'\')','print(1 // 1, end=\'\')'),'nếu phép chia ở đoạn sau không lỗi'),(sub(c,"    finally:\n        print('d', end='')\n    print('e', end='')","    print('e', end='')"),'nếu bỏ finally của hàm f'),(sub(c,"print('X', end='')","print('X')"),'nếu khối except xuống dòng')],'finally LUÔN chạy, kể cả khi try đã return: nên hàm in "ad" rồi trả "b" (dòng sau finally không chạy vì đã return). Ở đoạn thứ hai lỗi chia cho 0 xảy ra → except in X, bỏ qua else, finally in Z.')
c="""n, b = 0, 0
for ch in "1011":
    n = n * 2 + int(ch)
d, s = 83, ""
while d:
    s = str(d % 2) + s
    d //= 2
print(n, s, len(s))"""
A('bin','tinh-toan',c,[(sub(c,'s = str(d % 2) + s','s = s + str(d % 2)'),'nếu nối chữ số mới vào cuối (bị đảo)'),(sub(c,'n * 2 + int(ch)','n * 10 + int(ch)'),'nếu tính theo cơ số 10'),(sub(c,'d, s = 83','d, s = 85'),'nếu đổi 85 thay vì 83'),(sub(c,'"1011"','"1101"'),'nếu chuỗi nhị phân là 1101')],'Đọc "1011" theo sơ đồ Horner: n = n*2 + chữ số cho 11. Đổi 83 sang nhị phân bằng chia 2 liên tiếp, chữ số mới ghép vào ĐẦU xâu: 1010011 (7 chữ số).')
c="""n, k, dem = 27, 0, 0
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    k += 1
    if n > 100:
        dem += 1
print(k, dem)"""
A('collatz','vong-lap',c,[(sub(c,'n, k, dem = 27','n, k, dem = 7'),'nếu bắt đầu từ n = 7'),(sub(c,'n > 100','n > 1000'),'nếu ngưỡng là 1000'),(sub(c,'3 * n + 1','3 * n - 1'),'nếu công thức là 3n - 1'),(sub(c,'n % 2 == 0','n % 3 == 0'),'nếu kiểm tra chia hết cho 3'),(sub(c,'k += 1','k += 2'),'nếu mỗi bước tính 2'),(sub(c,'dem += 1','dem += 2'),'nếu mỗi lần vượt ngưỡng tính 2')],'Dãy Collatz bắt đầu từ 27 cần 111 bước; biến dem đếm số bước mà giá trị vượt 100. Chạy thật để có kết quả chính xác.')
c="""a = [3, 1, 4, 1, 5, 9, 2, 6]
k, dem = 7, 0
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == k:
            dem += 1
print(dem)"""
A('pairs','tinh-toan',c,[(sub(c,'range(i + 1, len(a))','range(len(a))'),'nếu j chạy từ 0 (đếm cả ghép hai chiều và ghép với chính nó)'),(sub(c,'k, dem = 7','k, dem = 6'),'nếu tổng cần tìm là 6'),(sub(c,'range(i + 1, len(a))','range(i, len(a))'),'nếu j bắt đầu từ i (có ghép với chính nó)'),(sub(c,'== k','>= k'),'nếu đếm cặp có tổng ít nhất k')],'Đếm các cặp chỉ số i < j có tổng bằng 7: (3,4), (1,6), (1,6) (hai số 1 khác vị trí), (5,2) → 4 cặp.')
c="""g = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
t = [[g[i][j] for i in range(3)] for j in range(4)]
bien = sum(g[0]) + sum(g[-1]) + sum(r[0] + r[-1] for r in g[1:-1])
print(t[1], t[3][2], bien)"""
A('grid','mang-2d',c,[(sub(c,'for r in g[1:-1]','for r in g'),'nếu tính cả hàng đầu và hàng cuối hai lần'),(sub(c,'t[1]','t[0]'),'nếu in hàng 0 của ma trận chuyển vị'),(sub(c,'t[3][2]','t[2][3]'),'nếu chỉ số bị đảo'),(sub(c,'sum(g[-1])','sum(g[1])'),'nếu lấy nhầm hàng giữa')],'Ma trận chuyển vị t[j][i] = g[i][j]. t[1] là cột 1 của g, t[3][2] = g[2][3]. "bien" cộng hàng đầu, hàng cuối và hai phần tử hai đầu của các hàng giữa.')
c="""d = dict(zip("abcab", [1, 2, 3, 4, 5]))
e = {v: k for k, v in d.items()}
s1, s2 = set("hello"), set("world")
print(d, len(e), sorted(s1 ^ s2), len(s1 & s2))"""
A('dictset','cau-truc-du-lieu',c,[(sub(c,'dict(zip("abcab", [1, 2, 3, 4, 5]))','dict(zip("abc", [1, 2, 3]))'),'nếu chỉ có ba khóa a, b, c'),(sub(c,'s1 ^ s2','s1 | s2'),'nếu lấy hợp thay vì hiệu đối xứng'),(sub(c,'s1 & s2','s1 - s2'),'nếu lấy hiệu thay vì giao'),(sub(c,'for k, v in d.items()','for k, v in sorted(d.items())[:2]'),'nếu chỉ đảo hai cặp đầu')],'Khóa trùng ghi đè giá trị: a → 4, b → 5, c → 3. Hiệu đối xứng gồm phần tử chỉ thuộc một trong hai tập; giao của set("hello") và set("world") là {l, o}.')
c="""def dao(s):
    if len(s) <= 1:
        return s
    return dao(s[1:]) + s[0]
def dx(s):
    return len(s) < 2 or (s[0] == s[-1] and dx(s[1:-1]))
print(dao("python"), dx("level"), dx("lever"), dao(dao("ab")))"""
A('recstr','de-quy',c,[(sub(c,'dao(s[1:]) + s[0]','s[0] + dao(s[1:])'),'nếu ghép ký tự đầu lên trước'),(sub(c,'s[1:-1]','s[1:]'),'nếu chỉ bỏ ký tự đầu mỗi lần'),(sub(c,'len(s) < 2','len(s) < 1'),'nếu điều kiện dừng là chuỗi rỗng'),(sub(c,'dao(dao("ab"))','dao("ab")'),'nếu chỉ đảo một lần')],'dao đảo xâu bằng đệ quy: đảo phần còn lại rồi thêm ký tự đầu vào cuối. dx kiểm tra đối xứng: so sánh hai đầu rồi xét phần giữa; "level" đối xứng, "lever" thì không.')
c="""ds = [("An", 8), ("Binh", 6), ("Chi", 8), ("Dung", 6), ("Em", 9)]
a = sorted(ds, key=lambda p: p[1], reverse=True)
b = sorted(ds, key=lambda p: (-p[1], p[0]))[::-1]
print([p[0] for p in a], [p[0] for p in b])"""
A('stable','sap-xep',c,[(sub(c,',\n','').replace('reverse=True','reverse=False') if False else sub(c,'key=lambda p: p[1], reverse=True','key=lambda p: p[1]'),'nếu sắp tăng dần theo điểm'),(sub(c,'[::-1]',''),'nếu không đảo ngược kết quả thứ hai'),(sub(c,'(-p[1], p[0])','(p[1], p[0])'),'nếu khóa thứ hai sắp tăng dần theo điểm'),(sub(c,'(-p[1], p[0])','(-p[1], -ord(p[0][0]))'),'nếu hòa thì ưu tiên tên có chữ cái đầu lớn hơn')],'sorted ổn định: các phần tử bằng khóa giữ thứ tự ban đầu, kể cả khi reverse=True (An trước Chi, Binh trước Dung). Danh sách b sắp theo (-điểm, tên) rồi bị đảo ngược hoàn toàn.')
c="""def dem(n):
    c = 0
    i = 1
    while i < n:
        j = 1
        while j < n:
            c += 1
            j *= 2
        i += 1
    return c
print(dem(16), dem(17), dem(64))"""
A('cplx','do-phuc-tap',c,[(sub(c,'j *= 2','j += 1'),'nếu j tăng thêm 1 mỗi lần'),(sub(c,'i += 1','i *= 2'),'nếu i nhân đôi mỗi lần'),(sub(c,'while i < n:','while i <= n:'),'nếu vòng ngoài chạy tới n'),(sub(c,'while j < n:','while j <= n:'),'nếu vòng trong chạy tới n')],'Vòng trong chạy ⌈log2 n⌉ lần (j = 1, 2, 4, … < n); vòng ngoài chạy n - 1 lần. Tổng ≈ (n-1)·⌈log2 n⌉: độ phức tạp O(n log n). Với n = 16: 15·4 = 60.')
c="""def tong(a, i=0):
    if i == len(a):
        return 0
    if a[i] < 0:
        return tong(a, i + 1)
    return a[i] + tong(a, i + 1)
def dem(a):
    return sum(1 for i in range(1, len(a)) if a[i] > a[i - 1])
x = [4, -2, 7, 7, -1, 9, 3]
print(tong(x), dem(x), tong(x[::2]))"""
A('recsum','de-quy',c,[(sub(c,'a[i] < 0','a[i] <= 0'),'nếu bỏ qua cả số 0 (không đổi kết quả này)'),(sub(c,'a[i] > a[i - 1]','a[i] >= a[i - 1]'),'nếu đếm cả cặp bằng nhau'),(sub(c,'x[::2]','x[1::2]'),'nếu lấy các phần tử ở vị trí lẻ'),(sub(c,'return a[i] + tong(a, i + 1)','return tong(a, i + 1)'),'nếu bỏ không cộng a[i]')],'tong cộng các phần tử không âm bằng đệ quy. dem đếm số vị trí mà phần tử lớn hơn phần tử đứng ngay trước. x[::2] lấy các phần tử ở chỉ số chẵn.')
c="""s = "abababa"
print(s.count("aba"), s.find("ba", 2), s.replace("aba", "X"), s.partition("b")[2], s.rfind("a"))"""
A('strm','xau',c,[(sub(c,'s.find("ba", 2)','s.find("ba")'),'nếu tìm từ đầu xâu'),(sub(c,'s.replace("aba", "X")','s.replace("ab", "X")'),'nếu thay "ab" thay vì "aba"'),(sub(c,'s.partition("b")[2]','s.partition("b")[0]'),'nếu lấy phần trước dấu phân cách'),(sub(c,'s.rfind("a")','s.find("a")'),'nếu tìm từ trái')],'count đếm các lần khớp KHÔNG chồng lấn; replace cũng thay từ trái sang phải không chồng lấn; find(x, start) tìm từ vị trí start; partition("b") tách tại lần xuất hiện đầu tiên; rfind tìm từ phải.')
c="""f = {1: 1}
def g(n):
    if n not in f:
        f[n] = g(n - 1) + g(n - 2) if n > 2 else 1
    return f[n]
print(g(30), len(f), g(10))"""
A('memo','de-quy',c,[(sub(c,'g(30)','g(29)'),'nếu tính g(29)'),(sub(c,'if n > 2 else 1','if n > 1 else 1'),'nếu điều kiện cơ sở là n > 1'),(sub(c,'g(10)','g(11)'),'nếu in g(11)'),(sub(c,'f = {1: 1}','f = {}'),'nếu từ điển rỗng ban đầu')],'Ghi nhớ kết quả (memoization) làm phép tính Fibonacci chỉ cần O(n) lời gọi tính toán; từ điển f cuối cùng chứa các khóa 1..30.')
c="""def f(s):
    k = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            t = s[i:j + 1]
            if t == t[::-1]:
                k += 1
    return k
print(f("abba"), f("aaa"), f("abc"))"""
A('pal','xau',c,[(sub(c,'range(i, len(s))','range(i + 1, len(s))'),'nếu bỏ xâu con một ký tự'),(sub(c,'s[i:j + 1]','s[i:j]'),'nếu cắt thiếu ký tự cuối'),(sub(c,'t == t[::-1]','t != t[::-1]'),'nếu đếm xâu con không đối xứng'),(sub(c,'range(len(s))','range(1, len(s))'),'nếu bỏ qua vị trí đầu')],'Đếm tất cả xâu con liên tiếp đối xứng (tính cả xâu một ký tự). "abba": a,b,b,a,bb,abba = 6; "aaa": 3 + 2 + 1 = 6; "abc": 3.')

# -*- coding: utf-8 -*-
from lib5 import M,T,run
P='python'
def tr(tag,lv,stem,code,right,rw,ws,why,inp=''):
    o,e=run(code,inp);assert o==right,(stem,o,e,right)
    M(P,tag,lv,stem,right,rw,ws,why,code=code,mono=True)
def fn(tag,lv,stem,name,right,rw,ws,why,tests,ref,code=None,neg=False):
    """mọi phương án là hàm: phương án đúng qua hết test, các phương án khác phải sai ít nhất một test"""
    for t,ok in[(right,1)]+[(w[0],0) for w in ws]:
        o,e=run(t+f"\nref={ref}\nprint(all({name}(*x)==ref(*x) for x in {tests}))",t=4)
        assert (o=='True')==bool(ok),(stem,t,o,e)
    M(P,tag,lv,stem,right,rw,ws,why,co=True,mono=True,code=code)
# ---------- kiểm thử ----------
buggy='''def nho_nhat(a):
    m = a[0]
    for i in range(1, len(a) - 1):
        if a[i] < m:
            m = a[i]
    return m'''
def same(a):return run(buggy+f"\nprint(nho_nhat({a})==min({a}))")[0]=='True'
assert not same([5,3,7,1]) and same([1,5,3,7]) and same([5,1,7,3]) and same([4,4,4,4])
M(P,'kiem-thu',2,'Hàm nho_nhat(a) dùng để tìm giá trị nhỏ nhất của danh sách a nhưng bị viết sai. Trường hợp kiểm thử nào sau đây phát hiện được lỗi của hàm?','a = [5, 3, 7, 1]','số nhỏ nhất nằm ở cuối, mà vòng lặp dừng trước phần tử cuối nên hàm trả về 3 thay vì 1.',[('a = [1, 5, 3, 7]','số nhỏ nhất nằm ở đầu nên hàm vẫn trả về 1, không lộ lỗi.'),('a = [5, 1, 7, 3]','số nhỏ nhất nằm ở giữa nên hàm vẫn trả về 1, không lộ lỗi.'),('a = [4, 4, 4, 4]','mọi phần tử bằng nhau nên bỏ sót phần tử cuối vẫn cho kết quả 4.')],'range(1, len(a) - 1) bỏ sót phần tử cuối. Muốn lộ lỗi này, giá trị cần tìm phải nằm đúng ở vị trí bị bỏ sót.',code=buggy,mono=True)
ve='''def gia_ve(tuoi):
    if tuoi < 6:
        return 'Miễn phí'
    elif tuoi <= 15:
        return 'Nửa vé'
    elif tuoi < 60:
        return 'Cả vé'
    else:
        return 'Ưu tiên\''''
def br(l):return len(set(run(ve+f"\nprint(*[gia_ve(x)[:2] for x in {l}],sep=',')")[0].split(',')))
assert br([5,6,59,60])==4 and br([6,15,16,59])<4 and br([3,5,60,70])<4 and br([0,5,16,59])<4
M(P,'kiem-thu',3,'Hàm gia_ve(tuoi) xác định loại vé vào khu du lịch Bà Nà theo tuổi. Bộ giá trị tuoi nào sau đây kiểm tra được cả bốn nhánh của hàm?','5; 6; 59; 60','5 → Miễn phí, 6 → Nửa vé, 59 → Cả vé, 60 → Ưu tiên; các giá trị này còn nằm ngay sát biên của điều kiện.',[('6; 15; 16; 59','chỉ đi qua hai nhánh Nửa vé và Cả vé.'),('3; 5; 60; 70','chỉ đi qua hai nhánh Miễn phí và Ưu tiên.'),('0; 5; 16; 59','thiếu nhánh Nửa vé và nhánh Ưu tiên.')],'Bộ kiểm thử tốt phải đi qua mọi nhánh lệnh và có các giá trị ở biên (5 và 6, 59 và 60), nơi hay viết nhầm < với <=.',code=ve)
# ---------- kiểu dữ liệu ----------
c='''diem = [8, 9, 10, 9]
tb = sum(diem) / len(diem)
print(tb)'''
assert run(c+"\nprint(type(tb).__name__)")[0].endswith('float')
M(P,'bieu-thuc',1,'Phương án nào sau đây là kiểu dữ liệu của biến tb trong chương trình?','float','phép chia / luôn cho kết quả kiểu số thực, kể cả khi chia hết (36 / 4 = 9.0).',[('int','muốn có số nguyên phải dùng phép chia // hoặc hàm int().'),('list','list là kiểu của biến diem.'),('str','tb là kết quả phép tính số học, không phải xâu.')],'Trong Python, a / b luôn có kiểu float; a // b với hai số nguyên mới có kiểu int.',code=c,mono=True)
c='''s = 'Đà Nẵng 2026'
t = s.split()
x = t[-1] * 2'''
assert run(c+"\nprint(repr(x))")[0]=="'20262026'"
M(P,'xau',2,'Sau khi thực hiện đoạn chương trình, biến x có giá trị và kiểu dữ liệu nào?',"'20262026', kiểu str",'t[-1] là xâu \'2026\'; nhân xâu với 2 là lặp lại xâu hai lần.',[('4052, kiểu int',"'2026' là xâu, phải đổi bằng int() mới nhân như số."),("['2026', '2026'], kiểu list",'t là danh sách nhưng t[-1] là một xâu.'),("'2026 2026', kiểu str",'phép * không tự thêm dấu cách giữa các lần lặp.')],'split() luôn trả về danh sách các xâu. Phép xâu * n lặp lại xâu n lần.',code=c,mono=True)
# ---------- nhận diện thuật toán ----------
M(P,'sap-xep',2,'Đoạn chương trình sau sắp xếp danh sách a gồm n phần tử theo thứ tự và thuật toán nào?','Giảm dần và sắp xếp chọn','k giữ vị trí phần tử lớn nhất của đoạn chưa sắp xếp, sau đó đổi chỗ một lần với a[i].',[('Tăng dần và sắp xếp chọn','điều kiện a[j] > a[k] tìm phần tử lớn nhất đưa lên đầu nên là giảm dần.'),('Giảm dần và sắp xếp nổi bọt','nổi bọt so sánh và đổi chỗ hai phần tử liền kề.'),('Tăng dần và sắp xếp chèn','chèn thì dịch phần tử về đúng chỗ trong đoạn đầu đã sắp xếp.')],'Dấu hiệu của sắp xếp chọn: tìm vị trí phần tử lớn nhất (hoặc nhỏ nhất) rồi đổi chỗ sau khi vòng trong kết thúc.',code='''for i in range(n - 1):
    k = i
    for j in range(i + 1, n):
        if a[j] > a[k]:
            k = j
    a[i], a[k] = a[k], a[i]''')
c='''for i in range(1, n):
    j = i
    while j > 0 and a[j - 1] > a[j]:
        a[j - 1], a[j] = a[j], a[j - 1]
        j = j - 1'''
assert run("a=[4,2,9,1,4];n=5\n"+c+"\nprint(a)")[0]=='[1, 2, 4, 4, 9]'
M(P,'sap-xep',3,'Đoạn chương trình sau sắp xếp danh sách a gồm n phần tử theo thứ tự và thuật toán nào?','Tăng dần và sắp xếp chèn','phần tử a[i] được đẩy dần về trước cho đến đúng chỗ trong đoạn a[0..i−1] đã có thứ tự.',[('Tăng dần và sắp xếp nổi bọt','có đổi chỗ hai phần tử kề nhau nhưng mỗi lượt chỉ đưa a[i] về đúng chỗ ở đoạn đầu, không đẩy phần tử lớn nhất về cuối.'),('Giảm dần và sắp xếp chèn','đổi chỗ khi phần tử trước lớn hơn nên kết quả tăng dần.'),('Tăng dần và sắp xếp chọn','không có bước tìm vị trí phần tử nhỏ nhất.')],'Đừng thấy đổi chỗ hai phần tử kề nhau mà vội kết luận là nổi bọt: hãy xem mỗi lượt của vòng ngoài làm được việc gì.',code=c)
# ---------- trạng thái sau k lượt ----------
def ins(a,k):
    a=a[:]
    for i in range(1,k+1):
        j=i;x=a[i]
        while j>0 and a[j-1]<x:a[j]=a[j-1];j-=1
        a[j]=x
    return a
A=[5,9,2,8,6,10,1];assert ins(A,4)==[9,8,6,5,2,10,1] and ins(A,3)==[9,8,5,2,6,10,1]
M(P,'sap-xep',3,'Cho a = [5, 9, 2, 8, 6, 10, 1]. Áp dụng thuật toán sắp xếp chèn để sắp xếp a theo thứ tự giảm dần. Phương án nào sau đây là danh sách a sau 4 vòng lặp?','[9, 8, 6, 5, 2, 10, 1]','sau 4 vòng, 5 phần tử đầu (5, 9, 2, 8, 6) đã giảm dần, hai phần tử cuối chưa bị xét.',[('[9, 8, 5, 2, 6, 10, 1]','đây là kết quả sau 3 vòng, số 6 chưa được chèn.'),('[10, 9, 8, 6, 5, 2, 1]','đây là kết quả khi đã sắp xếp xong.'),('[2, 5, 6, 8, 9, 10, 1]','đây là sắp xếp tăng dần.')],'Vòng thứ k chèn a[k] vào đoạn đầu, nên sau k vòng có k + 1 phần tử đầu đã có thứ tự, phần còn lại giữ nguyên.',mono=True)
def bub(a,k):
    a=a[:]
    for i in range(k):
        for j in range(len(a)-1-i):
            if a[j]>a[j+1]:a[j],a[j+1]=a[j+1],a[j]
    return a
A=[6,2,9,4,7,1];assert bub(A,1)==[2,6,4,7,1,9] and bub(A,2)==[2,4,6,1,7,9]
M(P,'sap-xep',2,'Dùng thuật toán sắp xếp nổi bọt để sắp xếp a = [6, 2, 9, 4, 7, 1] theo thứ tự tăng dần (duyệt từ trái sang phải). Danh sách a sau lượt duyệt đầu tiên là:','[2, 6, 4, 7, 1, 9]','lần lượt đổi (6, 2), (9, 4), (9, 7), (9, 1); số 9 nổi về cuối.',[('[2, 4, 6, 1, 7, 9]','đây là kết quả sau 2 lượt.'),('[1, 2, 9, 4, 7, 6]','đây là cách làm của sắp xếp chọn: đưa số nhỏ nhất lên đầu.'),('[2, 6, 9, 4, 7, 1]','mới đổi chỗ một cặp đầu tiên, chưa hết lượt.')],'Sau một lượt nổi bọt tăng dần, phần tử lớn nhất chắc chắn nằm ở cuối.',mono=True)
def sel(a,k):
    a=a[:]
    for i in range(k):
        m=max(range(i,len(a)),key=lambda j:a[j]);a[i],a[m]=a[m],a[i]
    return a
A=[3,8,1,9,5,7];assert sel(A,3)==[9,8,7,3,5,1] and sel(A,1)==[9,8,1,3,5,7]
M(P,'sap-xep',3,'Cho a = [3, 8, 1, 9, 5, 7]. Sắp xếp a giảm dần bằng thuật toán sắp xếp chọn (tìm phần tử lớn nhất của đoạn chưa sắp xếp rồi đổi chỗ với phần tử đầu đoạn). Danh sách a sau 3 vòng lặp là:','[9, 8, 7, 3, 5, 1]','vòng 1 đổi 3 với 9, vòng 2 giữ nguyên 8, vòng 3 đổi 1 với 7.',[('[9, 8, 1, 3, 5, 7]','đây là kết quả sau vòng 1 (vòng 2 không thay đổi).'),('[9, 8, 7, 5, 3, 1]','đây là kết quả khi đã sắp xếp xong.'),('[9, 8, 3, 1, 5, 7]','đây là kết quả của sắp xếp chèn: các phần tử được dịch dần.')],'Sắp xếp chọn đổi chỗ hai phần tử nên phần tử bị thay (3, rồi 1) nhảy thẳng tới vị trí của phần tử lớn nhất.',mono=True)
assert ins(A,3)==[9,8,3,1,5,7]
# ---------- tìm kiếm ----------
def bs(a,k):
    l,r,v=0,len(a)-1,[]
    while l<=r:
        m=(l+r)//2;v.append(a[m])
        if a[m]==k:break
        if a[m]<k:l=m+1
        else:r=m-1
    return v
A=[3,7,11,15,19,23,27,31,35];assert bs(A,31)==[19,27,31]
M(P,'tim-kiem',2,'Dùng thuật toán tìm kiếm nhị phân (vị trí giữa là (left + right) // 2) tìm K = 31 trong A = [3, 7, 11, 15, 19, 23, 27, 31, 35]. Các phần tử của A lần lượt được so sánh với K là:','19; 27; 31','left = 0, right = 8 → A[4] = 19; đoạn 5..8 → A[6] = 27; đoạn 7..8 → A[7] = 31.',[('19; 31','đoạn 5..8 có vị trí giữa (5 + 8) // 2 = 6, ứng với 27 chứ không phải 31.'),('3; 7; 11; 15; 19; 23; 27; 31','đây là tìm kiếm tuần tự.'),('19; 23; 27; 31','sau khi so với 19 phải nhảy tới giữa đoạn còn lại, không đi lần lượt.')],'Mỗi bước bỏ một nửa đoạn: ghi lại left, right, mid của từng bước để không nhầm.',mono=True)
M(P,'tim-kiem',3,'Hàm sau tìm kiếm nhị phân trên danh sách sắp xếp TĂNG dần. Cần sửa thế nào để hàm tìm đúng trên danh sách sắp xếp GIẢM dần?','Đổi điều kiện a[mid] < k thành a[mid] > k','dãy giảm dần nên khi a[mid] còn lớn hơn k, giá trị cần tìm nằm ở nửa bên phải.',[('Đổi điều kiện left <= right thành left >= right','vòng lặp sẽ không chạy đúng ngay từ đầu vì left < right.'),('Đổi lệnh left = 0 thành left = 1','sẽ bỏ sót phần tử đầu tiên, không giải quyết thứ tự giảm.'),('Không cần sửa vì tìm kiếm nhị phân đúng với mọi danh sách','nếu giữ nguyên, hàm sẽ đi sang sai nửa và bỏ sót k.')],'Tìm kiếm nhị phân dựa vào thứ tự để quyết định bỏ nửa nào; thứ tự đảo thì chiều so sánh phải đảo.',code='''def search(a, k):
    left = 0
    right = len(a) - 1
    while left <= right:
        mid = (left + right) // 2
        if a[mid] == k: return mid
        elif a[mid] < k: left = mid + 1
        else: right = mid - 1
    return -1''')
# ---------- độ phức tạp ----------
M(P,'do-phuc-tap',3,'Phương án nào sau đây là độ phức tạp thời gian của hàm tong_cs(n) theo giá trị của n?','O(log n)','mỗi lần lặp n giảm khoảng 10 lần nên số lần lặp bằng số chữ số của n.',[('O(n)','vòng lặp không giảm n từng đơn vị mà chia cho 10.'),('O(1)','n càng lớn thì càng nhiều chữ số, số lần lặp vẫn tăng.'),('O(n²)','chỉ có một vòng lặp và n giảm rất nhanh.')],'Vòng lặp chia n cho một hằng số (2, 10…) sau mỗi bước thường có độ phức tạp O(log n).',code='''def tong_cs(n):
    s = 0
    while n > 0:
        s = s + n % 10
        n = n // 10
    return s''',mono=True)
M(P,'do-phuc-tap',3,'Hai danh sách a và b đều có n phần tử. Độ phức tạp thời gian của đoạn chương trình sau trong trường hợp xấu nhất là:','O(n²)','vòng for chạy n lần, mỗi lần phép in lại duyệt danh sách b tối đa n phần tử.',[('O(n)','chỉ đếm vòng for mà quên rằng "x in b" cũng phải duyệt danh sách.'),('O(2n)','hai việc này lồng nhau chứ không nối tiếp; ngoài ra O(2n) chính là O(n).'),('O(log n)','danh sách không có thao tác chia đôi nào.')],'Phép in trên danh sách là tìm kiếm tuần tự, tốn O(n). Một vòng for chứa một phép O(n) cho O(n²).',code='''dem = 0
for x in a:
    if x in b:
        dem = dem + 1
print(dem)''',mono=True)
# ---------- chọn hàm đúng ----------
fn('thuat-toan',3,'Số đối xứng là số đọc xuôi hay ngược đều như nhau (ví dụ 121, 3443). Hàm nào sau đây kiểm tra đúng số nguyên dương n có phải là số đối xứng hay không?','dx','''def dx(n):
    m = n
    r = 0
    while m > 0:
        r = r * 10 + m % 10
        m = m // 10
    return r == n''','dùng biến m để tách chữ số nên n còn nguyên để so sánh với số đảo ngược r.',[('''def dx(n):
    r = 0
    while n > 0:
        r = r * 10 + n % 10
        n = n // 10
    return r == n''','khi vòng lặp kết thúc n = 0 nên r == n luôn sai với n dương.'),('''def dx(n):
    m = n
    r = 0
    while m > 0:
        r = r + m % 10
        m = m // 10
    return r == n''','r là tổng các chữ số, không phải số đảo ngược.'),('''def dx(n):
    m = n
    r = 0
    while m > 0:
        r = r * 10 + m // 10
        m = m // 10
    return r == n''','m // 10 bỏ đi chữ số cuối, phải dùng m % 10 để lấy chữ số cuối.')],'Lỗi hay gặp nhất: làm thay đổi n trong vòng lặp rồi lại dùng n để so sánh.','[(i,) for i in range(1,1500)]','lambda n:str(n)==str(n)[::-1]')
fn('thuat-toan',3,'Hàm nào sau đây trả về đúng ước chung lớn nhất của hai số nguyên dương a, b?','ucln','''def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a''','thuật toán Euclid: khi b = 0 thì a là ước chung lớn nhất.',[('''def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return b''','khi vòng lặp kết thúc b luôn bằng 0 nên hàm luôn trả về 0.'),('''def ucln(a, b):
    while a != b:
        if a > b: a = a - b
        else: b = a - b
    return a''','khi a < b phải viết b = b − a; viết a − b làm b thành số âm.'),('''def ucln(a, b):
    while b != 0:
        a, b = b, a // b
    return a''','thuật toán Euclid dùng phần dư a % b, không dùng thương a // b.')],'Hãy thử nhanh với a = 12, b = 18 (kết quả phải là 6) để loại phương án sai.','[(12,18),(18,12),(7,5),(9,3),(4,10),(100,75)]','__import__("math").gcd')
fn('xau',2,'Xâu s chứa một câu, giữa các từ có thể có NHIỀU dấu cách liền nhau. Hàm nào sau đây đếm đúng số từ trong s?','dem_tu','''def dem_tu(s):
    return len(s.split())''','split() không tham số tách theo mọi khoảng trắng liên tiếp nên không tạo từ rỗng.',[('''def dem_tu(s):
    return s.count(' ') + 1''','nhiều dấu cách liền nhau bị đếm nhiều lần.'),('''def dem_tu(s):
    return len(s.split(' '))''',"split(' ') tạo ra các xâu rỗng khi có hai dấu cách liền nhau."),('''def dem_tu(s):
    return len(s)''','len(s) là số kí tự của xâu.')],"Phân biệt s.split() (bỏ qua khoảng trắng thừa) với s.split(' ') (tách đúng tại từng dấu cách).","[('Tin hoc 12',),('Da  Nang   dep',),(' a b ',)]",'lambda s:len(s.split())')
# ---------- phát biểu SAI ----------
c='''i = 0
s = 0
while i < 10:
    i = i + 1
    if i % 3 == 0:
        continue
    if i > 7:
        break
    s = s + i
print(s, i)'''
assert run(c)[0]=='19 8'
M(P,'vong-lap',3,'Phát biểu nào sau đây là SAI về chương trình?','Lệnh break được thực hiện khi i = 10','i = 8 không chia hết cho 3 và lớn hơn 7 nên break được thực hiện ngay khi i = 8.',[('Lệnh continue được thực hiện 2 lần','đúng, khi i = 3 và i = 6.'),('Giá trị s được in ra là 19','đúng, 1 + 2 + 4 + 5 + 7 = 19.'),('Khi chương trình kết thúc, i có giá trị 8','đúng, vòng lặp bị ngắt lúc i = 8.')],'Lập bảng giá trị i, s qua từng lần lặp: i = 1, 2, (3 bỏ qua), 4, 5, (6 bỏ qua), 7, rồi 8 thì dừng.',code=c,neg=True)
# ---------- danh sách hai chiều ----------
a='[[2, 7, 6], [9, 5, 1], [4, 3, 8]]'
def ev(x):return run(f"a={a}\nprint({x})")[0]
o=['sum([a[i][2 - i] for i in range(3)])','sum([a[i][i] for i in range(3)])','sum([a[2 - i][2 - i] for i in range(3)])','sum([a[i][2] for i in range(3)])'];assert [ev(x) for x in o]==['15','15','15','15'] or ev(o[0])=='15'
M(P,'mang-2d',3,'Cho danh sách hai chiều a = [[2, 7, 1], [9, 5, 6], [4, 3, 8]]. Biểu thức nào sau đây tính tổng các phần tử trên đường chéo PHỤ (từ góc trên bên phải xuống góc dưới bên trái)?',o[0],'các phần tử a[0][2], a[1][1], a[2][0] có tổng chỉ số hàng và cột bằng 2: 1 + 5 + 4 = 10.',[(o[1],'đây là đường chéo chính: 2 + 5 + 8 = 15.'),(o[2],'vẫn là đường chéo chính nhưng duyệt từ dưới lên: 15.'),(o[3],'đây là tổng cột cuối cùng: 1 + 6 + 8 = 15.')],'Ma trận vuông cỡ n: đường chéo chính có hàng = cột, đường chéo phụ có hàng + cột = n − 1.',mono=True)
a='[[2, 7, 1], [9, 5, 6], [4, 3, 8]]';assert [ev(x) for x in o]==['10','15','15','15']
# ---------- xâu ----------
c='''s = 'DN24T3-2026'
t = ''
for c in s:
    if '0' <= c <= '9':
        t = c + t
print(t)'''
tr('xau',2,'Phương án nào sau đây là kết quả khi thực hiện chương trình?',c,'6202342','các chữ số 2, 4, 3, 2, 0, 2, 6 được ghép vào TRƯỚC t nên thứ tự bị đảo ngược.',[('2432026','đây là kết quả của t = t + c (ghép vào sau).'),('19','đây là tổng các chữ số; ở đây c và t là xâu nên phép + là ghép xâu.'),('6202-3T42ND','điều kiện if chỉ nhận chữ số, không nhận chữ cái và dấu gạch.')],'t = c + t đảo ngược thứ tự, t = t + c giữ nguyên thứ tự.')
c='''def doi(x, ds):
    x = x + 1
    ds.append(x)
    ds = [0]

a = 5
b = [1]
doi(a, b)
print(a, b)'''
tr('ham-pham-vi',3,'Phương án nào sau đây là kết quả khi thực hiện chương trình?',c,'5 [1, 6]','x là số nên a không đổi; append sửa chính danh sách b; còn ds = [0] chỉ cho tên ds trỏ sang danh sách khác.',[('6 [1, 6]','a là số nguyên, gán lại x trong hàm không làm đổi a.'),('5 [0]','ds = [0] chỉ đổi biến cục bộ ds, không đổi b.'),('5 [1]','lệnh append đã thêm 6 vào danh sách b.')],'Phân biệt SỬA danh sách (append, ds[i] = …) với GÁN LẠI biến tham số (ds = …).')
# ---------- lỗi ----------
M(P,'loi-chay',2,'Một bạn viết lệnh tb = a + b / 2 để tính trung bình cộng của a và b. Chương trình chạy bình thường nhưng với a = 6, b = 8 lại in ra 10.0. Đây là loại lỗi nào?','Lỗi lôgic (ngữ nghĩa)','câu lệnh đúng cú pháp, chạy được nhưng thuật toán sai; phải viết (a + b) / 2.',[('Lỗi cú pháp','nếu sai cú pháp thì Python báo SyntaxError và không chạy chương trình.'),('Lỗi ngoại lệ khi chạy','nếu có ngoại lệ thì chương trình dừng giữa chừng và báo lỗi.'),('Không có lỗi, kết quả 10.0 là đúng','trung bình cộng của 6 và 8 là 7.')],'Lỗi lôgic khó phát hiện nhất vì Python không báo gì; phải dùng các bộ dữ liệu kiểm thử đã biết trước kết quả.')
c="n = int(input('Nhập số học sinh: '))\nprint(n * 2)"
assert run(c,'12.5')[1].startswith('ValueError')
M(P,'loi-chay',2,"Khi chạy chương trình, người dùng nhập 12.5 rồi nhấn Enter. Python báo lỗi nào?",'ValueError',"int('12.5') không đổi được xâu có dấu chấm thập phân thành số nguyên.",[('TypeError','lỗi này xảy ra khi phép toán dùng sai kiểu dữ liệu, ví dụ 3 + "a".'),('SyntaxError','câu lệnh viết đúng cú pháp.'),('NameError','lỗi này xảy ra khi dùng tên biến chưa được khai báo.')],'int() nhận xâu chỉ gồm chữ số nguyên. Muốn nhận 12.5 phải dùng float().',code=c,mono=True)
# ---------- vòng lặp ----------
assert len(range(20,2,-3))==6
M(P,'vong-lap',2,'Lệnh print(i) trong đoạn chương trình sau được thực hiện bao nhiêu lần?','6','i nhận các giá trị 20, 17, 14, 11, 8, 5.',[('7','i không nhận giá trị 2 vì range dừng TRƯỚC giá trị cuối.'),('18','bước nhảy là −3, không phải −1.'),('0','bước âm nên range chạy giảm từ 20, không rỗng.')],'range(a, b, −k) đếm lùi từ a và dừng trước khi tới b.',code='for i in range(20, 2, -3):\n    print(i)',mono=True)
L=['i = 10\nwhile i != 0:\n    i = i - 3','i = 10\nwhile i > 0:\n    i = i - 3','i = 10\nwhile i % 4 != 0:\n    i = i - 1','i = 10\nwhile i != 1:\n    i = i // 2']
assert [run(x,t=1)[0] for x in L]==['TIMEOUT','','','']
M(P,'vong-lap',3,'Đoạn chương trình nào sau đây lặp vô hạn?',L[0],'i lần lượt là 10, 7, 4, 1, −2, −5… không bao giờ bằng đúng 0.',[(L[1],'dừng khi i = −2 vì điều kiện là i > 0.'),(L[2],'dừng khi i = 8 (chia hết cho 4).'),(L[3],'i lần lượt là 10, 5, 2, 1 rồi dừng.')],'Điều kiện dạng i != 0 rất nguy hiểm khi bước nhảy có thể "nhảy qua" giá trị dừng; nên dùng i > 0.',co=True,mono=True)
c='''doi = ['A', 'B', 'C', 'D', 'E', 'F']
for i in range(6):
    for j in range(i + 1, 6):
        print(doi[i], '-', doi[j])'''
assert len(run(c)[0].splitlines())==15
M(P,'vong-lap',2,'Chương trình in lịch thi đấu vòng tròn một lượt của 6 đội bóng. Có bao nhiêu trận đấu được in ra?','15','số cặp là 5 + 4 + 3 + 2 + 1 + 0 = 15.',[('30','30 là khi mỗi cặp đấu hai lượt (cả A - B và B - A).'),('36','36 là khi j chạy từ 0, kể cả đội đấu với chính mình.'),('21','21 là khi j chạy từ i, có cả đội đấu với chính mình.')],'j bắt đầu từ i + 1 nên mỗi cặp chỉ được xét một lần: n(n − 1)/2 cặp.',code=c,mono=True)
tr('xau-danh-sach',2,'Phương án nào sau đây là kết quả khi thực hiện chương trình?',"ds = ['10', '9', '2', '33']\nds.sort()\nprint(ds)","['10', '2', '33', '9']",'các phần tử là xâu nên được so sánh theo từng kí tự: \'1\' < \'2\' < \'3\' < \'9\'.',[("['2', '9', '10', '33']",'đây là thứ tự khi các phần tử là số.'),("['33', '10', '9', '2']",'đây là thứ tự giảm dần theo giá trị số.'),("['10', '9', '2', '33']",'sort() có làm thay đổi danh sách.')],'Dữ liệu đọc từ input() là xâu; nếu quên đổi sang số thì sắp xếp và so sánh sẽ sai.')
M(P,'bieu-thuc',2,'Người dùng nhập ba số nguyên trên CÙNG một dòng, cách nhau bởi dấu cách. Câu lệnh nào sau đây đọc đúng ba số nguyên vào a, b, c?','a, b, c = map(int, input().split())','split() tách dòng thành ba xâu, map(int, …) đổi từng xâu thành số nguyên.',[('a, b, c = int(input().split())','int() không nhận một danh sách, chương trình báo TypeError.'),('a, b, c = input().split()','chạy được nhưng a, b, c là xâu, không phải số nguyên.'),('a = b = c = int(input())','chỉ đọc được một số và gán cho cả ba biến; nhập ba số trên một dòng sẽ báo ValueError.')],'Mẫu câu lệnh cần nhớ: map(int, input().split()).',co=True,mono=True)
assert run("a, b, c = map(int, input().split())\nprint(a+b+c)",'1 2 3')[0]=='6' and 'TypeError' in run("a, b, c = int(input().split())",'1 2 3')[1] and 'ValueError' in run("a = b = c = int(input())",'1 2 3')[1]
# ---------- thiết kế chương trình ----------
M(P,'thuat-toan',2,'Phương án nào sau đây KHÔNG phải là lợi ích của việc chia chương trình thành các mô đun (hàm)?','Chương trình chắc chắn chạy nhanh hơn vì có nhiều hàm','chia thành hàm giúp dễ đọc, dễ sửa; tốc độ phụ thuộc vào thuật toán.',[('Dễ kiểm thử và sửa lỗi từng phần','đúng là lợi ích: kiểm thử riêng từng hàm.'),('Có thể dùng lại một hàm ở nhiều nơi','đúng là lợi ích: tránh viết lặp lại.'),('Nhiều người có thể cùng tham gia viết một chương trình','đúng là lợi ích: mỗi người phụ trách một mô đun.')],'Thiết kế theo mô đun nhằm làm chương trình dễ viết, dễ kiểm thử và dễ nâng cấp.',neg=True)
M(P,'thuat-toan',2,'Để viết chương trình quản lí điểm của lớp, nhóm bạn chia bài toán thành: nhập điểm, tính điểm trung bình, xếp loại, in danh sách; sau đó mỗi việc lại được chia nhỏ hơn cho đến khi viết được thành câu lệnh. Nhóm đang dùng phương pháp nào?','Làm mịn dần trong thiết kế chương trình','đi từ bài toán lớn đến các bước chi tiết hơn, cho đến khi có thể viết thành câu lệnh.',[('Kiểm thử với các bộ dữ liệu ở biên','đây là việc làm sau khi đã có chương trình.'),('Tìm kiếm nhị phân trên danh sách việc cần làm','đây là thuật toán tìm kiếm, không phải cách thiết kế.'),('Đánh giá độ phức tạp thời gian của chương trình','đây là việc ước lượng thời gian chạy của thuật toán.')],'Làm mịn dần: chia việc lớn thành việc nhỏ, tiếp tục chi tiết hoá cho đến mức câu lệnh.')
# ---------- ĐÚNG / SAI ----------
c='''def f(a):
    n = len(a)
    for i in range(n - 1):
        k = i
        for j in range(i + 1, n):
            if a[j] > a[k]:
                k = j
        if k != i:
            a[i], a[k] = a[k], a[i]
        print(a)
    return a[n - 1]

b = [4, 7, 9, 5, 2]
print(f(b))'''
o=run(c)[0].splitlines();assert o[2]=='[9, 7, 5, 4, 2]' and o[1]=='[9, 7, 4, 5, 2]' and o[-1]=='2'
T(P,'sap-xep',3,'Cho chương trình viết bằng ngôn ngữ lập trình Python. Một số ý kiến về chương trình như sau:',[('Biến k lưu vị trí của phần tử lớn nhất trong đoạn từ a[i] đến a[n − 1].',1,'k được cập nhật mỗi khi gặp a[j] > a[k].'),('Hàm f sắp xếp danh sách a và trả về giá trị lớn nhất của a.',0,'Danh sách được sắp xếp giảm dần nên phần tử cuối a[n − 1] là giá trị NHỎ nhất (ở đây là 2).'),('Nếu danh sách đã giảm dần sẵn thì độ phức tạp thời gian của hàm f là O(n).',0,'Hai vòng lặp vẫn chạy đủ n(n − 1)/2 lần so sánh, chỉ không đổi chỗ; độ phức tạp vẫn là O(n²).'),('Dòng thứ 3 in ra màn hình là [9, 7, 5, 4, 2].',1,'Lượt 1: [9, 7, 4, 5, 2]; lượt 2 không đổi; lượt 3 đổi 4 với 5: [9, 7, 5, 4, 2].')],code=c)
c='''def kt(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i = i + 1
    return True

dem = 0
for x in [1, 2, 9, 11, 15, 17]:
    if kt(x):
        dem = dem + 1
print(dem)'''
assert run(c)[0]=='3' and run(c.replace('i * i <= n','i * i < n'))[0]=='4'
T(P,'thuat-toan',3,'Cho chương trình viết bằng ngôn ngữ lập trình Python. Một số ý kiến về chương trình như sau:',[('Hàm kt(n) trả về True khi n là số nguyên tố.',1,'n ≥ 2 và không có ước nào từ 2 đến √n thì n là số nguyên tố.'),('Kết quả in ra màn hình là 4 vì hàm kt coi 1 là số nguyên tố.',0,'kt(1) trả về False; có 3 số nguyên tố là 2, 11, 17 nên in ra 3.'),('Khi n là số nguyên tố, vòng lặp while thực hiện khoảng √n lần.',1,'i chỉ chạy đến khi i × i > n, tức khoảng √n lần.'),('Nếu thay i * i <= n bằng i * i < n thì kết quả in ra không thay đổi.',0,'Khi đó số 9 = 3 × 3 không được thử với i = 3 nên bị coi là nguyên tố, kết quả thành 4.')],code=c)
c='''s = '  nguyen  VAN an '
ds = []
for x in s.split():
    ds.append(x[0].upper() + x[1:].lower())
ten = ' '.join(ds)
print(ten)'''
assert run(c)[0]=='Nguyen Van An' and 'IndexError' in run(c.replace('split()',"split(' ')"))[1]
T(P,'xau',3,'Chương trình sau chuẩn hoá họ tên học sinh nhập từ bàn phím. Xét các phát biểu:',[('Kết quả in ra là Nguyen Van An.',1,'Mỗi từ được viết hoa chữ đầu, các chữ còn lại viết thường, ghép lại bằng một dấu cách.'),('Sau vòng lặp, danh sách ds có 3 phần tử.',1,"ds = ['Nguyen', 'Van', 'An']."),('Sau khi chạy, xâu s đã được bỏ hết các dấu cách thừa.',0,'Xâu trong Python không thay đổi được; kết quả nằm ở biến ten, còn s giữ nguyên.'),("Có thể thay s.split() bằng s.split(' ') mà chương trình vẫn chạy đúng.",0,"split(' ') tạo ra xâu rỗng, khi đó x[0] gây lỗi IndexError.")],code=c)
c='''# mỗi hàng là điểm của một học sinh: Toán, Văn, Tin
diem = [[8, 7, 9], [6, 5, 7], [9, 10, 8]]
m = 0
for i in range(1, len(diem)):
    if sum(diem[i]) > sum(diem[m]):
        m = i
print(m)'''
assert run(c)[0]=='2'
T(P,'mang-2d',2,'Chương trình sau lưu điểm ba môn của các học sinh trong danh sách hai chiều. Xét các phát biểu:',[('diem[1][2] là điểm môn Tin của học sinh thứ hai.',1,'Chỉ số bắt đầu từ 0: hàng 1 là học sinh thứ hai, cột 2 là môn Tin (điểm 7).'),('len(diem[0]) cho biết số học sinh.',0,'len(diem) là số học sinh (số hàng), len(diem[0]) là số môn (số cột).'),('Chương trình in ra chỉ số của học sinh có tổng điểm cao nhất, kết quả là 2.',1,'Tổng điểm lần lượt là 24, 18, 27; lớn nhất ở hàng có chỉ số 2.'),('Để tính tổng điểm môn Văn của cả lớp, cần cố định chỉ số hàng và cho chỉ số cột thay đổi.',0,'Phải cố định cột (j = 1) và cho hàng i thay đổi: diem[i][1].')],code=c)
T(P,'kiem-thu',2,'Nhóm em viết hàm xep_loai(d) xếp loại học lực theo điểm trung bình d (từ 0 đến 10): từ 8 trở lên là Giỏi, từ 6.5 đến dưới 8 là Khá, còn lại là Đạt. Xét các phát biểu về việc kiểm thử hàm này:',[('Nên có các trường hợp kiểm thử d = 8 và d = 6.5.',1,'Đây là các giá trị biên, dễ sai do nhầm > với >=.'),('Bộ kiểm thử gồm d = 9; 9.5; 10 là đủ vì có ba trường hợp.',0,'Cả ba giá trị đều thuộc loại Giỏi, hai nhánh còn lại chưa được kiểm tra.'),('Nếu hàm cho kết quả đúng với mọi trường hợp đã thử thì chắc chắn hàm không còn lỗi.',0,'Kiểm thử chỉ phát hiện lỗi, không chứng minh được chương trình hoàn toàn đúng.'),('Chỉ cần xem chương trình không báo lỗi là biết hàm cho kết quả đúng.',0,'Lỗi lôgic không làm Python báo lỗi; phải đối chiếu với kết quả mong đợi của từng trường hợp.')])

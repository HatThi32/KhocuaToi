# -*- coding: utf-8 -*-
from lib import *
R=random.Random
T=[]  # (name, tag, level, func)
def tpl(name,tag,level):
    def d(f): T.append((name,tag,level,f)); return f
    return d
S_OUT='Chương trình sau in ra kết quả nào?'
# 1 tổng số chẵn
@tpl('sum-even','tinh-toan',2)
def _(r):
    a=r.randint(1,6);b=r.randint(9,20)
    c="s = 0\nfor i in range(%d, %d):\n    if i %% 2 == 0:\n        s += i\nprint(s)"%(a,b)
    return dict(code=c,stem=S_OUT,why='range(a, b) chạy từ a đến b - 1 (không gồm b); điều kiện i %% 2 == 0 chọn số chẵn rồi cộng dồn vào s.',
     mut=[(c.replace('%d)'%b,'%d)'%(b+1),1) if False else c.replace('range(%d, %d)'%(a,b),'range(%d, %d)'%(a,b+1)),'nếu tưởng range lấy cả giá trị cuối b'),
          (c.replace('== 0','== 1'),'nếu cộng nhầm các số lẻ'),
          (c.replace('s += i','s += 1'),'nếu đếm số lượng số chẵn thay vì cộng giá trị')])
# 2 đếm chữ số
@tpl('digits','tinh-toan',2)
def _(r):
    n=r.randint(1000,99999)
    c="n = %d\nd = 0\nwhile n > 0:\n    n //= 10\n    d += 1\nprint(d)"%n
    return dict(code=c,stem=S_OUT,why='Mỗi vòng lặp bỏ đi một chữ số cuối (n //= 10) và tăng d lên 1, nên d là số chữ số của n.',
     mut=[(c.replace('d += 1','d += 2'),'nếu mỗi vòng tăng d thêm 2'),(c.replace('n //= 10','n //= 100'),'nếu mỗi vòng bỏ hai chữ số'),(c.replace('d = 0','d = 1'),'nếu khởi tạo d = 1 thay vì 0'),(c.replace('print(d)','print(n)'),'nếu in n (đã bị chia về 0) thay vì d')])
# 3 tổng chữ số
@tpl('sum-digits','tinh-toan',2)
def _(r):
    n=r.randint(100,99999)
    c="n = %d\ns = 0\nwhile n > 0:\n    s += n %% 10\n    n //= 10\nprint(s)"%n
    return dict(code=c,stem=S_OUT,why='n %% 10 lấy chữ số hàng đơn vị, n //= 10 bỏ chữ số đó; cộng dồn các chữ số vào s.',
     mut=[(c.replace('n %% 10'%(),'n %% 100'),'nếu lấy hai chữ số cuối mỗi lần'),(c.replace('s += n % 10','s += 1'),'nếu chỉ đếm số chữ số'),(c.replace('s = 0','s = 1'),'nếu khởi tạo s = 1'),(c.replace('n //= 10','n //= 100'),'nếu mỗi lần bỏ hai chữ số')])
# 4 đảo số
@tpl('rev-number','tinh-toan',3)
def _(r):
    n=r.choice([1234,5072,9081,3456,7120,4096,8531,2078,6543])+r.randint(0,9)*10
    c="n = %d\nr = 0\nwhile n > 0:\n    r = r * 10 + n %% 10\n    n //= 10\nprint(r)"%n
    return dict(code=c,stem=S_OUT,why='Mỗi vòng: r nhân 10 rồi cộng chữ số cuối của n, nên các chữ số được ghép lại theo thứ tự ngược.',
     mut=[(c.replace('r * 10 + n % 10','r + n % 10'),'nếu quên nhân 10 (chỉ cộng các chữ số)'),(c.replace('r * 10 + n % 10','n % 10 * 10 + r'),'nếu viết sai thứ tự ghép'),(c.replace('print(r)','print(n)'),'nếu in n đã về 0'),(c.replace('r * 10','r * 100'),'nếu nhân 100 thay vì 10')])
# 5 cắt xâu
@tpl('slice','xau-danh-sach',2)
def _(r):
    s=r.choice(['informatics','programming','algorithm','database','computer','keyboard','network','variable','function'])
    i=r.randint(1,3);j=r.randint(5,len(s)-1)
    st=r.choice([1,2])
    form=[("s[%d:%d]"%(i,j),'s[i:j] lấy các kí tự từ chỉ số i đến j - 1'),("s[::-1]",'s[::-1] đảo ngược xâu'),("s[%d:]"%i,'s[i:] lấy từ chỉ số i đến hết xâu'),("s[:%d]"%j,'s[:j] lấy j kí tự đầu'),("s[::2]",'s[::2] lấy kí tự cách một'),("s[-3:]",'s[-3:] lấy 3 kí tự cuối'),("s[1:-1]",'s[1:-1] bỏ kí tự đầu và cuối')]
    e,w=r.choice(form)
    c="s = %r\nprint(%s)"%(s,e)
    alts=[x for x in form if x[0]!=e]
    r.shuffle(alts)
    return dict(code=c,stem=S_OUT,why='Chỉ số xâu bắt đầu từ 0. '+w+'.',
     mut=[("s = %r\nprint(%s)"%(s,a[0]),'đây là kết quả của '+a[0]+', không phải '+e) for a in alts[:5]])
# 6 list comprehension
@tpl('listcomp','xau-danh-sach',3)
def _(r):
    n=r.randint(6,12);m=r.choice([2,3,4])
    c="a = [x * x for x in range(1, %d) if x %% %d != 0]\nprint(sum(a), len(a))"%(n,m)
    return dict(code=c,stem=S_OUT,why='Danh sách gồm bình phương các x trong 1..%d không chia hết cho %d; in tổng và số phần tử.'%(n-1,m),
     mut=[(c.replace('!= 0','== 0'),'nếu lấy các x chia hết (đảo điều kiện)'),(c.replace('range(1, %d)'%n,'range(1, %d)'%(n+1)),'nếu tưởng range lấy cả %d'%n),(c.replace('x * x','x'),'nếu quên bình phương'),(c.replace('range(1,','range(0,'),'nếu bắt đầu từ 0 (cùng tổng nhưng...)' )])
# 7 vòng lặp lồng đếm
@tpl('nested-count','do-phuc-tap',3)
def _(r):
    n=r.randint(3,7);m=r.randint(3,6)
    c="d = 0\nfor i in range(%d):\n    for j in range(i, %d):\n        d += 1\nprint(d)"%(n,m)
    return dict(code=c,stem='Biến d sau khi chạy đoạn chương trình là bao nhiêu?',why='Vòng trong chạy từ i đến %d - 1, tức %d - i lần nếu i < %d, ngược lại không chạy. Cộng các giá trị này theo i.'%(m,m,m),
     mut=[(c.replace('range(i, %d)'%m,'range(%d)'%m),'nếu vòng trong luôn chạy từ 0'),(c.replace('range(i, %d)'%m,'range(i + 1, %d)'%m),'nếu vòng trong bắt đầu từ i + 1'),(c.replace('range(%d):\n    for'%n,'range(%d):\n    for'%(n+1)),'nếu vòng ngoài chạy thêm một lần'),(c.replace('d += 1','d += 2'),'nếu mỗi lần tăng 2')])
# 8 hàm, tham số mặc định
@tpl('func-default','ham-pham-vi',3)
def _(r):
    a=r.randint(2,9);b=r.randint(2,9);k=r.randint(2,5)
    c="def f(x, y=%d):\n    return x * y + %d\n\nprint(f(%d), f(%d, %d), f(y=%d, x=%d))"%(k,r.randint(1,5),a,a,b,b,a)
    base=runpy(c)
    return dict(code=c,stem=S_OUT,why='Khi gọi thiếu đối số y thì y nhận giá trị mặc định; gọi theo tên f(y=…, x=…) không phụ thuộc thứ tự.',
     mut=[(c.replace('f(y=%d, x=%d)'%(b,a),'f(%d, %d)'%(b,a)),'nếu nhầm thứ tự đối số trong lời gọi cuối'),(c.replace('y=%d'%k,'y=%d'%(k+1),1),'nếu giá trị mặc định lớn hơn 1'),(c.replace('x * y +','x + y +'),'nếu nhầm phép nhân thành cộng'),(c.replace('f(%d, %d)'%(a,b),'f(%d)'%a),'nếu dùng giá trị mặc định cho lời gọi thứ hai')])
# 9 đệ quy
@tpl('recur','de-quy',3)
def _(r):
    n=r.randint(4,8)
    kind=r.choice(['fact','fib','sumn','pow'])
    if kind=='fact': c="def f(n):\n    if n <= 1:\n        return 1\n    return n * f(n - 1)\n\nprint(f(%d))"%n; w='f(n) = n * f(n - 1), điều kiện dừng n <= 1 trả về 1: đây là n!'; mut=[(c.replace('return 1','return 0'),'nếu cơ sở trả về 0 thì mọi tích đều bằng 0'),(c.replace('n * f(n - 1)','n + f(n - 1)'),'nếu nhầm phép nhân thành cộng'),(c.replace('n <= 1','n <= 2'),'nếu dừng sớm ở n = 2 (trả về 1)'),(c.replace('f(n - 1)','f(n - 2)'),'nếu gọi f(n - 2)')]
    elif kind=='fib': c="def f(n):\n    if n <= 2:\n        return 1\n    return f(n - 1) + f(n - 2)\n\nprint(f(%d))"%(n+2); w='Dãy Fibonacci: f(1) = f(2) = 1, f(n) = f(n - 1) + f(n - 2).'; mut=[(c.replace('n <= 2','n <= 1'),'nếu chỉ f(1) = 1 thì f(2) vẫn đệ quy xuống f(0)...'),(c.replace('f(n - 1) + f(n - 2)','f(n - 1) + f(n - 1)'),'nếu nhầm f(n - 2) thành f(n - 1)'),(c.replace('return 1','return 2'),'nếu cơ sở là 2'),(c.replace('+ f(n - 2)','* f(n - 2)'),'nếu nhầm cộng thành nhân')]
    elif kind=='sumn': c="def f(n):\n    if n == 0:\n        return 0\n    return n + f(n - 1)\n\nprint(f(%d))"%(n+3); w='f(n) = n + f(n - 1), f(0) = 0: tổng các số từ 1 đến n.'; mut=[(c.replace('return 0','return 1'),'nếu cơ sở trả về 1'),(c.replace('n + f(n - 1)','n * f(n - 1)'),'nếu nhầm cộng thành nhân (kết quả 0)'),(c.replace('f(n - 1)','f(n - 2)'),'nếu giảm 2 mỗi lần (bỏ qua một nửa số)'),(c.replace('n == 0','n == 1'),'nếu dừng ở n == 1 (trả về 0 thay vì cộng 1)')]
    else: c="def f(a, n):\n    if n == 0:\n        return 1\n    return a * f(a, n - 1)\n\nprint(f(%d, %d))"%(r.randint(2,4),n); w='f(a, n) = a * f(a, n - 1), f(a, 0) = 1: lũy thừa a^n.'; mut=[(c.replace('return 1','return 0'),'nếu cơ sở là 0'),(c.replace('a * f','a + f'),'nếu nhầm nhân thành cộng'),(c.replace('n - 1','n - 2'),'nếu giảm 2 mỗi lần'),(c.replace('n == 0','n == 1'),'nếu dừng ở n == 1')]
    return dict(code=c,stem=S_OUT,why=w,mut=mut)
# 10 vị trí max
@tpl('argmax','thuat-toan',2)
def _(r):
    a=[r.randint(1,40) for _ in range(r.randint(6,9))]
    c="a = %s\nm = 0\nfor i in range(1, len(a)):\n    if a[i] > a[m]:\n        m = i\nprint(m, a[m])"%a
    return dict(code=c,stem=S_OUT,why='m lưu chỉ số của phần tử lớn nhất đã gặp; chỉ cập nhật khi gặp giá trị lớn hơn hẳn (dấu >), nên khi có giá trị bằng nhau, chỉ số đầu tiên được giữ.',
     mut=[(c.replace('a[i] > a[m]','a[i] >= a[m]'),'nếu dùng >= thì chỉ số cuối cùng của giá trị lớn nhất được giữ'),(c.replace('a[i] > a[m]','a[i] < a[m]'),'nếu đổi thành tìm phần tử nhỏ nhất'),(c.replace('print(m, a[m])','print(a[m], m)'),'nếu in ngược thứ tự'),(c.replace('range(1, len(a))','range(1, len(a) - 1)'),'nếu bỏ sót phần tử cuối')])
# 11 chọn/chèn k lượt
@tpl('sort-pass','sap-xep',3)
def _(r):
    n=r.randint(5,7);a=r.sample(range(1,50),n);k=r.randint(1,n-2)
    kind=r.choice(['sel','ins','bub'])
    if kind=='sel':
        c="a = %s\nn = len(a)\nfor i in range(%d):\n    m = i\n    for j in range(i + 1, n):\n        if a[j] < a[m]:\n            m = j\n    a[i], a[m] = a[m], a[i]\nprint(a)"%(a,k)
        w='Sắp xếp chọn: mỗi lượt i tìm phần tử nhỏ nhất trong a[i..n-1] rồi đổi chỗ về vị trí i; sau %d lượt có %d phần tử nhỏ nhất đứng đầu.'%(k,k)
        mut=[(c.replace('range(%d)'%k,'range(%d)'%(k+1)),'nếu chạy thêm một lượt'),(c.replace('range(%d)'%k,'range(%d)'%(k-1)) if k>1 else c.replace('a[j] < a[m]','a[j] > a[m]'),'nếu chạy ít hơn một lượt' if k>1 else 'nếu đổi thành chọn phần tử lớn nhất'),(c.replace('a[j] < a[m]','a[j] > a[m]'),'nếu chọn phần tử lớn nhất đưa về đầu'),(c.replace('a[i], a[m] = a[m], a[i]','pass'),'nếu không đổi chỗ (mảng giữ nguyên)')]
    elif kind=='ins':
        c="a = %s\nfor i in range(1, %d):\n    x = a[i]\n    j = i - 1\n    while j >= 0 and a[j] > x:\n        a[j + 1] = a[j]\n        j -= 1\n    a[j + 1] = x\nprint(a)"%(a,k+1)
        w='Sắp xếp chèn: sau lượt i, đoạn a[0..i] đã được sắp xếp tăng dần; các phần tử còn lại giữ nguyên.'
        mut=[(c.replace('range(1, %d)'%(k+1),'range(1, %d)'%(k+2)),'nếu chạy thêm một lượt'),(c.replace('range(1, %d)'%(k+1),'range(1, %d)'%k) if k>1 else c.replace('a[j] > x','a[j] < x'),'nếu chạy ít hơn một lượt' if k>1 else 'nếu so sánh ngược chiều'),(c.replace('a[j] > x','a[j] < x'),'nếu so sánh ngược chiều (xếp giảm dần phần đầu)'),(c.replace('a[j + 1] = x','pass'),'nếu quên đặt x vào vị trí chèn')]
    else:
        c="a = %s\nn = len(a)\nfor i in range(%d):\n    for j in range(n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\nprint(a)"%(a,k)
        w='Sắp xếp nổi bọt: mỗi lượt đẩy phần tử lớn nhất còn lại về cuối; sau %d lượt có %d phần tử lớn nhất ở cuối đúng vị trí.'%(k,k)
        mut=[(c.replace('range(%d):'%k,'range(%d):'%(k+1),1),'nếu chạy thêm một lượt'),(c.replace('range(%d):'%k,'range(%d):'%(k-1),1) if k>1 else c.replace('a[j] > a[j + 1]','a[j] < a[j + 1]'),'nếu chạy ít hơn một lượt' if k>1 else 'nếu so sánh ngược chiều'),(c.replace('a[j] > a[j + 1]','a[j] < a[j + 1]'),'nếu so sánh ngược chiều (đẩy phần tử nhỏ về cuối)'),(c.replace('n - 1 - i','n - 1'),'nếu bỏ giới hạn n - 1 - i (kết quả sau k lượt vẫn như nhau hay không tùy dữ liệu)')]
    return dict(code=c,stem='Sau khi chạy đoạn chương trình, mảng a được in ra như thế nào?',why=w,mut=mut)
# 12 tìm kiếm nhị phân: số bước
@tpl('binsearch','tim-kiem',3)
def _(r):
    n=r.randint(8,31);a=sorted(r.sample(range(1,100),n));x=r.choice(a+[r.randint(1,99)])
    c="a = %s\nx = %d\nl, h, d = 0, len(a) - 1, 0\nwhile l <= h:\n    d += 1\n    m = (l + h) // 2\n    if a[m] == x:\n        break\n    if a[m] < x:\n        l = m + 1\n    else:\n        h = m - 1\nprint(d)"%(a,x)
    return dict(code=c,stem='Biến d (số lần so sánh vòng lặp) khi kết thúc là bao nhiêu?',why='Tìm kiếm nhị phân chia đôi đoạn cần tìm sau mỗi lần; d đếm số lần lặp (mỗi lần xét phần tử giữa).',
     mut=[(c.replace('l = m + 1','l = m'),'nếu cập nhật l = m có thể lặp vô hạn (không dùng)') ,(c.replace('d = 0','d = 0').replace('m = (l + h) // 2','m = (l + h + 1) // 2'),'nếu lấy phần tử giữa làm tròn lên'),(c.replace('h = m - 1','h = m - 2'),'nếu thu hẹp h quá mức'),(c.replace('d += 1','d += 2'),'nếu đếm mỗi lần là 2')])
# 13 xâu: đếm nguyên âm
@tpl('str-count','xau',2)
def _(r):
    w=r.choice(['Programming is fun','Information Technology','Database Systems','Computer Science','Network Security','Artificial Intelligence','Learn Python Today'])
    c="s = %r\nd = 0\nfor ch in s.lower():\n    if ch in 'aeiou':\n        d += 1\nprint(d, len(s))"%w
    return dict(code=c,stem=S_OUT,why='lower() đưa về chữ thường để so sánh với nguyên âm; len(s) đếm cả dấu cách.',
     mut=[(c.replace('s.lower()','s'),'nếu không đổi về chữ thường thì bỏ sót nguyên âm viết hoa'),(c.replace("'aeiou'","'aeiouy'"),'nếu tính cả y là nguyên âm'),(c.replace("not in","in").replace("in 'aeiou'","not in 'aeiou'"),'nếu đếm kí tự không phải nguyên âm'),(c.replace('len(s)','len(s.replace(" ", ""))'),'nếu len không tính dấu cách')])
# 14 xử lí xâu split/join
@tpl('split-join','xau',2)
def _(r):
    ws=r.sample(['an','binh','chi','dung','ha','khoa','lan','minh','nam','oanh'],4)
    s=' '.join(ws)
    form=r.choice([("' '.join(w[0].upper() + w[1:] for w in s.split())",'Viết hoa chữ cái đầu mỗi từ: split tách theo dấu cách, join ghép lại'),("'-'.join(s.split())",'split rồi join bằng dấu gạch nối'),("s.split()[-1] + '/' + s.split()[0]",'Lấy từ cuối và từ đầu của danh sách tách'),("str(len(s.split())) + ':' + s.upper()",'len(s.split()) là số từ; upper() viết hoa toàn bộ')])
    c="s = %r\nprint(%s)"%(s,form[0])
    alts=[("' '.join(w[0].upper() + w[1:] for w in s.split())",''),("'-'.join(s.split())",''),("s.split()[-1] + '/' + s.split()[0]",''),("str(len(s.split())) + ':' + s.upper()",'')]
    alts=[a for a in alts if a[0]!=form[0]]
    return dict(code=c,stem=S_OUT,why=form[1]+'.',mut=[("s = %r\nprint(%s)"%(s,a[0]),'đây là kết quả của một biểu thức khác (%s)'%a[0]) for a in alts]+[(c.replace('.split()','.split(" ")') if False else "s = %r\nprint(s.title())"%s,'đây là kết quả của s.title()')])
# 15 list thao tác
@tpl('list-ops','xau-danh-sach',2)
def _(r):
    a=r.sample(range(1,20),5);x=r.randint(21,30);p=r.randint(1,3)
    c="a = %s\na.append(%d)\na.insert(%d, 99)\na.pop()\na.remove(a[0])\nprint(a, len(a))"%(a,x,p)
    return dict(code=c,stem=S_OUT,why='append thêm vào cuối; insert(p, v) chèn v vào vị trí p; pop() bỏ phần tử cuối; remove(v) xóa lần xuất hiện đầu tiên của giá trị v.',
     mut=[(c.replace('a.pop()','a.pop(0)'),'nếu pop(0) bỏ phần tử đầu'),(c.replace('a.insert(%d, 99)'%p,'a.insert(%d, 99)'%(p+1)),'nếu chèn lệch một vị trí'),(c.replace('a.remove(a[0])','del a[0]') .replace('a.pop()','a.pop()')+'\n#','nếu dùng del a[0] (cùng kết quả)' ) if False else (c.replace('a.remove(a[0])','a.remove(99)'),'nếu xóa giá trị 99 vừa chèn'),(c.replace('a.pop()\n',''),'nếu không có lệnh pop()')])
# 16 ma trận
@tpl('matrix','mang-2d',3)
def _(r):
    n=r.randint(3,4);m=[[r.randint(1,9) for _ in range(n)] for _ in range(n)]
    form=r.choice([("sum(m[i][i] for i in range(%d))"%n,'tổng đường chéo chính gồm các phần tử m[i][i]'),("sum(m[i][%d - i] for i in range(%d))"%(n-1,n),'tổng đường chéo phụ gồm các phần tử m[i][n - 1 - i]'),("[sum(row) for row in m]",'tổng từng hàng'),("[sum(m[i][j] for i in range(%d)) for j in range(%d)]"%(n,n),'tổng từng cột'),("max(max(row) for row in m)",'phần tử lớn nhất toàn ma trận')])
    c="m = %s\nprint(%s)"%(m,form[0])
    alts=[("sum(m[i][i] for i in range(%d))"%n,'đường chéo chính'),("sum(m[i][%d - i] for i in range(%d))"%(n-1,n),'đường chéo phụ'),("[sum(row) for row in m]",'tổng các hàng'),("[sum(m[i][j] for i in range(%d)) for j in range(%d)]"%(n,n),'tổng các cột'),("max(max(row) for row in m)",'phần tử lớn nhất')]
    alts=[a for a in alts if a[0]!=form[0]]
    return dict(code=c,stem=S_OUT,why='Ma trận lưu dưới dạng danh sách các hàng: m[i][j] là phần tử hàng i, cột j. Biểu thức tính '+form[1]+'.',mut=[("m = %s\nprint(%s)"%(m,a[0]),'đây là kết quả của '+a[1]) for a in alts])
# 17 stack/queue
@tpl('stack-queue','cau-truc-du-lieu',3)
def _(r):
    ops=[r.choice(['push','push','pop']) for _ in range(8)];vals=iter(range(1,20));k=r.choice(['stack','queue'])
    lines=['q = []']
    for o in ops:
        if o=='push': lines.append('q.append(%d)'%next(vals))
        else: lines.append('q.pop()' if k=='stack' else 'q.pop(0)')
    # tránh pop rỗng
    sim=[];lines2=['q = []'];vals=iter(range(1,20))
    for o in ops:
        if o=='push': v=next(vals);sim.append(v);lines2.append('q.append(%d)'%v)
        elif sim: sim.pop() if k=='stack' else sim.pop(0);lines2.append('q.pop()' if k=='stack' else 'q.pop(0)')
    c='\n'.join(lines2)+'\nprint(q)'
    if len(sim)<2: return None
    alt=c.replace('q.pop()','q.pop(0)') if k=='stack' else c.replace('q.pop(0)','q.pop()')
    return dict(code=c,stem='Danh sách q đóng vai trò %s. Kết quả in ra là:'%('ngăn xếp (lấy phần tử cuối)' if k=='stack' else 'hàng đợi (lấy phần tử đầu)'),why=('Ngăn xếp (LIFO): pop() lấy phần tử vào sau cùng.' if k=='stack' else 'Hàng đợi (FIFO): pop(0) lấy phần tử vào đầu tiên.'),
     mut=[(alt,'nếu dùng sai cách lấy phần tử (%s thay vì %s)'%('pop(0)' if k=='stack' else 'pop()','pop()' if k=='stack' else 'pop(0)')),(c.replace('q.pop(0)','pass').replace('q.pop()','pass'),'nếu bỏ qua các lệnh lấy phần tử (không có phần tử nào bị lấy)'),(c+'\nq.reverse()'.replace('\nq.reverse()','')+'', 'x') if False else ('\n'.join(lines2)+'\nprint(q[::-1])','nếu in ngược danh sách'),('\n'.join(lines2)+'\nprint(len(q))','nếu in số phần tử thay vì danh sách')])
# 18 gcd
@tpl('gcd','thuat-toan',3)
def _(r):
    a=r.randint(20,200);b=r.randint(10,150)
    c="a, b = %d, %d\nd = 0\nwhile b != 0:\n    a, b = b, a %% b\n    d += 1\nprint(a, d)"%(a,b)
    return dict(code=c,stem=S_OUT,why='Thuật toán Euclid: thay (a, b) bằng (b, a %% b) cho tới khi b = 0; khi đó a là ước chung lớn nhất, d là số bước.',
     mut=[(c.replace('a, b = b, a % b','a, b = b, a // b'),'nếu dùng // thay cho %'),(c.replace('while b != 0','while b > 1'),'nếu dừng khi b <= 1'),(c.replace('print(a, d)','print(b, d)'),'nếu in b (bằng 0) thay vì a'),(c.replace('d += 1','d += 2'),'nếu đếm mỗi bước là 2')])
# 19 nguyên tố
@tpl('prime','thuat-toan',3)
def _(r):
    n=r.randint(10,60)
    c="n = %d\nd = 0\nfor i in range(2, n + 1):\n    ok = True\n    for j in range(2, i):\n        if i %% j == 0:\n            ok = False\n            break\n    if ok:\n        d += 1\nprint(d)"%n
    return dict(code=c,stem='Với n = %d, chương trình in ra gì?'%n,why='Vòng ngoài duyệt i từ 2 đến n; i là số nguyên tố nếu không có j nào trong 2..i-1 chia hết i. d đếm số nguyên tố không vượt quá n.',
     mut=[(c.replace('range(2, n + 1)','range(2, n)'),'nếu bỏ cận n (range(2, n))'),(c.replace('i % j == 0','i % j == 1'),'nếu sai điều kiện chia hết'),(c.replace('range(2, i)','range(1, i)'),'nếu j chạy từ 1 (1 luôn chia hết) nên không số nào là nguyên tố'),(c.replace('d += 1','d += i'),'nếu cộng giá trị i thay vì đếm')])
# 20 toán tử
@tpl('operators','bieu-thuc',2)
def _(r):
    a=r.randint(10,99);b=r.randint(3,9)
    c="a, b = %d, %d\nprint(a // b, a %% b, a ** 2 // b, -a // b, abs(-a) %% b)"%(a,b)
    return dict(code=c,stem=S_OUT,why='// là chia lấy phần nguyên làm tròn xuống (kể cả số âm), %% là chia lấy dư, ** là lũy thừa. Chú ý -a // b khác -(a // b).',
     mut=[(c.replace('-a // b','-(a // b)'),'nếu coi -a // b là -(a // b) (cắt về 0)'),(c.replace('a // b,','a / b,'),'nếu dùng / cho số thực'),(c.replace('a ** 2 // b','a * 2 // b'),'nếu nhầm ** thành *'),(c.replace('a % b','a // b').replace('a // b, a // b','a // b, a % b') if False else c.replace('abs(-a) % b','-a % b'),'nếu dùng -a % b (dư không âm)')])
# 21 điều kiện
@tpl('if-chain','bieu-thuc',2)
def _(r):
    x=r.randint(-5,25)
    c="x = %d\nif x > 20:\n    r = 'A'\nelif x > 10:\n    r = 'B'\nif x %% 2 == 0:\n    r = r + 'C'\nelse:\n    r = 'D'\nprint(r)"%x
    sim=None
    return dict(code=c,stem='Với x = %d, chương trình in ra gì? (nếu có lỗi, đó là lỗi gì?)'%x,why='Chỉ nhánh đầu tiên đúng của chuỗi if/elif được thực hiện; nhưng if thứ hai độc lập. Nếu r chưa được gán mà cộng chuỗi sẽ gây lỗi.',
     mut=[(c.replace('x = %d'%x,'x = %d'%(x+3)),'nếu x lớn hơn 3 đơn vị'),(c.replace("elif","if"),'nếu đổi elif thành if'),(c.replace("r = r + 'C'","r = 'C'"),'nếu gán r = \'C\' thay vì nối'),(c.replace("else:\n    r = 'D'","else:\n    r = r + 'D'"),'nếu else cũng nối chuỗi')])
# 22 try except
@tpl('try-except','loi-chay',3)
def _(r):
    a=[r.randint(1,9) for _ in range(4)];idx=r.randint(2,6);d=r.choice([0,2])
    c="a = %s\ntry:\n    print(a[%d] // %d)\nexcept ZeroDivisionError:\n    print('chia 0')\nexcept IndexError:\n    print('vuot chi so')\nfinally:\n    print('xong')"%(a,idx,d)
    return dict(code=c,stem=S_OUT,why='Biểu thức a[i] được tính trước: nếu chỉ số vượt phạm vi thì IndexError xảy ra trước khi thực hiện phép chia. finally luôn chạy.',
     mut=[(c.replace("print('xong')","pass"),'nếu bỏ finally thì không in "xong"'),(c.replace('ZeroDivisionError','IndexError',1).replace('IndexError:\n    print(\'vuot','ZeroDivisionError:\n    print(\'vuot'),'nếu đổi thứ tự hai loại lỗi'),(c.replace('// %d'%d,'// 1'),'nếu chia cho 1 (không lỗi chia 0)'),(c.replace('a[%d]'%idx,'a[0]'),'nếu truy cập a[0] (hợp lệ)')])
# 23 độ phức tạp: đếm phép
@tpl('complexity','do-phuc-tap',3)
def _(r):
    n=r.choice([8,10,16,20,32,50,64]);kind=r.choice(['log','n2','n3','nlog'])
    if kind=='log': c="n = %d\nd = 0\ni = 1\nwhile i < n:\n    i *= 2\n    d += 1\nprint(d)"%n; w='i nhân đôi mỗi vòng: số vòng lặp ≈ log2(n) (làm tròn lên).'; mut=[(c.replace('i *= 2','i += 2'),'nếu i tăng 2 mỗi vòng (cỡ n/2)'),(c.replace('i < n','i <= n'),'nếu dùng i <= n'),(c.replace('i = 1','i = 2'),'nếu bắt đầu từ i = 2'),(c.replace('i *= 2','i *= 3'),'nếu i nhân 3 mỗi vòng')]
    elif kind=='n2': c="n = %d\nd = 0\nfor i in range(1, n + 1):\n    for j in range(i):\n        d += 1\nprint(d)"%(min(n,20)); w='Số lần thực hiện d += 1 là 1 + 2 + … + n = n(n+1)/2.'; mut=[(c.replace('range(i)','range(n)'),'nếu vòng trong luôn chạy n lần (n²)'),(c.replace('range(1, n + 1)','range(n)'),'nếu vòng ngoài chạy 0..n-1'),(c.replace('range(i)','range(i + 1)'),'nếu vòng trong chạy i + 1 lần'),(c.replace('d += 1','d += 2'),'nếu mỗi lần tăng 2')]
    elif kind=='n3': c="n = %d\nd = 0\nfor i in range(n):\n    for j in range(n):\n        for k in range(%d):\n            d += 1\nprint(d)"%(min(n,12),r.randint(2,4)); w='Ba vòng lặp lồng nhau với số lần lặp độc lập nhân với nhau.'; mut=[(c.replace('range(n):\n        for','range(n - 1):\n        for',1),'nếu vòng giữa chạy n - 1 lần'),(c.replace('d += 1','d += 2'),'nếu mỗi lần tăng 2'),(c.replace('range(n):\n    for','range(n + 1):\n    for',1),'nếu vòng ngoài chạy n + 1 lần'),(c.replace('range(n):\n        for','range(1, n):\n        for',1),'nếu vòng giữa bỏ giá trị 0')]
    else: c="n = %d\nd = 0\nfor i in range(n):\n    j = 1\n    while j < n:\n        j *= 2\n        d += 1\nprint(d)"%min(n,32); w='Vòng ngoài n lần, mỗi lần vòng trong ≈ log2(n) lần, tổng ≈ n log n.'; mut=[(c.replace('j *= 2','j += 2'),'nếu j tăng 2 mỗi vòng'),(c.replace('range(n)','range(n + 1)'),'nếu vòng ngoài thêm một lần'),(c.replace('j < n','j <= n'),'nếu dùng j <= n'),(c.replace('j = 1','j = 2'),'nếu j bắt đầu từ 2')]
    return dict(code=c,stem='Giá trị d in ra là bao nhiêu?',why=w,mut=mut)
# 24 hoán đổi, gán đồng thời
@tpl('assign','bieu-thuc',2)
def _(r):
    a,b,c0=r.sample(range(1,20),3)
    c="a, b, c = %d, %d, %d\na, b = b, a + b\nc = c + a * b\nb, c = c - b, b\nprint(a, b, c)"%(a,b,c0)
    return dict(code=c,stem=S_OUT,why='Phép gán đồng thời tính toàn bộ vế phải bằng giá trị cũ rồi mới gán; vì vậy b = a + b dùng a cũ.',
     mut=[(c.replace('a, b = b, a + b','a = b\nb = a + b'),'nếu gán tuần tự (b = a + b dùng a mới)'),(c.replace('b, c = c - b, b','b = c - b\nc = b'),'nếu tách phép gán đồng thời'),(c.replace('a * b','a + b'),'nếu nhầm nhân thành cộng'),(c.replace('print(a, b, c)','print(c, b, a)'),'nếu in ngược thứ tự')])
# 25 vòng while điều kiện dừng
@tpl('while-cond','vong-lap',2)
def _(r):
    n=r.randint(20,200);k=r.choice([2,3,5])
    c="n = %d\nd = 0\nwhile n %% %d != 0 or n > 20:\n    n = n - 1\n    d += 1\nprint(n, d)"%(n,k)
    return dict(code=c,stem=S_OUT,why='Vòng lặp dừng khi n %% %d == 0 và n <= 20 (điều kiện kép với or); mỗi vòng n giảm 1, d tăng 1.'%k,
     mut=[(c.replace(' or ',' and '),'nếu dùng and thay cho or'),(c.replace('n > 20','n > 10'),'nếu ngưỡng là 10'),(c.replace('n - 1','n - 2'),'nếu n giảm 2 mỗi vòng'),(c.replace('!= 0','== 0'),'nếu đảo điều kiện chia hết')])
# 26 chuỗi đệm / định dạng
@tpl('str-format','xau',2)
def _(r):
    n=r.randint(2,6);s=r.choice(['ab','xyz','tin','hoc','py','12'])
    c="s = %r\nk = %d\nprint(s * k, len(s * k), (s + '-') * 2, s[::-1] * 2 == (s * 2)[::-1])"%(s,n)
    return dict(code=c,stem=S_OUT,why='Phép * lặp lại xâu k lần; len(s*k) = k × len(s); đảo ngược xâu lặp bằng lặp xâu đảo ngược.',
     mut=[(c.replace('s * k, len(s * k)','s + str(k), len(s) + k'),'nếu nhầm * thành ghép số'),(c.replace("(s + '-') * 2","s + '-' * 2"),'nếu thiếu ngoặc quanh s + "-" (chỉ lặp dấu gạch)'),(c.replace('== (s * 2)[::-1]','!= (s * 2)[::-1]'),'nếu đảo điều kiện so sánh'),(c.replace('len(s * k)','len(s) * 2'),'nếu nhầm công thức độ dài')])
# 27 đếm tần suất bằng danh sách
@tpl('freq','xau-danh-sach',3)
def _(r):
    a=[r.randint(0,4) for _ in range(r.randint(8,12))]
    c="a = %s\ncnt = [0] * 5\nfor x in a:\n    cnt[x] += 1\nm = max(cnt)\nprint(cnt, cnt.index(m), m)"%a
    return dict(code=c,stem=S_OUT,why='Mảng đếm: cnt[x] tăng 1 mỗi lần gặp x; index(m) trả chỉ số đầu tiên đạt giá trị lớn nhất.',
     mut=[(c.replace('cnt.index(m)','cnt.index(m) + 1'),'nếu cộng thêm 1 vào chỉ số'),(c.replace('max(cnt)','min(cnt)'),'nếu lấy giá trị nhỏ nhất'),(c.replace('cnt[x] += 1','cnt[x] = 1'),'nếu gán 1 thay vì tăng'),(c.replace('[0] * 5','[0] * 5').replace('print(cnt, cnt.index(m), m)','print(cnt[::-1], cnt.index(m), m)'),'nếu in danh sách ngược')])
# 28 hàm đệ quy trên xâu
@tpl('rec-str','de-quy',3)
def _(r):
    s=r.choice(['abcde','tin hoc','python','hsg12','level','hello'])
    kind=r.choice(['rev','cnt'])
    if kind=='rev': c="def f(s):\n    if len(s) <= 1:\n        return s\n    return f(s[1:]) + s[0]\n\nprint(f(%r))"%s; w='f đảo xâu: lấy phần còn lại sau kí tự đầu, đảo nó, rồi ghép kí tự đầu vào cuối.'; mut=[(c.replace('f(s[1:]) + s[0]','s[0] + f(s[1:])'),'nếu ghép kí tự đầu vào trước (xâu không đổi)'),(c.replace('s[1:]','s[:-1]'),'nếu cắt kí tự cuối'),(c.replace('<= 1','<= 2'),'nếu dừng khi còn hai kí tự'),(c.replace('return s\n','return ""\n'),'nếu cơ sở trả về xâu rỗng')]
    else: c="def f(s):\n    if s == '':\n        return 0\n    return (1 if s[0] in 'aeiou' else 0) + f(s[1:])\n\nprint(f(%r))"%s; w='f đếm nguyên âm: xét kí tự đầu rồi cộng với kết quả của phần còn lại.'; mut=[(c.replace("in 'aeiou'","not in 'aeiou'"),'nếu đếm phụ âm và khoảng trắng'),(c.replace('f(s[1:])','f(s[2:])'),'nếu bỏ qua kí tự thứ hai mỗi lần'),(c.replace("(1 if s[0] in 'aeiou' else 0)","1"),'nếu đếm mọi kí tự'),(c.replace('return 0','return 1'),'nếu cơ sở trả về 1')]
    return dict(code=c,stem=S_OUT,why=w,mut=mut)

def gen(per=8,seed0=1):
    out=[];n=0
    for name,tag,lvl,f in T:
        cnt=0;att=0
        while cnt<per and att<per*12:
            att+=1;r=R(hash(name)%1000*1000+seed0*37+att)
            sp=f(r)
            if not sp: continue
            code=sp['code'];o=runpy(code)
            if o is None or o=='' or len(o)>110: continue
            key=norm(sp['stem']+code)
            if key in OLDSTEM or any(key==x for x in [norm(q['stem']+q.get('code','')) for q in out]): continue
            wr=[];seen={o}
            for m,why in sp['mut']:
                mo=runpy(m)
                if mo is None or mo=='' or mo in seen or len(mo)>110: continue
                seen.add(mo);w=why[4:] if why.startswith('nếu ') else why
                wr.append((mo,('Kết quả này chỉ xuất hiện nếu '+w if not why.startswith('đây là') else why)+'; chương trình đã cho (chạy thật) không in ra kết quả này.'))
            if len(wr)<3: continue
            cnt+=1;n+=1
            cl=_clm.setdefault(name,newcl())
            q=mk('v3-py-%s-%d'%(name,cnt),'python',lvl,[tag],sp['stem'],o,wr[:3],sp['why'].replace('%%','%')+' Kết quả chạy thật: '+o,'chạy thật chương trình cho kết quả đúng như vậy.',R(n*7+1),code=code,mono=True,src='verified-py',cl=cl)
            out.append(q)
    return out
_clm={}
if __name__=='__main__':
    import collections
    o=gen(8)
    print(len(o),collections.Counter(q['id'].split('-')[2] for q in o))
    print(json.dumps(o[3],ensure_ascii=False,indent=1)[:1800])

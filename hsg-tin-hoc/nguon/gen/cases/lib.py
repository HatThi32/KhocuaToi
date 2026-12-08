# Thư viện sinh nội dung "Giảng chi tiết từng trường hợp": mọi kết quả Python/SQL đều lấy bằng cách CHẠY THẬT.
import subprocess,sqlite3,json,sys,os,tempfile,textwrap
C={}   # 'unit:secIndex' -> [case,...]
def PY(code,inp=''):
    code=textwrap.dedent(code).strip('\n')
    r=subprocess.run([sys.executable,'-I','-c',code],input=inp,capture_output=True,text=True,timeout=10)
    if r.returncode:
        return r.stdout.rstrip('\n')+('\n' if r.stdout else '')+r.stderr.strip().splitlines()[-1]
    return r.stdout.rstrip('\n')
def py(t,code,p=None,inp='',steps=None,why=None,err=None,out=None):
    code=textwrap.dedent(code).strip('\n')
    c={'t':t,'p':p or [],'code':code,'lang':'python','out':PY(code,inp) if out is None else out}
    if inp:c['inp']=inp
    if steps:c['steps']=steps
    if why:c['why']=why
    if err:c['err']=err
    return c
DDL='''
create table KhachHang(MaKH integer primary key,TenKH text,ThanhPho text);
create table SanPham(MaSP integer primary key,TenSP text,Gia integer);
create table DonHang(MaDH integer primary key,MaKH integer references KhachHang(MaKH),MaSP integer references SanPham(MaSP),SoLuong integer,Ngay text);
insert into KhachHang values(1,'An','Hà Nội'),(2,'Bình','Đà Nẵng'),(3,'Chi','Hà Nội'),(4,'Dũng','Huế');
insert into SanPham values(1,'Bút',5000),(2,'Vở',12000),(3,'Cặp',250000);
insert into DonHang values(1,1,1,10,'2026-01-05'),(2,1,2,3,'2026-01-09'),(3,2,3,1,'2026-02-01'),(4,3,1,5,'2026-02-10'),(5,3,2,2,'2026-03-02');
'''
def SQLR(q,ddl=DDL):
    db=sqlite3.connect(':memory:');db.executescript(ddl)
    cur=db.execute(q);cols=[d[0] for d in cur.description] if cur.description else []
    rows=[['' if v is None else str(v) for v in r] for r in cur.fetchall()]
    return {'cols':cols,'rows':rows}
def sql(t,q,p=None,steps=None,why=None,err=None,ddl=DDL):
    q=textwrap.dedent(q).strip('\n')
    c={'t':t,'p':p or [],'sql':{'q':q,'res':SQLR(q,ddl)}}
    if steps:c['steps']=steps
    if why:c['why']=why
    if err:c['err']=err
    return c
def html(t,body,css='',p=None,steps=None,why=None,err=None):
    c={'t':t,'p':p or [],'html':{'css':css,'body':textwrap.dedent(body).strip('\n')}}
    if steps:c['steps']=steps
    if why:c['why']=why
    if err:c['err']=err
    return c
def txt(t,p,code=None,out=None,steps=None,why=None,err=None,lang=None):
    c={'t':t,'p':p}
    if code is not None:c['code']=textwrap.dedent(code).strip('\n');c['lang']=lang or 'text'
    if out is not None:c['out']=out
    if steps:c['steps']=steps
    if why:c['why']=why
    if err:c['err']=err
    return c
def put(unit,sec,*cases):C.setdefault('%s:%d'%(unit,sec),[]).extend(cases)
def save():
    p=os.path.join(os.path.dirname(__file__),'..','..','cases.js')
    s='const CASES='+json.dumps(C,ensure_ascii=False,separators=(',',':'))+';'
    open(p,'w',encoding='utf-8').write(s.replace('</','<\\/'))
    print('cases:',sum(len(v) for v in C.values()),'trường hợp,',len(C),'phần')

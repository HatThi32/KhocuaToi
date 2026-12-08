# -*- coding: utf-8 -*-
# Dựng bộ slide "Giảng chi tiết từng trường hợp" cho mỗi bài từ ../cases.js và ../units.js
exec(open('lib5.py',encoding='utf-8').read())
exec(open('lib6.py',encoding='utf-8').read()) if 'BROWSER' not in globals() else None
import json,sys,os,shutil
def jload(fn,var):
    s=open(fn,encoding='utf-8').read();s=s[s.index('{'):s.rindex('}')+1]
    return json.loads(s.replace('<\\/','</'))
U=jload('../units.js','UNITS') if False else None
raw=open('../units.js',encoding='utf-8').read()
i=raw.index('const UNITS=')+len('const UNITS=');j=raw.index(';\nconst UFIGS')
UN=json.loads(raw[i:j].replace('<\\/','</'))
raw=open('../cases.js',encoding='utf-8').read()
CS=json.loads(raw[len('const CASES='):].rstrip(';').replace('<\\/','</'))
CLS={'w1':'q_w1a','w2':'q_w2','w3':'q_w3a','w4':'q_w4','w5':'q_w5a','w6':'q_w6a','p1':'q_p1a','p2':'q_p2a','p3':'q_p3a','p4':'q_p4a','p5':'q_p5','p6':'q_p6a','p7':'q_p7','p8':'q_p8','c1':'q_c1','c2':'q_c2','c3':'q_c3a','c4':'q_c4a','c5':'q_c5','m1':'q_m1','m2':'q_m2','m3':'q_m3','m4':'q_m4a','a1':'q_a1','a2':'q_a2','a3':'q_a3','a4':'q_a4','n1':'q_n1','n2':'q_n2'}
BODY=lambda t:t
def sqltxt(r):
    cols,rows=r['cols'],r['rows']
    if not rows: return '(không có dòng nào)'
    w=[max(len(str(c)),*(len(str(x[i])) for x in rows)) for i,c in enumerate(cols)]
    f=lambda x:' | '.join(str(v).ljust(w[i]) for i,v in enumerate(x))
    return '\n'.join([f(cols),'-+-'.join('-'*n for n in w)]+[f(x) for x in rows])
def nl(s): return len(s.split('\n'))
def case_slides(c,B,no,cs):
    tt=cs['t'];t=esc('Trường hợp %d'%no+(': '+tt if len(tt)<=42 else ''));ttl='<p><b>'+esc(tt)+'</b></p>';out=[]
    p=[esc(x) for x in (cs.get('p') or [])]
    steps=[esc(x) for x in (cs.get('steps') or [])]
    why=cs.get('why');err=cs.get('err')
    if isinstance(why,list): why=' '.join(why)
    if isinstance(err,list): err=' · '.join(err)
    pb=ttl+(P(*p) if p else '')
    kw=''
    if why: kw+=KEY(esc(why))
    if err: kw+=WARN(esc(err))
    right=None;lefthtml=''
    if cs.get('code') is not None:
        code=cs['code'];fs=20 if nl(code)<=9 else 18
        right=CODE(code,fs)
        if cs.get('out') not in (None,''): right+=RES(OUT(cs['out'],22),'Kết quả khi chạy')
        if cs.get('inp'): right=card('Dữ liệu nhập',OUT(cs['inp'],22))+right
    elif cs.get('sql'):
        q=cs['sql']['q'];right=CODE(q,20 if nl(q)<=4 else 18)+RES(OUT(sqltxt(cs['sql']['res']),20),'Kết quả khi chạy')
    elif cs.get('html'):
        h=cs['html'];right=CODE(DEMO(h['body'],h.get('css','')),18 if nl(DEMO(h['body'],h.get('css','')))>7 else 20);hh=min(250,60+34*(h['body'].count('\n')+1));lefthtml=BROWSER(h['body'],h.get('css',''),h=hh,lab='Kết quả hiển thị')
    if right is None:
        # không có mã: giải thích bên trái, các bước bên phải
        left=card('Tình huống',pb)
        r=card('Giải thích từng bước',STEPS(steps)) if steps else ''
        out.append(S2(c,B,t,left+(KEY(esc(why)) if why else ''),r+(WARN(esc(err)) if err else '')))
        return out
    out.append(S2(c,B,t,card('Tình huống',pb)+lefthtml,right))
    if steps or kw:
        half=len(steps)>7 or sum(len(x) for x in steps)>520
        if half and len(steps)>=2:
            k=(len(steps)+1)//2
            out.append(S2(c,B,t+' (giải thích)',card('Giải thích từng bước (1)',STEPS(steps[:k])),card('Giải thích từng bước (2)',STEPS(steps[k:]))+kw))
        else:
            out.append(S2(c,B,t+' (giải thích)',card('Giải thích từng bước',STEPS(steps)) if steps else card('Ghi nhớ','<p>Xem lại kết quả ở slide trước.</p>'),kw or KEY('Xem lại kết quả và đối chiếu từng bước.')))
    return out
def build(unit):
    global c
    u=UN['u'][unit];c=CLS[unit];no=UN['order'].index(unit)+1
    B='BÀI %d'%no
    S=[TITLE('TIN HỌC · BÀI %d'%no,'GIẢNG CHI TIẾT<br>TỪNG TRƯỜNG HỢP','<b>%s</b>. Mỗi phần có tình huống cụ thể, ví dụ chạy thật, giải thích từng bước và lỗi hay gặp.'%esc(u['t']),[esc(s['h']) for s in u['secs']][:4])]
    allc=[]
    for i,s in enumerate(u['secs']):
        for k,cs in enumerate(CS.get('%s:%d'%(unit,i),[])):
            n=len(allc)+1;allc.append((s['h'],cs['t']))
            S+=case_slides(c,esc(B+' · '+s['h']),n,cs)
    items=['<b>%s</b>: %s'%(esc(h),esc(t)) for h,t in allc]
    half=(len(items)+1)//2
    S.append(S2(c,B,'Tóm tắt các trường hợp đã học',card('Danh sách (1)',ul(items[:half],4)),card('Danh sách (2)',ul(items[half:],4))))
    fn='cs-%s.html'%unit
    mkdeck(fn,'Bài %d · Giảng chi tiết từng trường hợp'%no,S)
    shutil.move(fn,'../../bai/'+fn)
if __name__=='__main__':
    for unit in (sys.argv[1:] or UN['order']): build(unit)

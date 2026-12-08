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

import re as _re
def _toks(x): return set(w for w in _re.findall(r'[\wÀ-ỹ]+',x.lower()) if len(w)>1)
def _ctext(cs):
    w=cs.get('why') or ''
    if isinstance(w,list): w=' '.join(w)
    return ' '.join([cs['t']]+(cs.get('p') or [])+[w,cs.get('code') or ''])
def assign(ps,cs):
    """gán mỗi câu khái niệm một trường hợp. Câu 'Định nghĩa/Khái niệm' dùng ví dụ cơ bản đầu tiên;
    các câu còn lại: ưu tiên mỗi ví dụ dùng một lần theo độ trùng từ (có trọng số hiếm), hết thì dùng lại ví dụ gần nhất."""
    import math
    docs=[_toks(_ctext(c)) for c in cs]
    df={}
    for d in docs:
        for w in d: df[w]=df.get(w,0)+1
    idf=lambda w:math.log(1+len(cs)/df.get(w,1))
    sc={}
    for j,p in enumerate(ps):
        tp=_toks(p)
        for k,d in enumerate(docs):
            inter=sum(idf(w) for w in tp&d);den=(sum(idf(w) for w in tp)*sum(idf(w) for w in d))**.5+1e-9
            sc[(j,k)]=inter/den
    asg={};used=set()
    for j,p in enumerate(ps):
        if (p.startswith('Định nghĩa') or p.startswith('Khái niệm')) and 0 not in used and cs:
            asg[j]=0;used.add(0)
    for (j,k),v in sorted(sc.items(),key=lambda x:-x[1]):
        if j in asg or k in used: continue
        asg[j]=k;used.add(k)
    for j in range(len(ps)):
        if j not in asg and cs: asg[j]=max(range(len(cs)),key=lambda k:sc[(j,k)])
    return asg
def ex_right(cs,mh=250):
    right=None;lefthtml=''
    if cs.get('code') is not None:
        code=cs['code'];fs=20 if nl(code)<=9 else 18
        right=CODE(code,fs)
        if cs.get('out') not in (None,''): right+=RES(OUT(cs['out'],22),'Kết quả khi chạy')
        if cs.get('inp'): right=card('Dữ liệu nhập',OUT(cs['inp'],22))+right
    elif cs.get('sql'):
        q=cs['sql']['q'];right=CODE(q,20 if nl(q)<=4 else 18)+RES(OUT(sqltxt(cs['sql']['res']),20),'Kết quả khi chạy')
    elif cs.get('html'):
        h=cs['html'];right=CODE(DEMO(h['body'],h.get('css','')),18 if nl(DEMO(h['body'],h.get('css','')))>7 else 20);hh=min(mh,60+34*(h['body'].count('\n')+1));lefthtml=BROWSER(h['body'],h.get('css',''),h=hh,lab='Kết quả hiển thị')
    return right,lefthtml
PRE=[('Định nghĩa:','Định nghĩa'),('Khái niệm:','Khái niệm'),('Quy trình:','Quy trình'),('Phân biệt:','Phân biệt'),('Tính chất:','Tính chất'),('Nhận xét:','Nhận xét'),('Chú ý','Chú ý'),('Cách nhớ:','Cách nhớ')]
def concept_slide(c,B,sec,j,p,cs):
    lab='Ý cần hiểu';txt=p
    for a,b in PRE:
        if p.startswith(a): lab=b;txt=p[len(a):].strip() if a.endswith(':') else p;break
    txt=txt[:1].upper()+txt[1:]
    right,lh=ex_right(cs,185)
    why=cs.get('why')
    if isinstance(why,list): why=' '.join(why)
    steps=[esc(x) for x in (cs.get('steps') or [])]
    left=card(lab,P(esc(txt)))+'<p style="margin:6px 0 0"><b>Ví dụ minh họa:</b> '+esc(cs['t'])+'</p>'
    if lh and right: right=right+lh;lh=''
    if right is None: right=card('Giải thích từng bước',STEPS(steps)) if steps else ''
    if not why and steps: why=cs['steps'][-1]
    kw=KEY('<b>Từ ví dụ rút ra:</b> '+esc(why)) if why else ''
    return S2(c,B,esc('Ý %d · %s'%(j+1,sec)) if len(sec)<=34 else esc('Ý %d'%(j+1)),left+kw,right)

def build(unit):
    global c
    u=UN['u'][unit];c=CLS[unit];no=UN['order'].index(unit)+1
    B='BÀI %d'%no
    S=[TITLE('TIN HỌC · BÀI %d'%no,'GIẢNG CHI TIẾT<br>TỪNG TRƯỜNG HỢP','<b>%s</b>. Mỗi khái niệm, đặc điểm đều đi kèm ví dụ chạy thật và kết quả để em tự rút ra.'%esc(u['t']),[esc(s['h']) for s in u['secs']][:4])]
    allc=[]
    for i,s_ in enumerate(u['secs']):
        cs_=CS.get('%s:%d'%(unit,i),[]);ps=s_.get('p',[]);asg=assign(ps,cs_) if cs_ else {}
        first=set();Bs=esc(B+' · '+s_['h'])
        for j,p in enumerate(ps):
            if j in asg:
                k=asg[j];S.append(concept_slide(c,Bs,s_['h'],j,p,cs_[k]))
                if k not in first:
                    first.add(k);allc.append((s_['h'],cs_[k]['t']))
                    S+=case_slides(c,Bs,len(allc),cs_[k])[1:]
        for k,cs in enumerate(cs_):
            if k in first: continue
            allc.append((s_['h'],cs['t']));S+=case_slides(c,Bs,len(allc),cs)
    items=['<b>%s</b>: %s'%(esc(h),esc(t)) for h,t in allc]
    half=(len(items)+1)//2
    S.append(S2(c,B,'Tóm tắt các trường hợp đã học',card('Danh sách (1)',ul(items[:half],4)),card('Danh sách (2)',ul(items[half:],4))))
    fn='cs-%s.html'%unit
    mkdeck(fn,'Bài %d · Giảng chi tiết từng trường hợp'%no,S)
    shutil.move(fn,'../../bai/'+fn)
if __name__=='__main__':
    for unit in (sys.argv[1:] or UN['order']): build(unit)

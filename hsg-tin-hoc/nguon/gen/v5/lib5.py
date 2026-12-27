# -*- coding: utf-8 -*-
import subprocess,sys,random,re
NEW=[];_n={}
def _id(tp,kind):
    k=tp+kind;_n[k]=_n.get(k,0)+1;return f"v5-{tp}-{'tf' if kind=='tf' else ''}{_n[k]:02d}"
_cl=[6000]
def run(code,inp='',t=3):
    try:r=subprocess.run([sys.executable,'-I','-c',code],input=inp,capture_output=True,text=True,timeout=t)
    except subprocess.TimeoutExpired:return 'TIMEOUT',''
    return r.stdout.strip(),(r.stderr.strip().splitlines() or [''])[-1]
def M(tp,tag,lv,stem,right,rw,ws,why,code=None,neg=False,co=False,db=None,mono=False,src='v5',**k):
    i=_id(tp,'mc');rnd=random.Random(i+'k');assert len(ws)==3,i
    o=[(right,1,('Chọn câu này (đúng yêu cầu hỏi): ' if neg else 'Đúng: ')+rw)]+[(t,0,('Không chọn: ' if neg else 'Sai: ')+w) for t,w in ws]
    # xoay vòng vị trí đáp án cho đều
    rest=o[1:];rnd.shuffle(rest);p=(len(NEW)*7+3)%4 if False else rnd.randrange(4)
    rest.insert(p,o[0]);assert len({x[0] for x in rest})==4,i
    _cl[0]+=1
    q=dict(id=i,topic=tp,level=lv,tags=[tag],type='mcq',stem=stem,options=[x[0] for x in rest],key=p,optWhy=[x[2] for x in rest],why=why,src=src,mono=mono,v2=True,cl=_cl[0])
    if code:q['code']=code.strip('\n')
    if co:q['codeOpts']=True
    if db:q['db']=db
    q.update(k);NEW.append(q);return q
def T(tp,tag,lv,stem,items,code=None,db=None,why='',src='v5'):
    i=_id(tp,'tf');assert len(items)==4,i;_cl[0]+=1
    q=dict(id=i,topic=tp,level=lv,tags=[tag],type='tf',stem=stem,items=[dict(t=t,v=bool(v),why=w) for t,v,w in items],why=why,src=src,v2=True,optWhy=[],cl=_cl[0])
    if code:q['code']=code.strip('\n')
    if db:q['db']=db
    NEW.append(q);return q

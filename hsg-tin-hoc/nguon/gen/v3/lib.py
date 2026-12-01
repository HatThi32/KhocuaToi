# -*- coding: utf-8 -*-
import json,random,re,subprocess,sys,os,hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
BANK=json.load(open(os.path.join(HERE,'..','..','bank.json'),encoding='utf-8'))
OLD=[q for q in BANK['q'] if not str(q['id']).startswith('v3-')]
OUT=[]
_cl=[5000]
def newcl():
    _cl[0]+=1; return _cl[0]
def norm(s): return re.sub(r'\W+','',s.lower())
OLDSTEM={norm(q['stem']+(q.get('code') or '')) for q in OLD}
def runpy(code,timeout=3):
    try:
        r=subprocess.run([sys.executable,'-I','-c',code],capture_output=True,text=True,timeout=timeout)
    except subprocess.TimeoutExpired: return None
    if r.returncode!=0: return None
    return r.stdout.strip().replace('\n',' ; ')
def mk(id,topic,level,tags,stem,right,wrongs,why,rightwhy,rnd,code=None,mono=False,src='v3',cl=None,codeOpts=False):
    """wrongs = [(text,why)]*3 ; đáp án đúng đặt vị trí ngẫu nhiên có hạt giống"""
    assert len(wrongs)==3,id
    opts=[(right,True,'Đúng: '+rightwhy)]+[(t,False,'Sai: '+w) for t,w in wrongs]
    texts=[o[0] for o in opts]; assert len(set(texts))==4,(id,texts)
    rnd.shuffle(opts)
    key=[i for i,o in enumerate(opts) if o[1]][0]
    q=dict(id=id,topic=topic,level=level,tags=tags,type='mcq',stem=stem,options=[o[0] for o in opts],key=key,
           optWhy=[o[2] for o in opts],why=why,src=src,mono=mono,v2=True,cl=cl or newcl())
    if code: q['code']=code
    if codeOpts: q['codeOpts']=True
    return q
def tfq(id,topic,level,tags,stem,items,cl=None,why='',code=None):
    q=dict(id=id,topic=topic,level=level,tags=tags,type='tf',stem=stem,items=[dict(t=t,v=v,why=w) for t,v,w in items],why=why,src='v3',v2=True,cl=cl or newcl())
    if code: q['code']=code
    return q

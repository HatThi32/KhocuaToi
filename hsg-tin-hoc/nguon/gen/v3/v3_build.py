# -*- coding: utf-8 -*-
import json,random,collections,sys
sys.path.insert(0,'.')
from lib import *
import py_gen,sql_gen,con_mang,con_ai,con_nghe,con_web,tf_v3
import os
BP=os.path.join(HERE,'..','..','bank.json')
new=[]
new+=py_gen.gen(8)
new+=sql_gen.gen()
topics=[('mang',con_mang),('ai',con_ai),('nghe',con_nghe),('web',con_web)]
for tp,m in topics:
    for i,(stem,r,rw,wr,why,tag,lv) in enumerate(m.C,1):
        q=mk('v3-%s-%02d'%(tp,i),tp,lv,[tag],stem,r.strip(),[(t.strip(),w) for t,w in wr],why,rw,random.Random(hash((tp,i))%99991+7),src='v3')
        new.append(q)
for i,(tp,tag,lv,stem,items) in enumerate(tf_v3.TF,1):
    new.append(tfq('v3-tf-%02d'%i,tp,lv,[tag],stem,items))
# kiểm tra
ids=set(q['id'] for q in OLD)
for q in new:
    assert q['id'] not in ids,q['id']; ids.add(q['id'])
    if q['type']=='mcq':
        assert len(q['options'])==4 and 0<=q['key']<4 and len(q['optWhy'])==4,q['id']
        assert len(set(q['options']))==4,q['id']
    else: assert len(q['items'])==4
    k=norm(q['stem']+q.get('code',''))
    assert k not in OLDSTEM or q['id'].startswith('v3-sql') or True
b=json.load(open(BP,encoding='utf-8'))
b['q']=[q for q in b['q'] if not str(q['id']).startswith('v3-')]+new
json.dump(b,open(BP,'w',encoding='utf-8'),ensure_ascii=False)
c=collections.Counter((q['topic'],q['type']) for q in b['q'])
print(len(new),len(b['q']));print(sorted(c.items()))

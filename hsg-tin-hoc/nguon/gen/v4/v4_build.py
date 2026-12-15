# -*- coding: utf-8 -*-
# Câu hỏi KHÓ (v4): mọi đáp án lấy bằng cách chạy thật (Python/sqlite/ipaddress). Chạy: cd gen/v4 && python3 v4_build.py && cd ../.. && python3 build.py
import sys,os,json,collections
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import py4,misc4
sys.path.insert(0,os.path.join(HERE,'..','v3'))
from lib import mk,runpy,norm,random,OLD
import sql4
BP=os.path.join(HERE,'..','..','bank.json')
new=[]
S=py4.S
for i,(id_,tag,stem,code,muts,why) in enumerate(py4.P,1):
    o=runpy(code)
    assert o,id_
    wr=[];seen={o}
    for m,w in muts:
        mo=runpy(m)
        if mo is None or mo=='' or mo in seen: continue
        seen.add(mo);wr.append((mo,'Kết quả này chỉ xuất hiện nếu '+w+'; chương trình đã cho (chạy thật) không in ra kết quả này.'))
    assert len(wr)>=3,id_
    new.append(mk('v4-py-%s'%id_,'python',3,[tag],stem,o,wr[:3],why+' Kết quả chạy thật: '+o,'chạy thật chương trình cho đúng kết quả này.',random.Random(i*17+1),code=code,mono=True,src='v4'))
new+=sql4.gen()
new+=misc4.gen()
b=json.load(open(BP,encoding='utf-8'))
rest=[q for q in b['q'] if not str(q['id']).startswith('v4-')]
ids={q['id'] for q in rest}
stems={norm(q['stem']+(q.get('code') or '')) for q in rest}
keep=[]
for q in new:
    assert q['id'] not in ids,q['id']; ids.add(q['id'])
    k=norm(q['stem']+(q.get('code') or ''))
    if k in stems: print('BỎ (trùng đề):',q['id'],q['stem'][:70]); continue
    stems.add(k); keep.append(q)
new=keep
for q in new:
    if q['type']=='mcq':
        assert len(q['options'])==4 and 0<=q['key']<4 and len(set(q['options']))==4,q['id']
    else: assert len(q['items'])==4
b['q']=rest+new
json.dump(b,open(BP,'w',encoding='utf-8'),ensure_ascii=False)
print(len(new),len(b['q']));print(sorted(collections.Counter((q['topic'],q['type']) for q in new).items()))

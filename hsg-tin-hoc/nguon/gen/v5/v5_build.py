# -*- coding: utf-8 -*-
"""Rà soát + thêm câu hỏi v5. Chạy: cd gen/v5 && python3 v5_build.py && node check_css.js && cd ../.. && python3 build.py"""
import json,os,re,collections as C
H=os.path.dirname(os.path.abspath(__file__));BP=os.path.join(H,'..','..','bank.json')
import fix5,py5,sql5,web5,soc5
from lib5 import NEW
b=json.load(open(BP,encoding='utf-8'));b['q']=[q for q in b['q'] if not q['id'].startswith('v5-')]
print('sửa',len(fix5.apply(b)),'câu cũ')
norm=lambda s:re.sub(r'\W+',' ',str(s).lower()).strip()
old={norm(q['stem']+(q.get('code') or '')) for q in b['q']};OW=[(q['id'],set(norm(q['stem']+' '+str(q.get('options') or [i['t'] for i in q['items']] if q['type']!='open' else '')).split()),q['type']) for q in b['q']]
for q in NEW:
    assert norm(q['stem']+(q.get('code') or '')) not in old or q['type']=='mcq' and q.get('codeOpts'),q['id']
    w=set(norm(q['stem']+' '+str(q.get('options') or [i['t'] for i in q['items']])).split())
    for i,x,t in OW:
        s=len(w&x)/len(w|x)
        if s>.55:print('  gần giống',q['id'],i,round(s,2))
b['dbs'].update(sql5.DBS);b['q']+=NEW
json.dump(b,open(BP,'w',encoding='utf-8'),ensure_ascii=False)
json.dump(web5.CHK,open('/tmp/css_chk.json','w'),ensure_ascii=False)
print('thêm',len(NEW),'tổng',len(b['q']));print(sorted(C.Counter((q['topic'],q['type']) for q in NEW).items()))
m=[q for q in NEW if q['type']=='mcq'];print('vị trí đáp án',C.Counter(q['key'] for q in m),'đáp án dài nhất',sum(len(q['options'][q['key']])==max(map(len,q['options'])) for q in m),'/',len(m))
print('Đ/S',C.Counter(i['v'] for q in NEW if q['type']=='tf' for i in q['items']),C.Counter(sum(i['v'] for i in q['items']) for q in NEW if q['type']=='tf'),C.Counter(q['level'] for q in NEW))

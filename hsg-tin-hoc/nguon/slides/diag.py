import re,sys
for f in sys.argv[1:]:
    h=open(f,encoding='utf-8').read()
    parts=re.split(r'(?=<section class="s[ "])',h)[1:]
    print(f,len(parts))
    for i,p in enumerate(parts,1):
        t=re.search(r'<h1>(.*?)</h1>',p,re.S);t=re.sub('<[^>]+>','',t.group(1))[:55] if t else '?'
        print(i,'R' if 'class="res"' in p else '-',t)

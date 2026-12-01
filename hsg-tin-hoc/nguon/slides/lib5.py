# -*- coding: utf-8 -*-
# Thư viện cho kiểu bài giảng MỚI: giảng giải đầy đủ, từng bước, có bảng theo dõi.
exec(open('lib3.py',encoding='utf-8').read())
def P(*t,fs=None):
    st=' style="margin:0 0 8px%s"'%(';font-size:calc(%dpx*var(--z,1))'%fs if fs else '')
    return ''.join('<p%s>%s</p>'%(st,x) for x in t)
def STEPS(items,gap=6):
    return '<ol style="gap:%dpx">%s</ol>'%(gap,''.join('<li>%s</li>'%i for i in items))
def MEM(pairs,h=150,fs=26):
    """Hộp nhớ: pairs=[(tên,giá trị)] — minh hoạ biến như chiếc hộp có nhãn."""
    n=len(pairs);w=520;bw=min(150,(w-20)//n-14);x0=(w-(bw*n+14*(n-1)))//2;out=''
    for i,(nm,v) in enumerate(pairs):
        x=x0+i*(bw+14)
        out+='<text x="%d" y="30" text-anchor="middle" font-size="%d" font-weight="800" fill="#D84315" font-family="sans-serif">%s</text><rect x="%d" y="44" width="%d" height="%d" rx="10" fill="#FFF8E1" stroke="#0B2545" stroke-width="4"/><text x="%d" y="%d" text-anchor="middle" font-size="%d" font-weight="800" fill="#0B2545" font-family="monospace">%s</text>'%(x+bw//2,fs,esc(nm),x,bw,h-60,x+bw//2,44+(h-60)//2+10,fs,esc(str(v)))
    return '<svg viewBox="0 0 %d %d" style="width:100%%">%s</svg>'%(w,h,out)
def SELF(c,tag,title,q,code,ans,fs=22):
    """Tự kiểm tra: đề bên trái, đáp án giải thích từng bước bên phải."""
    return S2(c,tag,title,card('Câu hỏi',P(q)+(CODE(code,fs) if code else '')),card('Đáp án và giải thích từng bước',ans))
def NUMLINE(lo,hi,marks,w=520,h=130):
    """Trục số, marks=[(giá_trị,nhãn,màu)]."""
    sx=lambda v:20+(v-lo)*(w-40)/(hi-lo);o='<line x1="20" y1="70" x2="%d" y2="70" stroke="#0B2545" stroke-width="4"/>'%(w-20)
    for v in range(lo,hi+1):
        o+='<line x1="%d" y1="62" x2="%d" y2="78" stroke="#0B2545" stroke-width="3"/><text x="%d" y="104" text-anchor="middle" font-size="22" font-weight="800" font-family="monospace" fill="#0B2545">%d</text>'%(sx(v),sx(v),sx(v),v)
    for v,l,col in marks:
        o+='<circle cx="%.1f" cy="70" r="9" fill="%s" stroke="#0B2545" stroke-width="2"/><text x="%.1f" y="42" text-anchor="middle" font-size="21" font-weight="800" font-family="sans-serif" fill="%s">%s</text>'%(sx(v),col,sx(v),col,esc(l))
    return '<svg viewBox="0 0 %d %d" style="width:100%%">%s</svg>'%(w,h,o)
def ERR(code):
    """Chạy đoạn lỗi, chỉ lấy dòng lỗi cuối (loại lỗi: thông điệp)."""
    o=RUN(code).strip().split('\n');return o[-1]

# ===== Slide lí thuyết ĐẦY ĐỦ (chuẩn mới): định nghĩa + giải thích chi tiết + công thức/quy tắc + ví dụ + cốt lõi =====
def LT(c,tag,title,dn,gt,ct=None,ctt='Công thức · Quy tắc',vd='',core=None,fs=21,dnt='Định nghĩa',corepos='right'):
    left=''
    if dn: left+=card(dnt,P(dn,fs=fs))
    if gt: left+=card('Giải thích chi tiết',P(*gt,fs=fs))
    right=''
    if ct: right+=card(ctt,ct)
    right+=vd
    if core:
        if corepos=='left': left+=KEY(core)
        else: right+=KEY(core)
    return S2(c,tag,title,left,right)

# ===== Slide LỆNH: cú pháp tô màu + thuộc tính giải thích + ví dụ (theo mẫu giáo viên) =====
import re as _re
def SX(s,kind='html'):
    """Tô màu cú pháp: thẻ (đỏ), thuộc tính (xanh lá), giá trị (xanh dương)."""
    out=''
    if kind=='html':
        pat=_re.compile(r'(</?)([A-Za-z0-9]+)|([A-Za-z-]+)(?=\s*=)|("[^"]*"|“[^”]*”)|([\s\S])')
        for m in pat.finditer(s):
            if m.group(2): out+=esc(m.group(1))+'<span class="sx-t">'+m.group(2)+'</span>'
            elif m.group(3): out+='<span class="sx-a">'+m.group(3)+'</span>'
            elif m.group(4): out+='<span class="sx-v">'+esc(m.group(4))+'</span>'
            else: out+=esc(m.group(5))
        return out
    # kind 'css'/'py'/'sql': dùng [t:..] [a:..] [v:..] thủ công
    s=esc(s)
    s=_re.sub(r'\[t:(.*?)\]',r'<span class="sx-t">\1</span>',s)
    s=_re.sub(r'\[a:(.*?)\]',r'<span class="sx-a">\1</span>',s)
    s=_re.sub(r'\[v:(.*?)\]',r'<span class="sx-v">\1</span>',s)
    return s
def CMD(c,tag,title,banner,syntax,attrs,code,view='',key='',kind='html',fs=21,note='',lab='Kết quả hiển thị'):
    """Slide một lệnh: banner · khung cú pháp · Thuộc tính (tên: ý nghĩa, ví dụ con) · Ví dụ + kết quả · Cần nhớ."""
    f='font-size:calc(%dpx*var(--z,1))'%fs
    li=''
    for a in attrs:
        nm,mean=a[0],a[1];subs=a[2] if len(a)>2 else []
        li+='<li style="%s"><b class="sx-a">%s</b>: %s'%(f,esc(nm) if nm.startswith('<') else nm,mean)
        if subs: li+='<ul class="sub">'+''.join('<li style="%s">%s</li>'%(f,x) for x in subs)+'</ul>'
        li+='</li>'
    left='<div class="cmdb">%s</div><div class="syn" style="font-size:calc(%dpx*var(--z,1))">%s</div>'%(banner,fs+5,SX(syntax,kind))
    left+='<div class="atl"><p class="atn" style="%s">Thuộc tính:</p><ul class="atu">%s</ul></div>'%(f,li)
    if note: left+=note
    right=card('Ví dụ',CODE(code,fs-1))
    if view: right+=RES(view,lab)
    if key: right+=KEY(key)
    return S2(c,tag,title,left,right)

def XMP(c,tag,title,blocks,warn=''):
    """Slide VÍ DỤ MINH HOẠ: 3 ví dụ (mã | kết quả cạnh nhau) + lỗi hay gặp, một cột đầy đủ chiều ngang."""
    out=''
    for i,(cap,code,view,lab) in enumerate(blocks):
        out+='<div class="xb"><div class="xc"><span class="xn">%d</span> %s</div><div class="xr"><div class="xl">%s</div><div class="xv">%s</div></div></div>'%(i+1,cap,CODE(code,15),(RES(view,lab) if view else ''))
    if warn: out+=WARN(warn)
    return '<section class="s %s"><div class="hd"><span class="k">%s</span><h1>%s</h1></div>\n<div class="bd g1"><div class="col">%s</div></div></section>'%(c,tag,title,out)
def with_ex(c,B,L,XM):
    """Chèn slide ví dụ sau mỗi slide Lệnh có trong XM (khớp theo tiêu đề)."""
    out=[]
    for s in L:
        out.append(s)
        m=_re.search(r'<h1>(.*?)</h1>',s)
        t=m.group(1) if m else ''
        key=t.replace('&lt;','<').replace('&gt;','>')
        if key in XM:
            x=XM[key];out.append(XMP(c,B+' · Ví dụ',t.replace('Lệnh:','Ví dụ minh hoạ:'),x['blocks'],x.get('warn','')))
    return out

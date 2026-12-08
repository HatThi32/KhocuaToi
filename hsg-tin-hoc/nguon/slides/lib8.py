# -*- coding: utf-8 -*-
# Slide "khái niệm → ví dụ → kết quả → rút ra" viết tay cho các bộ cũ.
exec(open('lib6.py',encoding='utf-8').read()) if 'BROWSER' not in globals() else None
import re as _r8
def _nl(s): return len(s.split('\n'))
def EXP(c,tag,title,claim,code,take,inp='',note=None,fs=None):
    """Ví dụ Python: kết quả lấy bằng cách CHẠY THẬT."""
    fs=fs or (20 if _nl(code)<=9 else 18)
    left=card('Khái niệm cần hiểu',P(claim))
    if note: left+=card('Đọc ví dụ',P(*note) if isinstance(note,list) else P(note))
    left+=KEY('<b>Từ ví dụ rút ra:</b> '+take)
    right=(card('Dữ liệu nhập',OUT(inp,22)) if inp else '')+CODE(code,fs)+RES(OUT(RUN(code,inp),22),'Kết quả khi chạy')
    return S2(c,tag,title,left,right)
def EXW(c,tag,title,claim,body,css='',take='',note=None,h=185):
    """Ví dụ HTML/CSS: kết quả dựng thật trong khung trình duyệt."""
    left=card('Khái niệm cần hiểu',P(claim))
    if note: left+=card('Đọc ví dụ',P(*note) if isinstance(note,list) else P(note))
    left+=KEY('<b>Từ ví dụ rút ra:</b> '+take)
    src=_r8.sub(r'data:image/svg\+xml,[^"]*','anh.png',DEMO(body,css))
    right=CODE(src,20 if _nl(src)<=8 else 18)+BROWSER(body,css,h=h,lab='Kết quả hiển thị')
    return S2(c,tag,title,left,right)
def EXS(c,tag,title,claim,sqlcode,res,take,note=None):
    """Ví dụ SQL: res là chuỗi bảng kết quả đã chạy thật."""
    left=card('Khái niệm cần hiểu',P(claim))
    if note: left+=card('Đọc ví dụ',P(*note) if isinstance(note,list) else P(note))
    left+=KEY('<b>Từ ví dụ rút ra:</b> '+take)
    return S2(c,tag,title,left,CODE(sqlcode,20)+RES(OUT(res,20),'Kết quả khi chạy'))
def after(S,title,*new):
    """Chèn các slide mới ngay sau slide có h1 chứa title."""
    for i,s in enumerate(S):
        m=_r8.search(r'<h1>(.*?)</h1>',s,_r8.S)
        if m and title in _r8.sub('<[^>]+>','',m.group(1)):
            S[i+1:i+1]=list(new);return
    print('KHÔNG TÌM THẤY slide:',title)

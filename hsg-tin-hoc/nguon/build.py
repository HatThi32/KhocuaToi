# -*- coding: utf-8 -*-
"""Ghép app_tpl.html + dữ liệu + mô-đun JS thành ../index.html (một tệp duy nhất).
Chạy:  python3 build.py            (từ thư mục nguon/)
Gắn máy chủ lưu kết quả: tạo tệp sync_url.txt chứa URL Apps Script (https://script.google.com/macros/s/.../exec)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(D, f)
R = lambda f: open(P(f), encoding='utf-8').read()
import sys; sys.path.insert(0, P('gen/v5')); import nhom  # gom câu cùng ý -> trường g
bank = json.dumps(nhom.ap(json.load(open(P('bank.json'), encoding='utf-8'))), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
les = json.dumps(json.load(open(P('lessons.json'), encoding='utf-8')), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
sync_url = R('sync_url.txt').strip() if os.path.exists(P('sync_url.txt')) else ''
extra = '\n'.join([R('deep.js'), R('units.js'), R('cases.js'), R('deepui.js'), R('learnui.js'), R('sync.js').replace('/*SYNCURL*/', sync_url)])
out = R('app_tpl.html').replace('/*DATA*/{}', bank).replace('/*LESSONS*/{}', les).replace('/*DEEP*/', extra)
# Hoãn chạy mã chính để trình duyệt vẽ màn hình chờ ngay (điện thoại yếu không bị đứng ở logo)
i = out.index('<script>\n'); j = out.rindex('</script>')
LOADER = ('<script>(function(){var go=function(){if(go.d)return;go.d=1;try{var s=document.createElement("script");s.text=document.getElementById("hsgmain").textContent;document.head.appendChild(s)}catch(e){var a=document.getElementById("app");if(a)a.innerHTML="<div style=\'padding:30px;font:16px system-ui\'>Lỗi khởi động: "+String(e&&e.message||e).replace(/</g,"&lt;")+"<br><br><button onclick=\'location.reload()\'>Tải lại</button></div>"}};'
  'window.addEventListener("error",function(ev){var a=document.getElementById("app");if(a&&a.textContent.indexOf("Đang tải")>=0)a.innerHTML="<div style=\'padding:30px;font:16px system-ui\'>Lỗi: "+String(ev.message).replace(/</g,"&lt;")+"<br><br><button onclick=\'location.reload()\'>Tải lại</button></div>"});'
  'if(window.requestAnimationFrame)requestAnimationFrame(function(){setTimeout(go,0)});setTimeout(go,300)})()</script>')
out = out[:i] + '<script type="text/plain" id="hsgmain">\n' + out[i+len('<script>\n'):j] + '</script>' + LOADER + out[j+len('</script>'):]
open(os.path.join(D, '..', 'index.html'), 'w', encoding='utf-8').write(out)
print('Đã tạo', os.path.normpath(os.path.join(D, '..', 'index.html')), len(out) // 1024, 'KB', '| máy chủ:', sync_url or '(chưa gắn)')

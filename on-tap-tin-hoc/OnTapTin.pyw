# -*- coding: utf-8 -*-
"""Mở app Ôn tập Tin học chạy ngầm (không có cửa sổ đen) rồi mở trình duyệt.

Bấm đúp tệp này, hoặc biểu tượng "Ôn tập Tin học" trên Desktop (tạo bằng "Tao loi tat Desktop.bat").
Nếu app đang chạy sẵn thì chỉ mở trình duyệt. Tắt app: vào trang Giáo viên, bấm "Tắt app".
"""
import os
import sys
import threading
import urllib.request
import webbrowser

PORT = 8000
BASE = os.path.dirname(os.path.abspath(__file__))
URL = f"http://localhost:{PORT}"


def message(text, title="Ôn tập Tin học"):
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, text, title, 0x40)
    except Exception:
        pass


def running():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/api/status", timeout=1.5) as r:
            return r.status == 200
    except Exception:
        return False


def main():
    os.chdir(BASE)
    sys.path.insert(0, BASE)
    # Chạy ngầm không có cửa sổ: ghi thông báo vào data/app.log để tiện kiểm tra khi có lỗi
    os.makedirs(os.path.join(BASE, "data"), exist_ok=True)
    try:
        log = open(os.path.join(BASE, "data", "app.log"), "w", encoding="utf-8", buffering=1)
    except OSError:   # tệp đang bị bản app cũ giữ
        log = open(os.path.join(BASE, "data", "app2.log"), "w", encoding="utf-8", buffering=1)
    sys.stdout = sys.stderr = log
    try:
        import app
        # đang chạy sẵn đúng bản này thì chỉ mở trình duyệt; bản cũ (vừa cập nhật mã) thì tự tắt để chạy bản mới
        if app.stop_outdated(PORT):
            webbrowser.open(URL)
            return
        from wsgiref.simple_server import make_server
        httpd = make_server("0.0.0.0", PORT, app.application,
                            server_class=app.ThreadingServer, handler_class=app.QuietHandler)
    except OSError:
        message(f"Không mở được app: cổng {PORT} đang bị chương trình khác dùng.\n"
                "Hãy tắt cửa sổ đen của app (nếu đang mở) rồi thử lại.")
        return
    except Exception as e:
        import traceback
        traceback.print_exc()
        message(f"App gặp lỗi khi khởi động:\n{e}\n\nChi tiết trong tệp data\\app.log")
        return
    print(f"Ôn tập Tin học đang chạy: {URL}  |  Học sinh cùng wifi: http://{app.lan_ip()}:{PORT}")
    threading.Timer(0.8, lambda: webbrowser.open(URL)).start()
    httpd.serve_forever()


main()

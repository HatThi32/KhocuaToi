# -*- coding: utf-8 -*-
"""Chạy app Ôn tập Tin học trên PythonAnywhere (bản trên mạng, học sinh vào từ bất kỳ đâu).

Trong tab Web của PythonAnywhere, mở "WSGI configuration file", xoá hết rồi dán 3 dòng
(thay TEN_TAI_KHOAN bằng tên tài khoản PythonAnywhere):

    import sys
    sys.path.insert(0, "/home/TEN_TAI_KHOAN/KhocuaToi/on-tap-tin-hoc")
    from pythonanywhere_wsgi import application

Xem hướng dẫn đầy đủ trong DUA_LEN_MANG.md.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

# Giờ Việt Nam cho bảng điểm, giờ mở/đóng bài (máy chủ PythonAnywhere dùng giờ UTC)
os.environ.setdefault("TZ", "Asia/Ho_Chi_Minh")
if hasattr(time, "tzset"):
    time.tzset()

os.environ.setdefault("ONLINE_MODE", "1")
# Dữ liệu (CSDL, hình trong đề, bài làm) để ngoài thư mục mã nguồn: "git pull" cập nhật mã không đụng tới
os.environ.setdefault("DATA_DIR", os.path.join(os.path.expanduser("~"), "ontap-data"))
# Ổ đĩa mạng của PythonAnywhere không hợp với chế độ WAL của SQLite
os.environ.setdefault("SQLITE_JOURNAL", "DELETE")

if HERE not in sys.path:
    sys.path.insert(0, HERE)
os.chdir(HERE)

from app import application  # noqa: E402,F401

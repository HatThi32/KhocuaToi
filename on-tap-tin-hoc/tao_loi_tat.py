# -*- coding: utf-8 -*-
"""Tạo biểu tượng "Ôn tập Tin học" trên Desktop: bấm đúp là mở app, không hiện cửa sổ đen.

Chạy:  python tao_loi_tat.py            (tạo lối tắt trên Desktop)
       python tao_loi_tat.py --startup  (thêm: tự mở app khi bật máy)
       python tao_loi_tat.py --no-startup (bỏ tự mở khi bật máy)
"""
import math
import os
import struct
import subprocess
import sys
import zlib

BASE = os.path.dirname(os.path.abspath(__file__))
NAME = "Ôn tập Tin học"


def make_icon(path, size=256):
    """Vẽ biểu tượng bánh xe vàng trên nền xanh đêm, lưu thành tệp .ico (PNG bên trong)."""
    cols = [(200, 16, 46), (29, 78, 137), (224, 122, 31), (15, 123, 108), (107, 45, 143), (181, 23, 158), (42, 111, 151), (209, 73, 91)]
    c, rows = size / 2, []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            # 4 mẫu con mỗi điểm ảnh cho viền mịn
            acc = [0, 0, 0, 0]
            for sy in (0.25, 0.75):
                for sx in (0.25, 0.75):
                    px, py = x + sx - c, y + sy - c
                    # nền vuông bo góc
                    q = max(abs(px) - size * 0.36, 0), max(abs(py) - size * 0.36, 0)
                    if math.hypot(*q) > size * 0.12:
                        continue
                    r = math.hypot(px, py)
                    if r < size * 0.10:
                        col = (247, 215, 116)
                    elif r < size * 0.34:
                        a = (math.atan2(py, px) + math.pi / 8) % (2 * math.pi)
                        col = cols[int(a / (math.pi / 4)) % 8]
                        if abs((a % (math.pi / 4)) - 0) < 0.03 * size / max(r, 1):
                            col = (255, 230, 150)
                    elif r < size * 0.40:
                        col = (232, 180, 60)
                    else:
                        t = (py + c) / size
                        col = (int(13 + 30 * t), int(19 + 10 * t), int(48 + 20 * t))
                    acc[0] += col[0]; acc[1] += col[1]; acc[2] += col[2]; acc[3] += 255
            row += bytes([acc[0] // 4, acc[1] // 4, acc[2] // 4, acc[3] // 4])
        rows.append(bytes(row))
    raw = b"".join(rows)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)) + \
        chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    ico = struct.pack("<HHH", 0, 1, 1) + struct.pack("<BBBBHHII", 0, 0, 0, 0, 1, 32, len(png), 22) + png
    with open(path, "wb") as f:
        f.write(ico)


def ps(cmd):
    return subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", cmd],
                          capture_output=True, text=True, encoding="utf-8")


def make_link(folder_expr, target, args, icon, workdir):
    q = lambda s: s.replace("'", "''")
    # WScript.Shell không lưu được tên có dấu tiếng Việt: lưu tên tạm không dấu rồi đổi tên
    cmd = (f"$ErrorActionPreference='Stop'; $d=[Environment]::GetFolderPath('{folder_expr}'); $tmp=Join-Path $d 'OnTapTinHoc_tmp.lnk'; $p=Join-Path $d '{q(NAME)}.lnk';"
           f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut($tmp);"
           f"$s.TargetPath='{q(target)}'; $s.Arguments='\"{q(args)}\"'; $s.WorkingDirectory='{q(workdir)}'; $s.IconLocation='{q(icon)},0';"
           f"$s.Description='On tap Tin hoc'; $s.Save();"
           f"if (Test-Path -LiteralPath $p) {{ Remove-Item -LiteralPath $p -Force }}; Rename-Item -LiteralPath $tmp -NewName '{q(NAME)}.lnk'; $p")
    r = ps(cmd)
    return r.returncode == 0 and not r.stderr.strip(), (r.stdout if r.returncode == 0 and not r.stderr.strip() else r.stderr).strip()


def main():
    pyw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
    if not os.path.isfile(pyw):
        print("Không tìm thấy pythonw.exe bên cạnh", sys.executable)
        return 1
    icon = os.path.join(BASE, "static", "app.ico")
    if not os.path.isfile(icon):
        make_icon(icon)
    launcher = os.path.join(BASE, "OnTapTin.pyw")
    ok, msg = make_link("Desktop", pyw, launcher, icon, BASE)
    print(("Đã tạo biểu tượng: " if ok else "Lỗi tạo lối tắt: ") + msg)
    if "--startup" in sys.argv:
        ok2, msg2 = make_link("Startup", pyw, launcher, icon, BASE)
        print(("Đã bật tự mở app khi khởi động Windows: " if ok2 else "Lỗi: ") + msg2)
    if "--no-startup" in sys.argv:
        r = ps(f"Remove-Item -LiteralPath (Join-Path ([Environment]::GetFolderPath('Startup')) '{NAME}.lnk') -ErrorAction SilentlyContinue; 'ok'")
        print("Đã bỏ tự mở app khi khởi động Windows.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

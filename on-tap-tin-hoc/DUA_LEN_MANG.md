# Đưa app Ôn tập Tin học lên mạng (PythonAnywhere, miễn phí)

Sau khi làm xong, học sinh vào bằng một link cố định dạng **https://TEN.pythonanywhere.com**
từ bất kỳ mạng nào (wifi nhà, 4G...). Máy tính của thầy/cô không cần bật.
Kết quả, bảng điểm, danh sách học sinh được lưu trên máy chủ, không bị mất khi tắt máy.

Chỉ làm một lần, khoảng 15 phút. Ở dưới, **TEN** là tên tài khoản thầy/cô chọn khi đăng ký.

## Bước 1. Tạo tài khoản

1. Vào https://www.pythonanywhere.com, bấm **Pricing & signup**.
2. Bấm **Create a Beginner account** (miễn phí).
3. Điền **Username** (đây chính là TEN, sẽ nằm trong link cho học sinh, ví dụ `tinhocthpt`),
   email, mật khẩu. Xác nhận email.

## Bước 2. Tải mã nguồn về máy chủ

1. Ở trang **Dashboard**, mục **Consoles**, bấm **Bash**. Một cửa sổ dòng lệnh màu đen hiện ra.
2. Dán lần lượt 2 dòng sau, mỗi dòng xong bấm Enter:

```
git clone https://github.com/HatThi32/KhocuaToi.git
mkdir -p ~/ontap-data
```

## Bước 3. (Nên làm) Chuyển dữ liệu đang có trên máy lên

Làm bước này nếu muốn giữ ngân hàng câu hỏi đã sửa, bộ đề, danh sách học sinh, mật khẩu giáo viên.

1. Trên máy tính, mở app như mọi khi, vào trang Giáo viên, bấm **Tắt app**.
2. Trên PythonAnywhere, bấm tab **Files** (góc trên bên phải), mở thư mục **ontap-data**.
3. Bấm **Upload a file**, chọn tệp `D:\Download\SKKN\OnTapTin\data\app.db`.
4. Nếu có đề nhập từ file Word có hình: trên máy, bấm chuột phải thư mục `data\uploads`,
   chọn **Send to → Compressed (zipped) folder**, rồi tải tệp `uploads.zip` vào **ontap-data**.
   Sau đó trong cửa sổ Bash gõ: `cd ~/ontap-data && unzip uploads.zip`

Bỏ qua bước này thì app trên mạng bắt đầu từ ngân hàng câu hỏi mặc định.

## Bước 4. Tạo trang web

1. Bấm tab **Web**, bấm **Add a new web app**, bấm **Next**.
2. Chọn **Manual configuration** (không chọn Flask hay Django).
3. Chọn phiên bản Python mới nhất trong danh sách, bấm **Next**.
4. Trong trang Web vừa tạo, mục **Code**, bấm vào đường dẫn cạnh chữ
   **WSGI configuration file** (dạng `/var/www/ten_pythonanywhere_com_wsgi.py`).
5. Xoá **hết** nội dung trong tệp, dán 3 dòng sau, **thay TEN bằng tên tài khoản**, bấm **Save**:

```
import sys
sys.path.insert(0, "/home/TEN/KhocuaToi/on-tap-tin-hoc")
from pythonanywhere_wsgi import application
```

6. Quay lại tab **Web**. Mục **Security**, bật **Force HTTPS**.
7. Bấm nút xanh **Reload** ở đầu trang.

## Bước 5. Mở thử và đặt mật khẩu

1. Mở **https://TEN.pythonanywhere.com**.
2. Vào trang Giáo viên. Nếu đã chuyển dữ liệu ở Bước 3 thì đăng nhập bằng mật khẩu cũ.
   Nếu chưa, **đặt mật khẩu giáo viên ngay**, vì trang đã có trên mạng.
3. Gửi link này cho học sinh. Giao bài, mã bài, bảng điểm dùng như trên máy.

## Việc cần nhớ

- **Gia hạn mỗi tháng:** gói miễn phí tự tạm dừng trang web sau 1 tháng nếu không gia hạn.
  PythonAnywhere gửi email nhắc trước. Vào tab **Web**, bấm **Run until 1 month from today**.
  Dữ liệu không mất khi tạm dừng.
- **Cập nhật bản mới:** khi app có bản mới trên GitHub, mở **Bash**, gõ
  `cd ~/KhocuaToi && git pull`, rồi vào tab **Web** bấm **Reload**.
- **Bản trên mạng và bản trên máy là hai nơi riêng.** Từ khi dùng bản trên mạng, nên giao bài và xem điểm ở đó.
- **Sao lưu:** thỉnh thoảng vào **Files → ontap-data**, tải `app.db` về máy.
- **Gói miễn phí xử lý từng yêu cầu một.** Một lớp 40 đến 45 học sinh làm bài cùng lúc vẫn chạy tốt.
  Trong giờ thi, tránh dùng các việc nặng như soạn câu hỏi bằng AI hay nhập đề Word dài,
  vì lúc đó học sinh phải chờ. Trò chơi "Mở phòng học" với cả lớp có thể hơi chậm hơn ở trên máy.
- **Tính năng AI (Gemini):** gói miễn phí chỉ cho máy chủ kết nối một số trang. Nếu AI báo lỗi kết nối
  thì do giới hạn này; phần làm bài và chấm điểm không bị ảnh hưởng.
- Nút **Tắt app** không dùng trên bản trên mạng (trang luôn chạy).

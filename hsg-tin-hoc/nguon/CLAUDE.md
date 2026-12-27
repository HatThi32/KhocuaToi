# Dự án: Luyện HSG Tin học (THPT, SGK Kết nối tri thức)

Ứng dụng web một tệp (`../index.html`) cho đội tuyển HSG Tin: đề thi thử, ôn theo chủ đề, sổ lỗi, ngân hàng 722 câu (giải thích từng phương án, trace, res do gen/explain.py sinh bằng cách chạy thật) (gồm 81 câu khó sinh bằng gen/hard_sql.py, gen/hard_sql2.py (điền câu lệnh, ý nghĩa câu lệnh dài, ghép yêu cầu–truy vấn, sắp xếp mệnh đề, sửa lỗi), gen/hard_other.py: đáp án đều lấy từ chạy thật), 29 bài học kèm bộ slide, tài khoản học sinh và trang thống kê giáo viên.
Chủ dự án là giáo viên Tin học (Việt Nam): **mọi nội dung và giao diện bằng tiếng Việt**, ngôn ngữ học thuật kiểu SGK.

## Cấu trúc
- `app_tpl.html`: khung app (CSS, bộ chấm, đề thi thử, luyện tập, sổ lỗi). Có 3 chỗ giữ chỗ: `/*DATA*/{}`, `/*LESSONS*/{}`, `/*DEEP*/`.
- `bank.json`: ngân hàng câu hỏi. `lessons.json`: bài ôn theo dạng lỗi. `deep.js`, `units.js`: nội dung 29 bài học (`UNITS`, `UFIGS`).
- `deepui.js`: giao diện bài học. `learnui.js`: mục "Học theo chủ đề", bảng `DECK` (liên kết tới slide `../bai/*.html`) và `CANVA`.
- `sync.js`: đăng nhập, đồng bộ kết quả, trang giáo viên (chỉ hoạt động khi có `sync_url.txt`). Máy chủ: `may-chu/Code.gs` (Google Apps Script), hướng dẫn cài trong `may-chu/HUONG_DAN.md`.
- `slides/`: các bộ slide: mỗi bộ là một `d_*.py` dùng thư viện `lib2.py`, `lib3.py` (chạy mã Python thật), `lib4.py` (chạy SQL thật bằng sqlite3). Kết quả: `../bai/*.html`.
- `tests/`: kiểm thử Playwright (`node tests/t6.js` duyệt cả 29 bài; `tsync.js` thử đăng nhập/đồng bộ với máy chủ giả).
- `gen/`: các script sinh nội dung ban đầu (lịch sử; đường dẫn tuyệt đối cũ, thường không cần chạy lại).

## Lệnh thường dùng (chạy trong `nguon/`)
- Dựng app: `python3 build.py` → ghi `../index.html`. Gắn máy chủ: đặt URL vào `sync_url.txt` rồi dựng lại.
- Dựng slide: `sh slides/build_slides.sh` hoặc `sh slides/build_slides.sh d_c4.py`; kiểm tra tràn chữ: `cd slides && node shot2.js c4.html c4`.
- Kiểm thử: `npm i playwright` (nếu chưa có) rồi `node tests/t6.js` (kết quả đúng: `units 29`, `errs []`).
- Kiểm cú pháp JS sau khi dựng: tách thẻ `<script>` của `index.html` rồi `node --check`.

## Quy ước bắt buộc
- Không dùng `alert/confirm/prompt`; đưa dữ liệu vào DOM bằng `textContent` (hàm `h()`), không nối chuỗi HTML từ dữ liệu người dùng.
- Mọi chỗ trong slide có kết quả Python/SQL phải lấy bằng cách **chạy thật** (`RUN`, `SQL1`, `SQLRUN`), không tự gõ.
- Slide 1280×720, chữ ≥ 18px, tiêu đề IN HOA, ý chính **đậm đỏ**, mã trong khung tối kèm kết quả, không để slide thưa; mỗi bài ≥ 20 slide (hiện 25–34).
- Sau khi sửa slide hoặc app: dựng lại, chạy `t6.js`, rồi commit cả `index.html` và `bai/*.html`.
- Trang giáo viên và máy chủ: mật khẩu GV và mã đội tuyển nằm trong Script properties của Apps Script, **không** đưa vào repo.

## Triển khai
GitHub Pages: `https://hatthi32.github.io/KhocuaToi/hsg-tin-hoc/`. Bản trên claude.ai (artifact) chỉ là `index.html` một tệp; slide ở Pages.

## CHUẨN BÀI GIẢNG MỚI (đang viết lại từng đợt; Python 1A/1B/1C là bản mẫu)
Phản hồi của giáo viên: slide cũ quá ngắn, học sinh không tự học được. Mọi bài phải **dạy đủ những gì đề và câu hỏi hỏi**.
- Dùng `slides/lib5.py` (P, STEPS, MEM, SELF, NUMLINE, ERR) + `lib3/lib2`. Xem `slides/d_p1a.py`, `d_p1b.py`, `d_p1c.py`.
- Mỗi khái niệm: (1) vì sao cần/ví dụ đời thường → (2) giải thích bằng lời, từng bước → (3) bảng theo dõi hoặc sơ đồ → (4) ví dụ chạy thật → (5) lỗi thường gặp → (6) câu tự kiểm tra có đáp án giải thích từng bước.
- **Phủ nội dung**: trước khi viết bài, liệt kê câu hỏi trong `bank.json` thuộc bài đó (theo `topic`, `tags`, từ khoá) và bảo đảm mỗi khái niệm các câu đó kiểm tra đều có slide dạy (kể cả mục NÂNG CAO kiểu HSG: số âm với // và %, round chẵn, ** phải sang trái, đoản mạch...).
- Mỗi bài có thể gồm nhiều bộ (1A, 1B, 1C...), mỗi bộ 30–45 slide; nối vào `DECK` trong `learnui.js`.
- Làm theo từng đợt nhỏ, gửi giáo viên duyệt trước khi sang bài kế tiếp.

- Lớp 12 KHÔNG học JavaScript: bank không có câu JS, không có bài w6b. Không thêm lại.
- Giải thích từng phương án viết tay: gen/oh_*.py (dict id -> 4 lí do) + gen/apply_oh.py oh_web1 oh_web2 ... (chạy lại được); gen/expl_web_auto.py tự sinh cho selector/độ đặc hiệu/hộp.

- Python "Giải từng bước": gen/walk.py (chạy thật + diễn giải), walk_apply.py, walk_hand.py (demo/ghi chú tay) -> field walk.sections trong bank; UI walkBlock + PYHOW trong app_tpl.html; test tests/t10.js. Điều kiện có gọi hàm không được eval (tránh tác dụng phụ).

## CHUẨN SLIDE LÍ THUYẾT DÀY (LT) và bảng màu riêng (12/2026)
- Giáo viên yêu cầu: mỗi slide dày nội dung (định nghĩa, giải thích chi tiết, công thức/quy tắc, ví dụ, khung CỐT LÕI), viết theo ngôn ngữ khoa học giáo dục, KHÔNG cụt ngủn; KHÔNG vẽ hình trang trí/hoạt hình, chỉ vẽ sơ đồ khi cần giải thích mô hình khó. Đã thử Canva (tự chèn hình hoạt hình, rút gọn chữ, ~5 phút/bài): bỏ, giữ bài giảng trong app.
- Hàm `LT(c,tag,title,dn,gt,ct,ctt,vd,core,fs,dnt,corepos)` trong `slides/lib5.py`; mẫu: `d_w4.py`, `d_w3a.py`. Slide dày: fs=21; nếu cột phải cao hơn thì `corepos='left'`.
- Mỗi bộ slide có bảng màu riêng `.q_<mã bài>` trong `slides/head.html` (khối /*PALETTE*/); biến `c='q_<mã>'` ở đầu mỗi `d_*.py`.
- Đã viết lại theo LT: w4 (CSS 4), w3a (CSS 3A). Còn lại làm theo đợt, mỗi đợt gửi giáo viên duyệt.

## Cập nhật ngân hàng v3 (đề luyện)
- `gen/v3/`: py_gen.py (mẫu Python chạy thật + biến thể sai làm đáp án nhiễu), sql_gen.py (sqlite), con_*.py (lý thuyết Mạng/AI/Nghề/Web), tf_v3.py (đúng/sai), `v3_build.py` gộp idempotent vào bank.json (id `v3-`). Chạy: `cd gen/v3 && python3 v3_build.py && cd ../.. && python3 build.py`.
- Luyện tập/quiz bài học: đáp án + giải thích hiện NGAY sau khi chọn (renderQ `instant:true`).
- buildExam chặn trùng: hai đề bất kỳ không chung quá 2 câu (PREV/OV/blocked); kiểm tra bằng `tests/tbank.js`.
- Canva: pipeline HTML-import (build.js → canva-src → import-design-from-url) vẫn đang dùng; xóa `hsg-tin-hoc/canva-src` khi xong.

## Thống kê & sổ lỗi (v4)
- Lịch sử theo TỪNG CÂU: `STAT.qh[id]=[lượt,lượt đúng,6 kết quả gần nhất '1'/'0',ngày (dnum),đáp án sai gần nhất]`, `STAT.day['yyyy-mm-dd']=[lượt,đúng]`. `STAT.wrong` luôn suy ra từ qh (`inBook`): câu ra khỏi sổ khi đúng 2 lần liên tiếp. `migrate()` đổi dữ liệu cũ (chỉ giữ được danh sách câu sai, số lượt cũ vào `STAT.legacy`).
- Mọi tỉ lệ tính theo số câu khác nhau, kết quả mới nhất mỗi câu (`tally`, `SK()` có cache, xoá cache trong `save()`). Đúng/Sai chỉ tính đúng khi đủ các ý; câu bỏ trống khi thi không ghi vào qh. `STAT.topic/tag/hh` vẫn là số lượt (dùng cho tiến bộ sau khi học).
- `syState()` cắt bớt để ô Google Sheets < 50.000 ký tự (bỏ chi tiết đề cũ, rồi câu đã vững lâu nhất). Test: `tests/t14.js`. (t12, tsync cũ đã lỗi thời do hộp giới thiệu thi thử.)

## Giảng chi tiết từng trường hợp (cases)
- `nguon/gen/cases/{lib,c_web,c_py,c_py2,c_rest}.py`: mỗi phần của bài học có danh sách "trường hợp" (tiêu đề, giải thích, mã/HTML/SQL, giải thích từng bước, vì sao, lỗi hay gặp). Kết quả Python chạy thật, SQL chạy sqlite thật. Dựng: `cd gen/cases && python3 build_cases.py` (ghi `nguon/cases.js`) rồi `python3 build.py`. Khoá `unit:chỉ số phần`. Hiển thị trong `learnui.js` (trước "Bài tập nhanh"). Kiểm thử: `tests/t15.js` (chạy lâu, ~15 phút).

## Slide "Giảng chi tiết" (cs-*)
`slides/gen_cs.py [unit…]` sinh `bai/cs-<unit>.html` từ `cases.js` + `units.js` (mỗi trường hợp = vài slide: tình huống, code/kết quả, giải thích từng bước, cần nhớ, lỗi thường gặp). Kiểm tra tràn: `node shot2.js ../../bai/cs-X.html csX`. Canva: `node build.js cs-X` (tiêu đề đã escape `<`), đẩy `canva-src/`, import; link lưu trong `CV` (khóa `cs-<unit>`) và `/home/claude/canva/links.txt`. Sau khi sửa cases: build_cases → build.py → gen_cs → build Canva.

## Slide cũ viết lại
Các d_*.py (trừ cs-*) có khối cuối dùng slides/lib8.py (EXP/EXW/EXQ/after) chèn slide "Ví dụ" có kết quả chạy thật sau slide khái niệm.

## Câu hỏi khó v4 (id `v4-`, src `v4`, level 3)
`gen/v4/`: py4.py (28 câu theo dõi mã Python: tham số mặc định, closure, tham chiếu danh sách, đệ quy, for-else, try/finally, độ phức tạp… đáp án và đáp án nhiễu lấy bằng chạy thật mã đột biến), sql4.py (truy vấn tương quan, NOT EXISTS, LEFT JOIN + COUNT, CASE trong SUM… chạy sqlite thật), misc4.py (Mạng: mạng con/broadcast/số máy bằng `ipaddress`; AI: F1, k-NN, k-means, dữ liệu lệch; Web: độ ưu tiên CSS, box-model; Đúng/Sai chấm bằng `eval`). `v4_build.py` gộp idempotent vào bank.json (bỏ câu trùng đề cũ). Chạy: `cd gen/v4 && python3 v4_build.py && cd ../.. && python3 build.py`. Test: `tests/t18.js`.

## Rà soát + câu hỏi v5 (12/2026)
- `gen/v5/fix5.py`: sửa câu cũ (sai dữ kiện, thiếu ngữ cảnh, nhiễu ngây ngô, lời giải trống); chạy lại được nhiều lần.
- `gen/v5/{py5,sql5,web5,soc5}.py`: 124 câu mới (id `v5-…`) bám các dạng của đề Đà Nẵng 2026; Python/SQL được chạy thật khi dựng, CSS kiểm bằng `check_css.js`.
- Chạy: `cd gen/v5 && python3 v5_build.py && NODE_PATH=$(npm root -g) node check_css.js && cd ../.. && python3 build.py`.
- Chọn đề: `stP()` trong app_tpl.html giữ khoảng 4 câu "in ra kết quả" + 5 câu dạng khác trong 9 câu Python. Kiểm bằng `tests/t26_de.js`.

## Không lặp câu trong đề thi thử
- `STAT.xs`: chuỗi mã 4 kí tự của các câu đã HIỆN RA trong đề (cũ → mới), không giới hạn số đề, giữ lại cả khi "Xoá số liệu"; thay cho seen/exSave/xseen cũ (`xsInit` tự chuyển).
- `gen/v5/nhom.py` gán trường `g` (nhóm câu CÙNG Ý) khi build: một đề không có hai câu cùng `g`; đề sau ưu tiên ý chưa gặp. Thêm câu mới thì chạy `python3 gen/v5/nhom.py` để xem nhóm.
- Nhiều thiết bị: Code.gs lệnh `xs` và `save` gộp danh sách (cần triển khai lại Apps Script).
- Kiểm: `tests/t27_khonglap.js`, `tests/t28_haimay.js`.

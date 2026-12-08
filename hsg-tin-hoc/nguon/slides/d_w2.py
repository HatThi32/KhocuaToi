# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w2';B='WEB 2'
FC='form{font-family:sans-serif}label{display:inline-block;min-width:70px}input,select,textarea{margin:3px}'
S=[]
S.append(TITLE('TIN HỌC · WEB 2','BIỂU MẪU TRONG HTML','form, action, method GET/POST, input và các kiểu, label for, name – id – value, radio và checkbox, select, textarea, required – readonly – disabled.',['form','input','label','radio','select']))
S.append(goals(c,B,['Viết biểu mẫu với <b>form, action, method</b>; phân biệt <b>GET và POST</b>.','Dùng các kiểu <b>input</b>: text, password, email, number, radio, checkbox, submit…','Hiểu <b>label for</b> liên kết với <b>id</b>; vai trò của <b>name</b>.','Dùng <b>select, option, textarea</b>.','Phân biệt <b>required, readonly, disabled</b>.'],['form, GET/POST','input','label, name, id','radio, checkbox, select','Thuộc tính trạng thái']))
S.append(LT(c,B+' · 1','Biểu mẫu là gì?',
 '<b>Biểu mẫu</b> (form) là thành phần cho phép người dùng <b>nhập dữ liệu</b> và <b>gửi</b> về máy chủ để xử lí: đăng nhập, đăng kí, tìm kiếm, khảo sát.',
 ['Thẻ <b>&lt;form&gt;</b> bao quanh các điều khiển nhập liệu. Hai thuộc tính quan trọng: <b>action</b> là địa chỉ tệp hoặc chương trình trên máy chủ sẽ nhận dữ liệu, <b>method</b> là phương thức gửi (<code>get</code> hoặc <code>post</code>).',
  'Khi người dùng bấm nút <code>submit</code>, trình duyệt thu thập giá trị các điều khiển có thuộc tính <b>name</b> rồi gửi tới địa chỉ trong action. Biểu mẫu chỉ là phần giao diện; việc xử lí dữ liệu do chương trình phía máy chủ đảm nhiệm.'],
 None,'',
 CODE('<form action="/dangnhap" method="post">\n  <input type="text" name="ten">\n  <input type="submit" value="Gửi">\n</form>',19),
 '<b>form</b> có <b>action</b> (nơi gửi) và <b>method</b> (cách gửi); chỉ ô có <b>name</b> mới được gửi.',fs=20))
S.append(TB(c,B+' · 1','GET và POST',['Tiêu chí','GET','POST'],[['Dữ liệu gửi','<b>nối vào URL</b> (?ten=An&amp;lop=12)','nằm trong <b>thân yêu cầu</b>, <b>không hiện trên URL</b>'],['Độ dài','bị giới hạn','lớn hơn'],['Bảo mật','hiện trên URL, lưu lịch sử','kín hơn (vẫn cần HTTPS)'],['Dùng cho','tìm kiếm, <b>lấy</b> dữ liệu','đăng nhập, đăng kí, <b>gửi</b> dữ liệu'],['Có thể đánh dấu trang','có','không']],note=KEY('Phương thức <b>không đưa dữ liệu lên thanh địa chỉ</b> là <b>POST</b>. Mật khẩu không nên gửi bằng GET.')))
S.append(LT(c,B+' · 2','Thẻ input và thuộc tính type',
 '<b>&lt;input&gt;</b> là thẻ rỗng tạo điều khiển nhập liệu; thuộc tính <b>type</b> quyết định <b>dạng ô nhập</b>.',
 ['<code>text</code> nhập chữ một dòng; <code>password</code> che kí tự; <code>email</code> kiểm tra có dấu @; <code>number</code> chỉ nhận số và có <code>min</code>, <code>max</code>; <code>date</code> chọn ngày; <code>submit</code> là nút gửi biểu mẫu.',
  'Việc kiểm tra bằng type chỉ giúp thân thiện với người dùng; dữ liệu vẫn phải được <b>kiểm tra lại ở máy chủ</b> vì người dùng có thể bỏ qua kiểm tra ở trình duyệt.'],
 None,'',
 CODE('<input type="text" name="ten">\n<input type="password" name="mk">\n<input type="number" name="tuoi" min="10" max="100">\n<input type="submit" value="Gửi">',17),
 '<b>type</b> quyết định kiểu ô nhập: text, password, email, number, date, submit.',fs=20))
S.append(TB(c,B+' · 2','Bảng các kiểu input hay gặp',['type','Mục đích','Ghi chú'],[['<code>text</code>','văn bản một dòng','mặc định'],['<code>password</code>','mật khẩu','hiện dấu chấm'],['<code>email</code>','địa chỉ thư','kiểm tra có @'],['<code>number</code>','số','có min, max, step'],['<code>radio</code>','<b>chọn một</b>','cùng name'],['<code>checkbox</code>','<b>chọn nhiều</b>','ô vuông'],['<code>submit</code>','nút gửi','value là chữ trên nút'],['<code>file</code>','chọn tệp tải lên','POST']],note=KEY('Ghép đúng: <b>password → mật khẩu</b>; <b>radio → chọn một</b>; <b>checkbox → chọn nhiều</b>.')))
S.append(LT(c,B+' · 3','Thuộc tính name, id, value',
 'Ba thuộc tính dễ nhầm: <b>name</b> là tên trường khi <b>gửi dữ liệu</b>, <b>id</b> là định danh <b>duy nhất</b> trong trang, <b>value</b> là <b>giá trị</b> của điều khiển.',
 ['Máy chủ nhận dữ liệu dạng <code>name=value</code>, ví dụ <code>ten=An</code>. <b>Không có name thì dữ liệu của ô đó không được gửi.</b> Nhiều radio cùng name tạo thành nhóm, mỗi radio có value riêng.',
  '<b>id</b> dùng để CSS, JavaScript và <code>label for</code> tham chiếu; mỗi id chỉ xuất hiện một lần. Với ô văn bản, value là chữ mặc định hoặc chữ người dùng gõ; với nút submit, value là chữ trên nút.'],
 T(tr('Thuộc tính','Vai trò',h=True)+tr('name','tên trường gửi đi')+tr('id','định danh trong trang')+tr('value','giá trị của điều khiển')),'Phân biệt',
 CODE('<input type="text" id="hoten"\n       name="ten" value="An">',20),
 'Máy chủ nhận theo <b>name</b>, không theo <b>id</b>; thiếu name thì <b>không gửi</b>.',fs=20,corepos='left'))
S.append(LT(c,B+' · 3','Thẻ label và thuộc tính for',
 '<b>&lt;label&gt;</b> là nhãn cho một điều khiển; thuộc tính <b>for</b> chứa <b>id</b> của điều khiển được gắn.',
 ['Khi <code>for="hoten"</code> khớp với <code>id="hoten"</code>, bấm vào chữ nhãn sẽ đưa con trỏ vào ô nhập (hoặc chọn radio/checkbox). Điều này tăng <b>vùng bấm</b> và giúp người dùng đọc màn hình biết ô đang nhập là gì.',
  'Nếu id và for không khớp thì nhãn không có tác dụng. Cũng có thể bọc điều khiển ngay trong thẻ label mà không cần for.'],
 None,'',
 CODE('<label for="hoten">Họ tên:</label>\n<input type="text" id="hoten" name="ten">',20)+BROWSER('<label for="hoten">Họ tên:</label> <input type="text" id="hoten" name="ten">','',h=70),
 '<b>for</b> = <b>id</b> của ô nhập; bấm vào nhãn thì con trỏ vào đúng ô.',fs=20))
S.append(LT(c,B+' · 4','Nút radio: chọn một',
 '<b>Radio</b> (<code>type="radio"</code>) cho phép chọn <b>đúng một</b> lựa chọn trong một nhóm. Các radio cùng nhóm phải có <b>cùng name</b>.',
 ['Mỗi radio có <b>value</b> riêng; chỉ giá trị của nút được chọn mới gửi đi. Thuộc tính <code>checked</code> chọn sẵn một nút. Nếu các radio <b>khác name</b> thì chúng thuộc nhóm khác nhau và có thể chọn cùng lúc.',
  'Dùng radio khi lựa chọn loại trừ nhau như giới tính, mức độ; dùng checkbox khi có thể chọn nhiều.'],
 None,'',
 CODE('<input type="radio" name="gt" value="nam"> Nam\n<input type="radio" name="gt" value="nu"> Nữ',20)+BROWSER('<input type="radio" name="gt" value="nam"> Nam <input type="radio" name="gt" value="nu"> Nữ','',h=70),
 'Radio <b>cùng name</b> → chỉ chọn <b>một</b>; khác name → chọn được nhiều.',fs=20))
S.append(LT(c,B+' · 4','Hộp kiểm checkbox: chọn nhiều',
 '<b>Checkbox</b> (<code>type="checkbox"</code>) cho phép chọn <b>nhiều</b> lựa chọn hoặc không chọn gì; mỗi hộp hoạt động độc lập.',
 ['Thuộc tính <code>checked</code> chọn sẵn. Các checkbox cùng nhóm thường dùng <b>cùng name</b> và <b>khác value</b>; khi gửi, mỗi hộp được chọn tạo một cặp name=value.',
  'Checkbox <b>không được chọn thì không gửi</b> gì cả. Ví dụ ba sở thích: chọn hai hộp thì máy chủ nhận hai cặp.'],
 None,'',
 CODE('<input type="checkbox" name="st" value="doc"> Đọc\n<input type="checkbox" name="st" value="bong" checked> Bóng đá',19),
 'Checkbox chọn <b>nhiều</b>; hộp <b>không chọn</b> thì <b>không gửi</b>.',fs=20))
S.append(LT(c,B+' · 4','Danh sách thả xuống: select và option',
 '<b>&lt;select&gt;</b> tạo danh sách thả xuống, mỗi lựa chọn là một thẻ <b>&lt;option value="…"&gt;</b>.',
 ['Giá trị gửi đi là <b>value</b> của option được chọn, còn chữ hiển thị nằm giữa hai thẻ option. Thuộc tính <code>selected</code> chọn sẵn một mục; <code>multiple</code> cho phép chọn nhiều mục.',
  'Nếu option không có value thì trình duyệt gửi chính chữ hiển thị. Dùng select khi có nhiều lựa chọn để tiết kiệm chỗ.'],
 None,'',
 CODE('<select name="lop">\n  <option value="12a1">12A1</option>\n  <option value="12a2" selected>12A2</option>\n</select>',19),
 'Gửi đi <b>value</b> của <b>option</b> được chọn; <b>selected</b> chọn sẵn.',fs=20))
S.append(LT(c,B+' · 4','Ô nhập nhiều dòng: textarea',
 '<b>&lt;textarea&gt;</b> là ô nhập <b>văn bản nhiều dòng</b>, dùng cho nhận xét, ghi chú.',
 ['textarea <b>có thẻ đóng</b>; nội dung mặc định nằm giữa hai thẻ chứ không dùng value. Kích thước đặt bằng <code>rows</code> (số dòng) và <code>cols</code> (số cột), hoặc bằng CSS.',
  'Vẫn cần <code>name</code> để dữ liệu được gửi; người dùng có thể kéo giãn kích thước nếu CSS không chặn.'],
 None,'',
 CODE('<textarea name="nx" rows="4" cols="30">\nNhập nhận xét…\n</textarea>',19),
 '<b>textarea</b> có thẻ đóng; kích thước bằng <b>rows, cols</b>.',fs=20))
S.append(TB(c,B+' · 5','required, readonly, disabled',['Thuộc tính','Tác dụng','Dữ liệu có được gửi?'],[['<code>required</code>','<b>bắt buộc nhập</b> trước khi gửi (trình duyệt chặn nếu trống)','có (đã nhập)'],['<code>readonly</code>','<b>không sửa được</b>, vẫn chọn/sao chép','<b>có gửi</b>'],['<code>disabled</code>','vô hiệu hoá hoàn toàn, chữ xám','<b>không gửi</b>'],['<code>checked</code>','chọn sẵn radio/checkbox','nếu còn chọn'],['<code>maxlength</code>','số kí tự tối đa','có']],note=KEY('<b>readonly</b> vẫn gửi giá trị; <b>disabled</b> thì <b>không gửi</b>. Đây là điểm hay ra đề.')))
S.append(S2(c,B+' · 5','Biểu mẫu hoàn chỉnh',card('Ví dụ đăng kí',CODE('<form action="/dk" method="post">\n <label for="u">Tên</label>\n <input type="text" id="u" name="ten" required>\n <input type="radio" name="gt" value="nam"> Nam\n <input type="radio" name="gt" value="nu"> Nữ\n <select name="lop">\n  <option>12A1</option>\n </select>\n <input type="submit" value="Gửi">\n</form>',17)),BROWSER('<form onsubmit="return false"><label for="u">Tên</label><input type="text" id="u" name="ten" required> <input type="radio" name="gt" value="nam"> Nam <input type="radio" name="gt" value="nu"> Nữ <select name="lop"><option>12A1</option><option>12A2</option></select> <input type="submit" value="Gửi"></form>',FC,h=110)+KEY('Để gửi được dữ liệu cần: <b>form + name trên mỗi trường + nút submit</b>.')))
S+=web_cmds(c,B,'w2')
S.append(SELF(c,B+' · 6','Tự kiểm tra: label for','Với đoạn mã dưới, khi nháy vào chữ “Họ tên” thì điều gì xảy ra? Nếu đổi id thành "ht" mà giữ for="hoten" thì sao?','<label for="hoten">Họ tên:</label>\n<input type="text" id="hoten" name="ten">',P('<b>for="hoten"</b> khớp <b>id="hoten"</b> → nháy vào nhãn sẽ <b>đưa con trỏ vào ô nhập</b>.','Đổi id thành “ht” thì <b>for không còn khớp</b>: liên kết mất tác dụng.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra: readonly và disabled','Hai ô nhập cùng có giá trị mặc định. Khi gửi form, dữ liệu của ô nào được gửi?','<input name="a" value="1" readonly>\n<input name="b" value="2" disabled>',P('<b>readonly</b>: không sửa được nhưng <b>vẫn gửi</b> a=1.','<b>disabled</b>: <b>không gửi</b> b.'),22))
S.append(SELF(c,B+' · 6','Tự kiểm tra (HSG): đúng hay sai?','(a) required bắt buộc nhập. (b) Các radio cùng name chỉ chọn được một. (c) POST đưa dữ liệu lên thanh địa chỉ. (d) Ô có disabled vẫn gửi giá trị. (e) Máy chủ nhận dữ liệu theo name chứ không theo id.','',P('(a) <b>Đúng</b>.','(b) <b>Đúng</b>.','(c) <b>Sai</b>: GET mới đưa lên URL.','(d) <b>Sai</b>: disabled không gửi.','(e) <b>Đúng</b>: trường không có name thì không được gửi.'),20))
S+=END(c,B,['<b>form</b> có <b>action</b>, <b>method</b> (GET lên URL, POST không).','<b>input type</b>: text, password, email, number, radio, checkbox, submit…','<b>name</b> để gửi; <b>id</b> để tham chiếu; <b>label for = id</b>.','Radio <b>cùng name</b> → chọn một; checkbox → chọn nhiều.','<b>select + option</b>, <b>textarea</b> nhiều dòng.','<b>required</b> bắt buộc; <b>readonly</b> gửi; <b>disabled</b> không gửi.'],[('Chọn một','radio cùng name'),('Danh sách thả','select + option'),('Nhiều dòng','textarea'),('Không sửa, vẫn gửi','readonly')],'Radio khác name; label for không khớp id; thiếu name; nhầm readonly với disabled.',['<b>placeholder</b> chỉ là chữ gợi ý.','<b>type=email</b> kiểm tra có @.','<b>method</b> mặc định là GET.'],['<b>pattern</b> kiểm tra bằng biểu thức chính quy.','<b>fieldset/legend</b> nhóm trường.','Luôn kiểm tra lại dữ liệu <b>ở máy chủ</b>.'],
 [('Thuộc tính bắt buộc nhập?',),('Hai radio cần gì để chỉ chọn một?',),('Kiểu input che mật khẩu?',),('Phương thức không hiện dữ liệu trên URL?',),('Thẻ tạo ô nhập nhiều dòng?',)],
 [('<b>required</b>.',),('<b>Cùng name</b>.',),('<b>password</b>.',),('<b>POST</b>.',),('<b>textarea</b>.',)],
 [('Mức 1. Viết form có ô Tên, ô Email và nút Gửi.',),('Mức 1. Thêm nhóm radio giới tính.',),('Mức 2. Thêm select chọn lớp và textarea nhận xét.',),('Mức 2. Gắn label for cho mọi ô.',),('Mức 3 (HSG). Cho form có 4 ô với readonly, disabled, required, không name; liệt kê trường được gửi.',),('Mức 3 (HSG). Giải thích vì sao mật khẩu không nên gửi bằng GET.',)],
 [('<code>form</code> + 2 <code>input</code> + <code>submit</code>.',),('Hai <code>radio</code> cùng <code>name</code>.',),('<code>select/option</code>, <code>textarea</code>.',),('<code>for</code> = <code>id</code>.',),('Chỉ trường có name và không disabled được gửi.',),('Hiện trên URL, lưu lịch sử trình duyệt.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'
after(S,'Biểu mẫu là gì?',EXW(c,T,'Ví dụ: biểu mẫu đơn giản',
 '<b>Biểu mẫu (form)</b> cho người dùng nhập dữ liệu rồi gửi về máy chủ.',
 '<form action="/gui" method="post">\n  <input type="text" name="ten">\n  <input type="submit" value="Gửi">\n</form>','',
 'Có một ô nhập và nút Gửi. Bấm Gửi thì trình duyệt gửi dữ liệu tới địa chỉ action ("/gui") bằng phương thức method ("post").',h=90))
after(S,'GET và POST',EXP(c,T,'Ví dụ: GET đưa dữ liệu lên thanh địa chỉ',
 '<b>GET</b> nối dữ liệu vào địa chỉ (ai cũng thấy); <b>POST</b> gửi trong phần thân (không hiện trên địa chỉ).',
 'from urllib.parse import urlencode\ndl = {"ten": "An", "mk": "123"}\nprint("GET :", "/dangnhap?" + urlencode(dl))\nprint("POST: /dangnhap  (dữ liệu nằm trong thân, không hiện)")',
 'Với GET, mật khẩu hiện ngay trên thanh địa chỉ nên rất không an toàn. Mật khẩu và dữ liệu quan trọng phải dùng POST.',
 note=['urlencode ghép dữ liệu thành dạng tên=giá_trị giống trình duyệt.']))
after(S,'Thẻ input và thuộc tính type',EXW(c,T,'Ví dụ: cùng thẻ input, khác type',
 'Thẻ <b>input</b> đổi hình dạng theo thuộc tính <b>type</b>: text, password, checkbox, radio, submit…',
 '<input type="text" value="chữ thường"><br>\n<input type="password" value="matkhau"><br>\n<input type="checkbox"> Đồng ý<br>\n<input type="submit" value="Gửi">','',
 'type="password" che chữ thành dấu chấm; checkbox là ô vuông; submit là nút bấm. Chỉ đổi type là đổi hẳn kiểu ô nhập.',h=170))
after(S,'Bảng các kiểu input hay gặp',EXW(c,T,'Ví dụ: email, number, date, reset',
 'Các type khác: <b>email</b>, <b>number</b>, <b>date</b>, <b>reset</b> (xoá về ban đầu).',
 'Email: <input type="email" placeholder="a@b.com"><br>\nSố: <input type="number" value="5" min="0"><br>\nNgày: <input type="date"><br>\n<input type="reset" value="Xoá hết">','',
 'Ô number có nút tăng/giảm, ô date có lịch chọn, email kiểm tra có chứa @. Reset đưa các ô về giá trị ban đầu.',h=170))
after(S,'Thuộc tính name, id, value',EXP(c,T,'Ví dụ: dữ liệu được gửi đi theo name',
 'Dữ liệu gửi đi theo <b>name</b>, không theo <b>id</b>. <b>value</b> là giá trị được gửi.',
 'o_nhap = [\n    {"name": "hoten", "id": "u", "value": "An"},\n    {"name": None, "id": "p", "value": "123"},\n]\ngui = {o["name"]: o["value"] for o in o_nhap if o["name"]}\nprint(gui)',
 'Ô thứ hai không có name nên <b>không được gửi</b>, dù có id và value. id chỉ dùng để nối với label hoặc CSS/JS.'))
after(S,'Thẻ label và thuộc tính for',EXW(c,T,'Ví dụ: bấm nhãn thì vào ô nhập',
 '<b>label for="u"</b> gắn nhãn với ô nhập có <b>id="u"</b>: bấm vào nhãn thì con trỏ nhảy vào ô.',
 '<label for="u">Họ tên:</label>\n<input type="text" id="u" name="hoten">','',
 'Giá trị for phải <b>trùng với id</b> (không phải name). Nhờ vậy bấm chữ "Họ tên:" cũng chọn được ô; với checkbox rất tiện vì vùng bấm to hơn.',h=80))
after(S,'Nút radio: chọn một',EXW(c,T,'Ví dụ: radio cùng name chỉ chọn một',
 'Các <b>radio</b> có <b>cùng name</b> tạo thành nhóm: chỉ chọn được <b>một</b> trong nhóm.',
 'Giới tính:\n<input type="radio" name="gt" value="nam"> Nam\n<input type="radio" name="gt" value="nu"> Nữ','',
 'Bấm Nam rồi bấm Nữ: Nam tự bỏ chọn. Nếu hai radio khác name thì chọn được cả hai. Giá trị gửi đi là value của nút đang chọn.',h=80))
after(S,'Hộp kiểm checkbox: chọn nhiều',EXW(c,T,'Ví dụ: checkbox chọn nhiều',
 '<b>checkbox</b> cho chọn <b>nhiều</b> mục cùng lúc; mỗi ô độc lập.',
 'Sở thích:\n<input type="checkbox" name="st" value="doc" checked> Đọc sách\n<input type="checkbox" name="st" value="bong"> Bóng đá','',
 '<b>checked</b> làm ô "Đọc sách" được chọn sẵn. Có thể chọn cả hai, khác với radio.',h=80))
after(S,'Danh sách thả xuống: select và option',EXW(c,T,'Ví dụ: select và option',
 '<b>select</b> là danh sách thả xuống; mỗi lựa chọn là một <b>option</b>.',
 '<select name="lop">\n  <option value="a">12A</option>\n  <option value="b" selected>12B</option>\n  <option value="c">12C</option>\n</select>','',
 'Hiện sẵn 12B vì có <b>selected</b>. Nếu chọn 12C thì giá trị gửi đi là value="c", không phải chữ 12C.',h=80))
after(S,'Ô nhập nhiều dòng: textarea',EXW(c,T,'Ví dụ: textarea nhiều dòng',
 '<b>textarea</b> là ô nhập <b>nhiều dòng</b>; kích thước đặt bằng <b>rows</b> và <b>cols</b>; nội dung nằm giữa hai thẻ.',
 '<textarea name="nx" rows="3" cols="30">Gõ nhận xét vào đây</textarea>','',
 'Ô cao 3 dòng, rộng 30 cột. Khác input, textarea có thẻ đóng và dữ liệu mặc định viết giữa thẻ mở và thẻ đóng.',h=110))
after(S,'required, readonly, disabled',EXP(c,T,'Ví dụ: ô nào được gửi đi?',
 '<b>required</b> bắt buộc nhập; <b>readonly</b> không sửa được nhưng <b>vẫn gửi</b>; <b>disabled</b> không sửa và <b>không gửi</b>.',
 'o = [("a", "readonly", "1"), ("b", "disabled", "2"), ("c", "binh thuong", "3")]\nfor ten, kieu, gt in o:\n    gui = kieu != "disabled"\n    print(ten, kieu, "-> gửi" if gui else "-> KHÔNG gửi")',
 'Chỉ ô <b>disabled</b> bị loại khỏi dữ liệu gửi đi. Câu hay ra đề: readonly vẫn gửi, disabled không gửi.',
 note=['Đoạn Python mô phỏng cách trình duyệt chọn ô để gửi.']))

mkdeck('w2.html','Web 2 · Biểu mẫu trong HTML',S)

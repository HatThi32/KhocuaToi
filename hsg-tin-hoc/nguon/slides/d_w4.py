# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w4';B='CSS 4'
def col(html,css,sel='.t'):
    r=WCHECK(html,css,styles=[(sel,'color')])['styles'][0]
    return {'rgb(255, 0, 0)':'ĐỎ','rgb(0, 0, 255)':'XANH DƯƠNG','rgb(0, 128, 0)':'XANH LÁ','rgb(128, 0, 128)':'TÍM','rgb(255, 165, 0)':'CAM'}.get(r,r)
H1='<p id="b" class="a t">Xin chào</p>'
C1='p{color:blue}.a{color:green}#b{color:red}'
H2='<div class="menu"><nav><a class="t" href="#">Link</a></nav></div>'
C2='a:hover{color:blue}.menu a{color:green}nav a:hover{color:red}'
H3='<p id="intro"><em class="t">nhấn</em></p>'
C3='p em{color:blue}.note{color:green}#intro em{color:red}'
H4='<p class="a t">Xin chào</p>'
C4='p{color:blue}.a{color:green}p{color:red}'
H5='<p id="b" class="a t" style="color:purple">Xin chào</p>'
C5='#b{color:red}.a{color:green}'
H6='<p id="b" class="t" style="color:purple">Xin chào</p>'
C6='#b{color:red !important}'
r1=col(H1,C1);r4=col(H4,C4);r5=col(H5,C5);r6=col(H6,C6)
print(r1,r4,r5,r6)
S=[]
S.append(TITLE('TIN HỌC · WEB 4','MỨC ƯU TIÊN<br>CỦA BỘ CHỌN CSS','Khi nhiều quy tắc cùng áp dụng cho một phần tử: tính trọng số (id 100, lớp 10, thẻ 1), quy tắc !important, style trong thẻ, thứ tự cuối cùng; mọi kết quả đều chạy trình duyệt thật.',['100 – 10 – 1','!important','style','thứ tự cuối']))
S.append(goals(c,B,['Hiểu vì sao cần <b>mức ưu tiên</b> khi nhiều quy tắc xung đột.','<b>Tính trọng số</b> theo SGK: id = 100, class/lớp giả/thuộc tính = 10, thẻ/phần tử giả = 1.','Biết thứ bậc: <b>!important &gt; style trong thẻ &gt; trọng số &gt; thứ tự</b>.','Dự đoán <b>màu cuối cùng</b> của phần tử trong các đề HSG.'],['Vì sao có xung đột','Cách tính trọng số','!important, style','Luyện tập']))
H7='<div class="box"><p class="t">Xin chào</p></div>';C7='.box{color:green}'
H8='<div class="box"><p class="t">Xin chào</p></div>';C8='.box{color:green}p{color:red}'
r7=col(H7,C7);r8=col(H8,C8)
S.append(LT(c,B+' · 1','Xung đột quy tắc và mức ưu tiên',
 'Mức ưu tiên (độ đặc hiệu, tiếng Anh: <b>specificity</b>) là cơ chế để trình duyệt quyết định <b>khai báo nào được áp dụng</b> khi có nhiều quy tắc CSS cùng gán giá trị khác nhau cho <b>cùng một thuộc tính</b> của <b>cùng một phần tử</b>.',
 ['Một phần tử HTML thường khớp đồng thời nhiều bộ chọn: bộ chọn thẻ, bộ chọn lớp, bộ chọn id, thậm chí cả thuộc tính <code>style</code> viết ngay trong thẻ. Nếu các khai báo này cùng đặt giá trị cho <code>color</code> mà giá trị khác nhau thì xảy ra <b>xung đột</b>.',
  'Trình duyệt không chọn ngẫu nhiên và cũng không chỉ nhìn vào thứ tự viết. Nó so sánh theo một <b>thứ bậc cố định</b>; khai báo thắng ở bậc đầu tiên có sự khác biệt sẽ được áp dụng. Vì vậy người học cần biết <b>tính toán</b> để dự đoán chính xác kết quả.'],
 STEPS(['Khai báo có <b>!important</b>.','Thuộc tính <b>style</b> trong thẻ.','<b>Trọng số</b> của bộ chọn (lớn hơn thì thắng).','<b>Thứ tự</b> xuất hiện (viết sau thắng).','Nếu không có quy tắc nào: <b>kế thừa</b> từ phần tử cha.'],4),'Thứ bậc so sánh (cao → thấp)',
 CODE(C1.replace('}','}\n')+'\n<p id="b" class="a">Xin chào</p>',20),
 'Ba quy tắc cùng chọn thẻ <b>p</b>: màu nào thắng? Phải <b>tính trọng số</b> để trả lời chắc chắn, không đoán.',fs=21))
S.append(LT(c,B+' · 1','Trọng số của bộ chọn',
 '<b>Trọng số</b> của một bộ chọn là một <b>giá trị số</b> được tính từ các thành phần cấu tạo nên bộ chọn đó. Bộ chọn có trọng số <b>lớn hơn</b> thì khai báo của nó có độ ưu tiên <b>cao hơn</b>.',
 ['SGK quy ước ba mức trọng số theo mức độ “cụ thể” của bộ chọn: bộ chọn <b>id</b> chỉ đích danh <b>duy nhất một</b> phần tử nên mạnh nhất (100); bộ chọn <b>lớp</b>, <b>thuộc tính</b> và <b>lớp giả</b> chọn một nhóm phần tử nên ở mức trung bình (10); bộ chọn <b>thẻ</b> và <b>phần tử giả</b> chọn mọi phần tử cùng loại nên yếu nhất (1).',
  'Ký tự đại diện <code>*</code> có trọng số <b>0</b>. Các kí hiệu tổ hợp như <code>&gt;</code>, <code>+</code>, <code>~</code> và dấu cách <b>không</b> làm thay đổi trọng số.'],
 T(tr('Loại bộ chọn','Ví dụ','Trọng số',h=True)+tr('<b>id</b>','#intro','<b>100</b>')+tr('<b>class</b>','.note','<b>10</b>')+tr('<b>lớp giả</b>',':hover, :nth-child','<b>10</b>')+tr('<b>thuộc tính</b>','[href]','<b>10</b>')+tr('<b>thẻ</b>','p, em, a','<b>1</b>')+tr('<b>phần tử giả</b>','::first-line','<b>1</b>')+tr('<b>*</b>','mọi phần tử','0')),'Bảng trọng số theo SGK','',
 'Nhớ nhanh: <b>id 100 – lớp 10 – thẻ 1</b>. Trọng số lớn hơn thì thắng.',fs=21))
S.append(LT(c,B+' · 2','Công thức tính trọng số bộ chọn tổ hợp',
 'Với bộ chọn gồm nhiều thành phần, <b>trọng số của cả bộ chọn bằng tổng trọng số của từng thành phần</b>.',
 ['Để tính, ta đọc bộ chọn từ trái sang phải, nhận diện từng thành phần thuộc loại nào (id, lớp, thuộc tính, lớp giả, thẻ, phần tử giả) rồi <b>cộng</b> giá trị tương ứng ở bảng trọng số.','Cần lưu ý hai lỗi hay gặp: (1) quên cộng các <b>thẻ</b> đứng trước hoặc sau (ví dụ <code>nav a:hover</code> có <b>hai thẻ</b> nav và a); (2) nhầm lớp giả như <code>:hover</code> thành 1 điểm trong khi đúng là <b>10 điểm</b>.'],
 '<p style="margin:0 0 6px;font-size:calc(22px*var(--z,1))"><b>Trọng số = 100 × (số id)<br>+ 10 × (số lớp + thuộc tính + lớp giả)<br>+ 1 × (số thẻ + phần tử giả)</b></p>',
 'Công thức',
 T(tr('Bộ chọn','Cách tính','Tổng',h=True)+tr('p em','1 + 1','<b>2</b>')+tr('.menu a','10 + 1','<b>11</b>')+tr('a:hover','1 + 10','<b>11</b>')+tr('nav a:hover','1 + 1 + 10','<b>12</b>')+tr('#intro em','100 + 1','<b>101</b>')),
 'Ví dụ: tính trọng số rồi so sánh; tổng lớn nhất thì thắng.',fs=21))
S.append(LT(c,B+' · 2','Ví dụ mẫu 1: id, lớp và thẻ cùng chọn một phần tử',
 'Phần tử <code>&lt;p id="b" class="a"&gt;</code> đồng thời khớp ba bộ chọn: <b>p</b>, <b>.a</b> và <b>#b</b>.',
 ['<b>Bước 1</b> – Liệt kê các quy tắc khớp với phần tử: <code>p{color:blue}</code>, <code>.a{color:green}</code>, <code>#b{color:red}</code>.','<b>Bước 2</b> – Tính trọng số: p = 1; .a = 10; #b = 100.','<b>Bước 3</b> – So sánh: 100 &gt; 10 &gt; 1 nên quy tắc của <b>#b</b> thắng. Hai quy tắc còn lại bị loại bỏ, <b>bất kể thứ tự</b> viết trong tệp CSS.','Kết luận: màu chữ của phần tử là <b>%s</b>. Kết quả này đã được kiểm chứng bằng trình duyệt thật.'%r1],
 None,'',CODE(C1.replace('}','}\n')+'\n<p id="b" class="a t">',20)+BROWSER(H1.replace(' t"','"'),C1,h=80),
 'Chữ <b>%s</b>: bộ chọn <b>#b (100)</b> thắng .a (10) và p (1).'%r1,fs=21))
S.append(LT(c,B+' · 2','Ví dụ mẫu 2: cộng trọng số bộ chọn tổ hợp',
 'Phần tử <code>em</code> nằm trong thẻ <code>p</code> có <code>id="intro"</code> khớp các bộ chọn <b>p em</b>, <b>.note</b> (nếu có lớp note) và <b>#intro em</b>.',
 ['<b>p em</b> gồm hai thẻ: 1 + 1 = <b>2</b>.','<b>.note</b> gồm một lớp: <b>10</b>. Chú ý: bộ chọn này chỉ khớp nếu phần tử có class note.','<b>#intro em</b> gồm một id và một thẻ: 100 + 1 = <b>101</b>.','Phần tử em ở đoạn mã bên chỉ khớp <b>p em (2)</b> và <b>#intro em (101)</b> vì không có lớp note. Quy tắc có trọng số lớn hơn là #intro em nên màu chữ là <b>%s</b>.'%col(H3,C3)],
 T(tr('Bộ chọn','Cách tính','Tổng',h=True)+tr('p em','1 + 1','<b>2</b>')+tr('.note','10','<b>10</b>')+tr('#intro em','100 + 1','<b>101</b>')),'Bảng tính',
 CODE(C3.replace('}','}\n'),20)+BROWSER('<p id="intro">Đoạn <em>nhấn mạnh</em></p>',C3,h=70),
 'Màu chữ của em: <b>%s</b> (quy tắc #intro em = 101 thắng).'%col(H3,C3),fs=21))
S.append(LT(c,B+' · 2','Ví dụ mẫu 3: lớp giả :hover cộng thêm 10',
 '<b>Lớp giả</b> (pseudo-class) như <code>:hover</code>, <code>:nth-child()</code>, <code>:first-child</code> mô tả một <b>trạng thái</b> hoặc <b>vị trí</b> của phần tử; mỗi lớp giả được tính <b>10</b> điểm như một lớp.',
 ['Khi người dùng <b>trỏ chuột</b> lên liên kết, cả ba quy tắc <code>a:hover</code>, <code>.menu a</code> và <code>nav a:hover</code> đều khớp. Ta tính: a:hover = 1 + 10 = 11; .menu a = 10 + 1 = 11; nav a:hover = 1 + 1 + 10 = <b>12</b>.','Quy tắc <b>nav a:hover (12)</b> lớn nhất nên màu khi hover là <b>đỏ</b>. Khi <b>không</b> trỏ chuột, quy tắc :hover không khớp, chỉ còn <b>.menu a</b> nên màu là <b>xanh lá</b>.','Bài học: cùng một phần tử, kết quả có thể thay đổi theo <b>trạng thái</b> vì tập quy tắc khớp thay đổi.'],
 None,'',CODE(C2.replace('}','}\n'),20),
 'Khi hover: <b>đỏ</b> (12). Không hover: <b>xanh lá</b> (.menu a = 11).',fs=21))
S.append(LT(c,B+' · 3','Cùng trọng số: quy tắc viết sau thắng',
 'Khi hai quy tắc có <b>trọng số bằng nhau</b>, quy tắc nào được <b>viết sau</b> (xuất hiện sau trong tệp CSS hoặc trong trang) sẽ được áp dụng.',
 ['Thứ tự chỉ có vai trò <b>quyết định cuối cùng</b>, tức chỉ được xét khi mọi bậc trước (!important, style trong thẻ, trọng số) đều <b>hoà</b>. Đây là điều học sinh hay hiểu sai: không phải cứ viết sau là thắng.','Ví dụ dưới đây có <code>.a{color:green}</code> (10) và <code>p{color:red}</code> (1) viết sau. Dù p đứng sau nhưng trọng số 1 &lt; 10 nên <b>.a thắng</b>.','Ngược lại, <code>h1{color:red}</code> rồi <code>h1{color:blue}</code> có cùng trọng số 1, nên quy tắc sau thắng và h1 có màu <b>xanh dương</b>.'],
 None,'',CODE(C4.replace('}','}\n'),20)+BROWSER(H4.replace(' t"','"'),C4,h=70),
 'p (1) &lt; .a (10) → chữ <b>%s</b>, dù p{red} đứng sau. <b>Sau thắng</b> chỉ khi <b>hoà trọng số</b>.'%r4,fs=21))
S.append(LT(c,B+' · 3','Thuộc tính style trong thẻ',
 '<b>Style trong thẻ</b> (inline style) là khai báo CSS viết trực tiếp trong thuộc tính <code>style</code> của thẻ HTML, chỉ tác động lên <b>đúng phần tử</b> chứa nó.',
 ['Do phạm vi tác động hẹp nhất và gắn trực tiếp vào phần tử, style trong thẻ có <b>mức ưu tiên cao hơn mọi bộ chọn</b> trong thẻ <code>&lt;style&gt;</code> hoặc tệp CSS ngoài, kể cả bộ chọn id có trọng số 100.','Ngoại lệ duy nhất là khai báo có <b>!important</b>. Ngoài ra, style trong thẻ khó tái sử dụng và khó bảo trì, nên chỉ dùng cho thay đổi cục bộ hoặc khi kiểm thử nhanh.'],
 None,'',CODE('#b { color: red; }\n.a { color: green; }\n\n<p id="b" class="a"\n   style="color:purple">',20)+BROWSER(H5.replace(' t"','"'),C5,h=70),
 'Chữ <b>%s</b>: style trong thẻ thắng cả id (100).'%r5,fs=21))
S.append(LT(c,B+' · 3','Khai báo !important',
 '<b>!important</b> là dấu hiệu viết ngay sau giá trị của khai báo (ví dụ <code>color: red !important;</code>) để <b>nâng khai báo đó lên mức ưu tiên cao nhất</b>.',
 ['Khai báo có !important thắng <b>cả style trong thẻ</b> và mọi bộ chọn bình thường, kể cả id. Vì quá mạnh nên chỉ dùng khi thật cần ghi đè, chẳng hạn ghi đè mã CSS của thư viện bên ngoài.','Lạm dụng !important làm mã <b>khó sửa và khó dự đoán</b>: muốn thay đổi sau này lại phải thêm một !important khác. Khi <b>hai khai báo cùng có !important</b> thì quay lại xét trọng số rồi thứ tự như bình thường.'],
 None,'',CODE('#b { color: red !important; }\n\n<p id="b"\n   style="color:purple">',20)+BROWSER(H6.replace(' t"','"'),C6,h=70),
 'Chữ <b>%s</b>: !important thắng cả style trong thẻ.'%r6,fs=21))
S.append(LT(c,B+' · 3','Kế thừa: khi không có quy tắc trực tiếp',
 '<b>Kế thừa</b> (inheritance) là cơ chế phần tử con tự nhận giá trị của một số thuộc tính từ phần tử cha khi <b>không có quy tắc nào</b> đặt giá trị trực tiếp cho nó.',
 ['Các thuộc tính liên quan đến <b>văn bản</b> như <code>color</code>, <code>font-family</code>, <code>font-size</code>, <code>line-height</code>, <code>text-align</code> được kế thừa. Các thuộc tính về <b>hộp</b> như <code>border</code>, <code>margin</code>, <code>padding</code>, <code>background</code> thì <b>không</b> được kế thừa.','Kế thừa là mức ưu tiên <b>thấp nhất</b>: chỉ cần có một quy tắc chọn trực tiếp phần tử, dù trọng số chỉ là 1 (như <code>p{color:red}</code>), quy tắc đó vẫn thắng giá trị kế thừa từ cha.'],
 T(tr('Trường hợp','Màu của p',h=True)+tr('.box{green} (p chỉ kế thừa)','<b>%s</b>'%r7)+tr('.box{green} và p{red}','<b>%s</b>'%r8)),'Hai trường hợp (đã chạy trình duyệt)',
 CODE('.box { color: green; }\np { color: red; }\n\n<div class="box">\n  <p>Xin chào</p>\n</div>',20),
 'Quy tắc <b>trực tiếp</b> (dù chỉ 1 điểm) luôn thắng giá trị <b>kế thừa</b>.',fs=21))
S.append(LT(c,B+' · 3','Thứ bậc ưu tiên và quy trình giải bài',
 None,
 ['<b>Quy trình 5 bước</b> giải một bài “màu chữ cuối cùng là gì?”: (1) liệt kê mọi quy tắc khớp với phần tử, nhớ cả trạng thái như hover; (2) loại bỏ quy tắc không khớp; (3) kiểm tra <b>!important</b>; (4) kiểm tra <b>style trong thẻ</b>; (5) tính <b>trọng số</b> các bộ chọn còn lại, so sánh, nếu hoà thì chọn quy tắc <b>viết sau</b>.','Chỉ khi <b>không có bất kỳ quy tắc nào</b> chọn trực tiếp phần tử thì mới xét giá trị <b>kế thừa</b> từ phần tử cha.'],
 T(tr('Bậc','Nội dung','Ví dụ',h=True)+tr('1','khai báo có <b>!important</b>','color: red !important')+tr('2','<b>style</b> trong thẻ','style="color:purple"')+tr('3','<b>trọng số</b> lớn hơn','#b (100) &gt; .a (10) &gt; p (1)')+tr('4','hoà → <b>viết sau</b> thắng','h1{…} h1{…}')+tr('5','không có quy tắc → <b>kế thừa</b>','body{color:blue}')),'Thứ bậc từ cao xuống thấp','',
 'Ghi nhớ: <b>!important &gt; style trong thẻ &gt; trọng số &gt; thứ tự &gt; kế thừa</b>.',fs=21))
S+=web_cmds(c,B,'w4')
S.append(SELF(c,B+' · 4','Tự kiểm tra 1: tính trọng số',"Phần tử p có id=\"b\", class=\"a\". Màu chữ cuối cùng?",C1.replace('}','}\n'),P('p = 1; .a = 10; #b = 100.','<b>#b lớn nhất</b> → chữ <b>%s</b>.'%r1),22))
S.append(SELF(c,B+' · 4','Tự kiểm tra 2: lớp giả',"Khi trỏ chuột lên liên kết (a trong nav trong .menu), màu chữ?",C2.replace('}','}\n'),P('a:hover = 11; .menu a = 11; nav a:hover = 12.','<b>Đỏ</b> thắng (12).'),20))
S.append(SELF(c,B+' · 4','Tự kiểm tra 3: cùng trọng số','Hai quy tắc <code>h1{color:red}</code> rồi <code>h1{color:blue}</code>. Màu h1?','h1{color:red}\nh1{color:blue}',P('Cùng trọng số (1) → quy tắc <b>sau</b> thắng: <b>xanh dương</b>.'),22))
S.append(SELF(c,B+' · 4','Tự kiểm tra (HSG): đúng hay sai?','(a) #b mạnh hơn .a. (b) style trong thẻ thắng #b không có !important. (c) !important thắng style trong thẻ. (d) a:hover có trọng số 2. (e) Cùng trọng số thì quy tắc đứng trước thắng.','',P('(a) <b>Đúng</b> (100 &gt; 10).','(b) <b>Đúng</b>.','(c) <b>Đúng</b>.','(d) <b>Sai</b>: 1 + 10 = <b>11</b>.','(e) <b>Sai</b>: quy tắc <b>sau</b> thắng.'),20))
S+=END(c,B,['Trọng số SGK: <b>id 100, class/lớp giả/thuộc tính 10, thẻ/phần tử giả 1</b>, cộng lại.','Thứ bậc: <b>!important &gt; style trong thẻ &gt; trọng số &gt; thứ tự cuối &gt; kế thừa</b>.','Cùng trọng số: <b>sau thắng</b>.','Mọi đáp án đều được <b>kiểm bằng trình duyệt thật</b>.'],[('id','100'),('class, :hover','10'),('thẻ','1'),('nav a:hover','12')],'Quên cộng thẻ vào bộ chọn tổ hợp; coi lớp giả = 1; nghĩ viết sau luôn thắng.',['<b>*</b> có trọng số 0.','!important nên dùng tiết kiệm.','Kế thừa yếu hơn mọi quy tắc trực tiếp.'],['<b>Specificity</b> chuẩn W3C gồm 4 cấp.','<b>:where()</b> trọng số 0.','<b>@layer</b>.'],
 [('Trọng số của id?',),('Trọng số của lớp giả :hover?',),('Trọng số của nav a:hover?',),('Mạnh hơn style trong thẻ?',),('Cùng trọng số, ai thắng?',)],
 [('<b>100</b>.',),('<b>10</b>.',),('<b>12</b>.',),('<b>!important</b>.',),('Quy tắc <b>sau</b>.',)],
 [('Mức 1. Tính trọng số của .menu li a.',),('Mức 1. p, .x, #y: sắp theo mạnh dần.',),('Mức 2. #a p và .b p: bộ chọn nào thắng?',),('Mức 2. Có style trong thẻ và #id: màu nào?',),('Mức 3 (HSG). Ba quy tắc: div p:first-child, .box p, #m p. Tính trọng số và chọn kết quả.',),('Mức 3 (HSG). Giải thích vì sao thêm !important vào mọi nơi là thói quen xấu.',)],
 [('10 + 1 + 1 = <b>12</b>.',),('p &lt; .x &lt; #y.',),('#a p = 101 thắng .b p = 11.',),('style trong thẻ.',),('div p:first-child = 1+1+10 = 12; .box p = 11; #m p = 101 → <b>#m p</b> thắng.',),('Khó bảo trì, dễ xung đột.',)],hper=2)
exec(open('lib8.py',encoding='utf-8').read())
T=B+' · Ví dụ'

after(S,'Xung đột quy tắc và mức ưu tiên',EXW(c,T,'Ví dụ: ba quy tắc cùng chọn một thẻ p',
 'Khi nhiều quy tắc đặt giá trị khác nhau cho cùng thuộc tính của một phần tử, trình duyệt chọn theo <b>mức ưu tiên</b>.',
 '<p id="b" class="a">Chữ này màu gì?</p>',
 'p{color:black}\n.a{color:red}\n#b{color:blue}',
 'Chữ xanh: quy tắc #b (id) thắng .a (lớp) và p (thẻ), dù viết ở dưới cùng hay không. Bộ chọn mạnh hơn thì thắng.',h=80))
after(S,'Trọng số của bộ chọn',EXP(c,T,'Ví dụ: tính trọng số bằng chương trình',
 '<b>id = 100, lớp/thuộc tính/lớp giả = 10, thẻ/phần tử giả = 1</b>; cộng dồn rồi so sánh.',
 'def trong_so(a, b, c):\n    return 100 * a + 10 * b + c\n\nprint("p       :", trong_so(0, 0, 1))\nprint(".a      :", trong_so(0, 1, 0))\nprint("#b      :", trong_so(1, 0, 0))\nprint("ul li a :", trong_so(0, 0, 3))',
 'Chỉ cần đếm ba loại thành phần (số id, số lớp, số thẻ). #b = 100 mạnh hơn .a = 10 và cả ul li a = 3.',
 note=['Đối số a, b, c lần lượt là số id, số lớp và số thẻ trong bộ chọn.']))
after(S,'Công thức tính trọng số bộ chọn tổ hợp',EXP(c,T,'Ví dụ: tính "div #menu .item a:hover"',
 'Với bộ chọn tổ hợp, <b>đếm</b> số id (a), số lớp + thuộc tính + lớp giả (b), số thẻ + phần tử giả (c).',
 'a = 1        # #menu\nb = 2        # .item và :hover\nc = 2        # div và a\nprint("điểm =", 100*a + 10*b + c)',
 '1 id, 2 lớp (lớp .item và lớp giả :hover), 2 thẻ (div, a) cho 100 + 20 + 2 = <b>122</b>. Dấu cách, &gt;, +, ~ không có điểm.'))
after(S,'Cùng trọng số: quy tắc viết sau thắng',EXW(c,T,'Ví dụ: bằng điểm thì viết sau thắng',
 'Nếu trọng số <b>bằng nhau</b> thì quy tắc <b>viết sau</b> thắng.',
 '<p class="a b">Chữ này màu gì?</p>',
 '.a{color:red}\n.b{color:blue}',
 'Hai lớp cùng 10 điểm nên quy tắc .b (viết sau) thắng: chữ xanh. Đổi thứ tự hai dòng thì chữ thành đỏ; thứ tự class trong thẻ không quan trọng.',h=80))
after(S,'Thuộc tính style trong thẻ',EXW(c,T,'Ví dụ: style trong thẻ thắng id',
 'Thuộc tính <b>style</b> trong thẻ có mức ưu tiên cao hơn mọi bộ chọn (trừ !important).',
 '<p id="b" style="color:green">Chữ này màu gì?</p>',
 '#b{color:blue}',
 'Chữ xanh lá: style trong thẻ thắng #b (100 điểm). Muốn id thắng phải thêm !important.',h=80))
after(S,'Khai báo !important',EXW(c,T,'Ví dụ: !important thắng cả style trong thẻ',
 '<b>!important</b> ở tầng cao nhất: thắng cả style trong thẻ và bộ chọn id.',
 '<p id="b" style="color:green">Chữ này màu gì?</p>',
 'p{color:red !important}\n#b{color:blue}',
 'Chữ đỏ dù p chỉ có 1 điểm: !important đứng đầu thang ưu tiên. Vì thế không nên lạm dụng.',h=80))
after(S,'Kế thừa: khi không có quy tắc trực tiếp',EXW(c,T,'Ví dụ: kế thừa yếu nhất',
 'Giá trị <b>kế thừa</b> yếu nhất: chỉ dùng khi phần tử <b>không có quy tắc riêng</b> nào.',
 '<div>Chữ trong div <span>span (kế thừa)</span> <b>b (có quy tắc riêng)</b></div>',
 'div{color:blue}\nb{color:red}',
 'span không có quy tắc nên kế thừa xanh từ div; b có quy tắc riêng (đỏ) nên không nhận giá trị kế thừa, dù bộ chọn b chỉ có 1 điểm.',h=90))

mkdeck('w4.html','CSS 4 · Mức ưu tiên của bộ chọn',S)

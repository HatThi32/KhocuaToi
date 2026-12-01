# -*- coding: utf-8 -*-
exec(open('lib6.py',encoding='utf-8').read())
exec(open('cmd_web.py',encoding='utf-8').read())
c='q_w5b';B='CSS 5B'
IT='<div class="f"><div class="i">1</div><div class="i">2</div><div class="i">3</div></div>'
IC='.f{border:2px dashed #1565C0;padding:4px;height:110px}.i{background:#BBDEFB;border:2px solid #1565C0;padding:6px 14px;font-weight:bold}'
def FX(extra,h=140): return BROWSER(IT,IC+'.f{'+extra+'}',h=h)
S=[]
S.append(TITLE('TIN HỌC · WEB 5B','FLEXBOX, VỊ TRÍ<br>VÀ GIAO DIỆN ĐÁP ỨNG','display: flex, trục chính – trục phụ, justify-content, align-items, flex-direction; position: static, relative, absolute, fixed, sticky; đơn vị tương đối; @media.',['flex','position','rem','@media']))
S.append(goals(c,B,['Dùng <b>Flexbox</b> xếp phần tử: <b>justify-content</b> (trục chính), <b>align-items</b> (trục phụ).','Phân biệt các giá trị <b>position</b> và mốc định vị của từng loại.','Dùng đơn vị <b>em, rem, %, vw</b> cho trang co giãn.','Viết <b>@media</b> để trang đáp ứng nhiều cỡ màn hình.'],['Flexbox','Position','Đơn vị','@media']))
S.append(LT(c,B+' · 1','Flexbox: bật bố cục linh hoạt',
 '<b>Flexbox</b> (Flexible Box Layout) là mô hình bố cục một chiều của CSS. Đặt <code>display: flex</code> cho <b>phần tử cha</b> (flex container) thì các <b>con trực tiếp</b> trở thành <b>flex item</b> và được xếp theo hàng ngang.',
 ['Flexbox làm việc với hai trục: <b>trục chính</b> (main axis) là hướng các item nối tiếp nhau, mặc định nằm ngang; <b>trục phụ</b> (cross axis) vuông góc với trục chính. Mọi thuộc tính căn chỉnh của Flexbox đều xác định theo hai trục này.',
  'Thuộc tính flex chỉ tác động lên <b>con trực tiếp</b> của container, không tác động lên cháu. Nếu không có flex, ba hộp div xếp chồng theo chiều dọc vì div là phần tử khối; bật flex thì chúng nằm cùng một hàng.'],
 None,'',
 CODE('.f { display: flex; }',22)+FX('display:flex',120),
 'Không có flex: ba hộp xếp <b>dọc</b>. Có <b>display:flex</b> trên cha: xếp <b>ngang</b>.',fs=20))
S.append(LT(c,B+' · 1','justify-content: căn theo TRỤC CHÍNH',
 '<b>justify-content</b> là thuộc tính của flex container, quy định cách <b>phân bố các item dọc theo trục chính</b> khi còn thừa chỗ.',
 ['<code>flex-start</code> dồn về đầu, <code>center</code> căn giữa, <code>flex-end</code> dồn về cuối. <code>space-between</code> đặt item đầu và cuối sát mép rồi chia đều khoảng trống ở giữa; <code>space-around</code> và <code>space-evenly</code> chia khoảng trống đều quanh các item.',
  'Với hàng ngang (mặc định) trục chính nằm ngang nên justify-content căn <b>theo chiều ngang</b>. Hai ví dụ bên phải: <code>center</code> và <code>space-between</code>.'],
 T(tr('Giá trị','Hiệu quả',h=True)+tr('flex-start','dồn về đầu')+tr('center','căn giữa')+tr('flex-end','dồn về cuối')+tr('space-between','hai đầu sát mép, chia đều giữa')),'Các giá trị',
 FX('display:flex;justify-content:center',90)+FX('display:flex;justify-content:space-between',90),
 '<b>justify-content</b> căn theo <b>trục chính</b>.',fs=19,corepos='left'))
S.append(LT(c,B+' · 1','align-items: căn theo TRỤC PHỤ',
 '<b>align-items</b> quy định cách <b>căn các item theo trục phụ</b>, vuông góc với trục chính. Giá trị mặc định là <code>stretch</code> (kéo giãn item cho đầy chiều cao container).',
 ['Các giá trị thường dùng: <code>flex-start</code>, <code>center</code>, <code>flex-end</code>, <code>stretch</code>. Với hàng ngang, trục phụ là chiều dọc nên <code>align-items: center</code> căn các item vào giữa theo chiều cao.',
  'Muốn <b>căn giữa hoàn hảo</b> một hộp ở cả hai chiều, dùng đồng thời <code>justify-content: center</code> (trục chính) và <code>align-items: center</code> (trục phụ) cho container có chiều cao xác định.'],
 None,'',
 FX('display:flex;align-items:center',110)+FX('display:flex;justify-content:center;align-items:center',110),
 '<b>align-items</b> theo <b>trục phụ</b>. Căn giữa hoàn hảo: dùng <b>cả hai</b> thuộc tính.',fs=19))
S.append(LT(c,B+' · 1','flex-direction và flex-wrap',
 '<b>flex-direction</b> đổi hướng trục chính: <code>row</code> (mặc định, ngang) hoặc <code>column</code> (dọc). <b>flex-wrap: wrap</b> cho phép item xuống dòng khi hết chỗ.',
 ['Khi đặt <code>flex-direction: column</code>, trục chính trở thành chiều <b>dọc</b> và trục phụ thành chiều <b>ngang</b>: hai trục <b>đổi vai</b> nên justify-content căn theo chiều dọc còn align-items căn theo chiều ngang. Đây là điểm hay bị hỏi trong đề.',
  'Thuộc tính <code>gap</code> tạo khoảng cách đều giữa các item mà không cần margin; <code>flex-wrap: wrap</code> giúp danh sách thẻ tự xuống hàng trên màn hình hẹp thay vì co nhỏ hoặc tràn.'],
 None,'',
 FX('display:flex;flex-direction:column;gap:6px;height:150px',170),
 'Với <b>flex-direction: column</b>, trục chính là chiều <b>dọc</b>; hai trục đổi vai.',fs=19))
S.append(LT(c,B+' · 1','Ứng dụng: menu ngang bằng Flexbox',
 'Danh sách <code>ul</code> mặc định xếp dọc và có chấm đầu dòng. Biến <code>ul</code> thành flex container sẽ có một <b>menu điều hướng ngang</b> chỉ với vài dòng CSS.',
 ['Các bước: đặt <code>display: flex</code> cho ul để các li nằm ngang; <code>list-style: none</code> bỏ chấm đầu dòng; <code>gap</code> tạo khoảng cách giữa các mục; thẻ a bỏ gạch chân bằng <code>text-decoration: none</code>.',
  'So với cách cũ dùng <code>display: inline-block</code> hoặc <code>float</code>, Flexbox gọn hơn và dễ căn chỉnh (giữa, dàn đều, đảo thứ tự) bằng justify-content.'],
 None,'',
 CODE('ul {\n  display: flex;\n  list-style: none;\n  gap: 16px;\n}',20)+BROWSER('<ul><li><a href="#">Trang chủ</a></li><li><a href="#">Giới thiệu</a></li><li><a href="#">Liên hệ</a></li></ul>','ul{display:flex;list-style:none;gap:16px;background:#BBDEFB;padding:10px;margin:0}a{text-decoration:none;font-weight:bold;color:#0D47A1}',h=70),
 'Menu ngang: <b>display:flex</b> + <b>list-style:none</b> trên <b>ul</b>.',fs=20))
S.append(TB(c,B+' · 2','Thuộc tính position',['Giá trị','Mốc định vị','Trong luồng?'],[['<code>static</code>','mặc định, không định vị','có'],['<code>relative</code>','lệch so với <b>vị trí gốc của chính nó</b>','có (chỗ cũ vẫn giữ)'],['<code>absolute</code>','so với <b>tổ tiên gần nhất đã được định vị</b> (không thì so với trang)','<b>không</b>'],['<code>fixed</code>','so với <b>khung nhìn</b> (viewport), đứng yên khi cuộn','<b>không</b>'],['<code>sticky</code>','dính khi cuộn tới ngưỡng, rồi cố định','có']],note=KEY('Thường đặt <b>position: relative</b> cho phần tử cha để con <b>absolute</b> lấy cha làm mốc.')))
S.append(LT(c,B+' · 2','absolute: mốc là tổ tiên đã định vị',
 '<b>position: absolute</b> đưa phần tử <b>ra khỏi luồng</b> và định vị bằng <code>top</code>, <code>right</code>, <code>bottom</code>, <code>left</code> so với <b>tổ tiên gần nhất đã được định vị</b> (có position khác static).',
 ['Nếu cha có <code>position: relative</code>, con absolute sẽ lấy <b>cha</b> làm mốc; ví dụ <code>top: 0; right: 0</code> đặt con vào góc trên bên phải của cha. Nếu không tổ tiên nào được định vị, mốc là <b>toàn trang</b>.',
  'Vì phần tử absolute không còn chiếm chỗ trong luồng, các phần tử khác sẽ <b>dồn lên lấp chỗ</b> của nó. Thói quen tốt: đặt <code>relative</code> cho cha để “giữ chỗ” làm mốc.'],
 None,'',
 CODE('.cha { position: relative; }\n.con { position: absolute;\n       top: 0; right: 0; }',20)+BROWSER('<div class="cha">Hộp cha<div class="con">Góc</div></div>','.cha{position:relative;height:90px;border:2px solid #1565C0;background:#E3F2FD;padding:6px}.con{position:absolute;top:0;right:0;background:#FFCC80;padding:4px 10px}',h=110),
 'absolute lấy mốc là <b>tổ tiên gần nhất đã định vị</b>; hay đặt <b>relative</b> cho cha.',fs=20))
S.append(LT(c,B+' · 2','fixed và sticky',
 '<b>position: fixed</b> định vị theo <b>khung nhìn</b> (viewport) và đứng yên khi cuộn trang. <b>position: sticky</b> hoạt động như relative cho tới khi cuộn tới <b>ngưỡng</b> thì “dính” lại.',
 ['<b>fixed</b> ra khỏi luồng như absolute nhưng mốc luôn là cửa sổ trình duyệt, nên thích hợp cho thanh menu cố định hoặc nút “lên đầu trang”. Cần đặt thêm <code>top</code>/<code>left</code> và thường là <code>width: 100%</code>.',
  '<b>sticky</b> vẫn nằm <b>trong luồng</b>; khi vị trí cuộn chạm ngưỡng như <code>top: 0</code> thì phần tử dính ở đó, rất hữu ích cho tiêu đề bảng dài.'],
 None,'',
 CODE('.menu {\n  position: fixed;\n  top: 0; left: 0; width: 100%;\n}\nth { position: sticky; top: 0; }',20),
 'Thanh luôn ở đầu màn hình khi cuộn: <b>position: fixed</b>; sticky vẫn nằm trong luồng.',fs=20))
S.append(LT(c,B+' · 3','Đơn vị tương đối cho giao diện co giãn',
 '<b>Đơn vị tương đối</b> tính kích thước dựa trên một đại lượng khác, nhờ đó trang <b>co giãn</b> theo cỡ chữ và kích thước màn hình: <b>em</b>, <b>rem</b>, <b>%</b>, <b>vw</b>, <b>vh</b>.',
 ['<b>em</b> theo cỡ chữ của phần tử (khi dùng cho font-size thì theo cỡ chữ của cha, nên có thể nhân dồn qua nhiều cấp). <b>rem</b> theo cỡ chữ <b>gốc</b> của phần tử html nên ổn định hơn. <b>%</b> theo kích thước phần tử cha. <b>vw/vh</b> là 1% chiều rộng/chiều cao khung nhìn.',
  'Ví dụ tính: html có cỡ chữ 16px thì <code>2rem</code> = 32px, <code>1.2rem</code> = 19,2px; cha rộng 500px thì <code>width: 50%</code> = 250px.'],
 T(tr('Đơn vị','Cơ sở tính',h=True)+tr('px','cố định')+tr('em','cỡ chữ phần tử')+tr('rem','cỡ chữ của html')+tr('%','phần tử cha')+tr('vw','1% bề rộng cửa sổ')),'Bảng đơn vị',
 '',
 'Html 16px: <b>2rem = 32px</b>; <b>1.2rem = 19,2px</b>; <b>rem</b> ổn định hơn <b>em</b>.',fs=19,corepos='left'))
S.append(LT(c,B+' · 4','@media: giao diện đáp ứng',
 '<b>Media query</b> (<code>@media</code>) là quy tắc điều kiện: khối CSS bên trong chỉ được áp dụng khi thiết bị thỏa điều kiện, thường là <b>bề rộng khung nhìn</b>. Đây là công cụ chính của <b>thiết kế đáp ứng</b> (responsive design).',
 ['Cú pháp <code>@media (max-width: 600px) { … }</code> có nghĩa: khi bề rộng khung nhìn <b>nhỏ hơn hoặc bằng 600px</b> (điện thoại) thì áp dụng các quy tắc trong dấu ngoặc nhọn. Dạng <code>min-width</code> thì ngược lại: áp dụng khi từ bề rộng đó trở lên.',
  'Để trình duyệt di động hiển thị đúng tỉ lệ cần thêm thẻ <code>&lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;</code> trong head. Thường viết bố cục chung trước, rồi dùng @media chỉnh cho màn hình hẹp.'],
 None,'',
 CODE('.f { display: flex; }\n@media (max-width: 600px) {\n  .f { flex-direction: column; }\n}',20),
 '<b>@media (max-width: 600px)</b>: có tác dụng khi màn hình <b>≤ 600px</b>.',fs=20))

S.append(S2(c,B+' · 4','Ví dụ đáp ứng thật',card('Chạy ở hai chiều rộng',P('Cùng mã: màn rộng xếp ngang; khi <b>≤ 400px</b> chuyển sang xếp dọc.')),BROWSER(IT,IC+'.f{display:flex;gap:6px;height:auto}@media (max-width:400px){.f{flex-direction:column}}',h=90,lab='Khung rộng ~600px: xếp ngang')+'<div style="width:320px;margin-top:8px">'+BROWSER(IT,IC+'.f{display:flex;gap:6px;height:auto}@media (max-width:400px){.f{flex-direction:column}}',h=150,lab='Khung hẹp 320px: xếp dọc')+'</div>'))
S+=web_cmds(c,B,'w5b')
S.append(SELF(c,B+' · 5','Tự kiểm tra: trục chính','Trong Flexbox, thuộc tính nào căn theo trục chính? Thuộc tính nào căn theo trục phụ? Khi flex-direction: column thì sao?','.f { display:flex;\n     justify-content:center;\n     align-items:center; }',P('Trục chính: <b>justify-content</b>; trục phụ: <b>align-items</b>.','Khi <b>column</b>, hai trục <b>đổi vai</b>: justify-content căn dọc, align-items căn ngang.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra: absolute','Con có position:absolute định vị tương đối theo phần tử nào?','.cha { position: relative; }\n.con { position: absolute;\n       top:0; right:0; }',P('Theo <b>tổ tiên gần nhất đã được định vị</b> (relative, absolute, fixed, sticky); không có thì theo trang.','Vì vậy hay đặt <b>relative</b> cho cha.'),22))
S.append(SELF(c,B+' · 5','Tự kiểm tra (HSG): đúng hay sai?','(a) fixed lấy khung nhìn làm mốc. (b) display:none vẫn chiếm chỗ. (c) @media (max-width:600px) áp dụng khi màn ≤ 600px. (d) rem tính theo cỡ chữ của html. (e) sticky ra khỏi luồng như absolute.','',P('(a) <b>Đúng</b>.','(b) <b>Sai</b>: none loại hẳn khỏi bố cục.','(c) <b>Đúng</b>.','(d) <b>Đúng</b>.','(e) <b>Sai</b>: sticky <b>vẫn nằm trong luồng</b>.'),20))
S+=END(c,B,['<b>display:flex</b> trên cha; <b>justify-content</b> = trục chính; <b>align-items</b> = trục phụ.','<b>flex-direction: column</b> đổi vai hai trục.','<b>position</b>: relative (lệch tại chỗ), absolute (theo tổ tiên định vị), fixed (theo khung nhìn), sticky.','Đơn vị: px, <b>em</b>, <b>rem</b>, <b>%</b>, <b>vw</b>.','<b>@media (max-width: …)</b> cho giao diện đáp ứng.'],[('Căn giữa cả hai chiều','justify + align center'),('Dính đầu màn hình','position: fixed'),('Chỉ trên điện thoại','@media max-width'),('Menu ngang','ul {display:flex}')],'Nhầm justify-content với align-items; quên relative cho cha; nhầm fixed với sticky.',['<b>gap</b> thay margin giữa item.','<b>flex: 1</b> chia đều.','<b>z-index</b> xếp chồng.'],['<b>CSS Grid</b>.','<b>mobile-first</b>.','<b>clamp()</b>.'],
 [('Thuộc tính căn theo trục chính?',),('Giá trị cho thanh dính khi cuộn?',),('Giá trị position mốc là khung nhìn?',),('2rem với html 16px?',),('Điều kiện @media (max-width:600px)?',)],
 [('<b>justify-content</b>.',),('<b>fixed</b> / sticky.',),('<b>fixed</b>.',),('<b>32px</b>.',),('Màn hình <b>≤ 600px</b>.',)],
 [('Mức 1. Viết quy tắc xếp ba div ngang.',),('Mức 1. Căn giữa các item theo trục chính.',),('Mức 2. Thanh menu luôn ở đầu màn hình.',),('Mức 2. Chữ 1.2rem là bao nhiêu px khi html 16px?',),('Mức 3 (HSG). Dùng flex để căn giữa một hộp cả ngang lẫn dọc trong khung cao 300px.',),('Mức 3 (HSG). Viết @media để chuyển 3 cột thành 1 cột khi ≤ 600px.',)],
 [('<code>display:flex</code>.',),('<code>justify-content:center</code>.',),('<code>position:fixed; top:0</code>.',),('19.2px.',),('<code>display:flex; justify-content:center; align-items:center; height:300px</code>.',),('<code>@media (max-width:600px){.f{flex-direction:column}}</code>.',)],hper=2)
mkdeck('w5b.html','CSS 5B · Flexbox, position, @media',S)

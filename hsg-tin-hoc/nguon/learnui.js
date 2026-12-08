/* Liên kết bài giảng Canva theo mã bài */
const base='https://hatthi32.github.io/KhocuaToi/hsg-tin-hoc/bai/';const DECK={a1:[['AI 1: Khái niệm, ứng dụng, đạo đức',base+'a1.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-a1.html']],a2:[['AI 2: Học máy cơ bản',base+'a2.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-a2.html']],a3:[['AI 3: Đánh giá mô hình, quá khớp',base+'a3.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-a3.html']],a4:[['AI 4: Khoa học dữ liệu và mô phỏng',base+'a4.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-a4.html']],n1:[['Nghề 1: Nghề nghiệp trong ngành CNTT',base+'n1.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-n1.html']],n2:[['Nghề 2: Đạo đức, pháp luật, bản quyền',base+'n2.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-n2.html']],m1:[['Mạng 1: Thiết bị và cấu trúc mạng',base+'m1.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-m1.html']],m2:[['Mạng 2: Giao thức và dịch vụ mạng',base+'m2.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-m2.html']],m3:[['Mạng 3: Địa chỉ IP và mạng con',base+'m3.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-m3.html']],m4:[['Mạng 4A: Chia sẻ tài nguyên và an toàn mạng',base+'m4a.html'],['Mạng 4B: Thiết kế mạng và mạng di động',base+'m4b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-m4.html']],c1:[['CSDL 1: Cơ sở dữ liệu và hệ quản trị CSDL',base+'c1.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-c1.html']],c2:[['CSDL 2: Khoá, ràng buộc, kiểu dữ liệu',base+'c2.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-c2.html']],c3:[['SQL 3A: Truy vấn và hàm tổng hợp',base+'c3a.html'],['SQL 3B: GROUP BY, HAVING, thứ tự thực hiện',base+'c3b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-c3.html']],c4:[['SQL 4A: Liên kết bảng với JOIN',base+'c4a.html'],['SQL 4B: Truy vấn con và nâng cao',base+'c4b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-c4.html']],c5:[['CSDL 5: An toàn, bảo mật, phân quyền',base+'c5.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-c5.html']],p1:[['Python 1A: Chương trình, biến và kiểu dữ liệu',base+'p1a.html'],['Python 1B: Toán tử và biểu thức',base+'p1b.html'],['Python 1C: Nhập xuất và giải bài toán đơn giản',base+'p1c.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p1.html']],p2:[['Python 2A: Cấu trúc rẽ nhánh',base+'p2a.html'],['Python 2B: Vòng lặp for và range',base+'p2b.html'],['Python 2C: Vòng lặp while và thuật toán số học',base+'p2c.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p2.html']],p3:[['Python 3A: Xâu kí tự',base+'p3a.html'],['Python 3B: List, tuple, set, dict',base+'p3b.html'],['Python 3C: Mảng hai chiều (ma trận)',base+'p3c.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p3.html']],p4:[['Python 4A: Hàm và phạm vi biến',base+'p4a.html'],['Python 4B: Ngoại lệ, kiểm thử và sửa lỗi',base+'p4b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p4.html']],p5:[['Python 5: Độ phức tạp thuật toán',base+'p5.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p5.html']],p6:[['Python 6A: Thuật toán tìm kiếm',base+'p6a.html'],['Python 6B: Thuật toán sắp xếp',base+'p6b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p6.html']],p7:[['Python 7: Đệ quy và chia để trị',base+'p7.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p7.html']],p8:[['Python 8: Ngăn xếp và hàng đợi',base+'p8.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-p8.html']],w2:[['Web 2: Biểu mẫu trong HTML',base+'w2.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w2.html']],w3:[['CSS 3A: Nhúng, cú pháp, văn bản, màu',base+'w3a.html'],['CSS 3B: Bộ chọn',base+'w3b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w3.html']],w4:[['CSS 4: Mức ưu tiên của bộ chọn',base+'w4.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w4.html']],w5:[['CSS 5A: Mô hình hộp và hiển thị',base+'w5a.html'],['CSS 5B: Flexbox, position, @media',base+'w5b.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w5.html']],w6:[['Web 6A: Quy trình thiết kế và xuất bản',base+'w6a.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w6.html']],w1:[['Web 1A: World Wide Web và cấu trúc HTML',base+'w1a.html'],['Web 1B: Danh sách và bảng',base+'w1b.html'],['Web 1C: Liên kết, ảnh, âm thanh, video',base+'w1c.html'],['Giảng chi tiết từng trường hợp (có ví dụ)',base+'cs-w1.html']]};
const CV={"w4": "https://www.canva.com/d/6I-H6PfRFX8mcBh", "w1b": "https://www.canva.com/d/dcaSrHaCfLW9GRG", "a1": "https://www.canva.com/d/hTkAEg0MMi8_vu_", "a2": "https://www.canva.com/d/1PygnlWVP4F8fsk", "a3": "https://www.canva.com/d/tiUjktuhRrDOHkp", "a4": "https://www.canva.com/d/81gvScl8jR4orec", "c1": "https://www.canva.com/d/-CDZ8w-ZDG0XA5a", "c2": "https://www.canva.com/d/amutdkLzB7zMKtY", "c3a": "https://www.canva.com/d/MRr5ujRXIbzO_s5", "c3b": "https://www.canva.com/d/uROB8njv4SHiRAx", "c4a": "https://www.canva.com/d/bicXMFRtE4wYc_5", "c4b": "https://www.canva.com/d/G7qggHX9HlxEb-6", "c5": "https://www.canva.com/d/4yZLPlW5ueSfQlg", "m1": "https://www.canva.com/d/ijF2fC-1-mNY-zt", "m2": "https://www.canva.com/d/ONNoURAJHKTB9Jy", "m3": "https://www.canva.com/d/KIdNBgj4O557JIb", "m4a": "https://www.canva.com/d/Ahtl22jJ8pDhEDF", "m4b": "https://www.canva.com/d/ZhC1jAlljybb5m5", "n1": "https://www.canva.com/d/_Mn5x9ztvCHJDCp", "n2": "https://www.canva.com/d/j9WEdky6fPKCW3m", "p1a": "https://www.canva.com/d/hz_eRMH6RDRrnvI", "p1b": "https://www.canva.com/d/OWbS1KWmJ4g7kuA", "p1c": "https://www.canva.com/d/xM4rYKa1T0COW7S", "p2a": "https://www.canva.com/d/cNBlbrVlwo3xSgx", "p2b": "https://www.canva.com/d/5qjevAExzSnsAlb", "p2c": "https://www.canva.com/d/cx0CKTtRmrei0LG", "p3a": "https://www.canva.com/d/MYCSNM4jR5ohMOX", "p3b": "https://www.canva.com/d/kNKKVtdXUbFFOBk", "p3c": "https://www.canva.com/d/LvSqrhF21Wifyxb", "p4a": "https://www.canva.com/d/Nqmw0AyaNptCC6A", "p4b": "https://www.canva.com/d/OkR07Q9opOG0sjP", "p5": "https://www.canva.com/d/ZjihByeX0JGwtE3", "p6a": "https://www.canva.com/d/gCwQOYD5CGFVsQT", "p6b": "https://www.canva.com/d/kSo-4sJBHjX-8QA", "p7": "https://www.canva.com/d/-VTgTDpnjjGE9I4", "p8": "https://www.canva.com/d/WuiKwlXX1HYd2yI", "w1a": "https://www.canva.com/d/2jh3UFOLc3d8sna", "w1c": "https://www.canva.com/d/ejw14AfMYczyasP", "w2": "https://www.canva.com/d/-85myRTlNXPjHS0", "w3a": "https://www.canva.com/d/hmWDe_5Cvy_2ScR", "w3b": "https://www.canva.com/d/sBSx31EdiYFI7sZ", "w5a": "https://www.canva.com/d/x3tnuRWMmODfGmX", "w5b": "https://www.canva.com/d/7kzTaOONggSVPn7", "w6a": "https://www.canva.com/d/U-J9SvDYT-2ZZDW"};
/* ---------- HỌC THEO CHỦ ĐỀ ---------- */
let UNI=null;
function LU(){if(!LEARN.u)LEARN.u={};return LEARN.u}
function uState(id){const x=LU()[id];if(!x)return{k:'new',t:'Chưa học'};if(x.level==='good')return{k:'good',t:'Đã nắm'};if(x.level==='mid')return{k:'mid',t:'Hiểu một phần'};if(x.level==='weak')return{k:'weak',t:'Cần học lại'};return{k:'new',t:'Đang học'}}
function openUnit(id){const bk=UNI?UNI.bk:(view==='exam'&&EX?1:0);if(!UNI)keepY();UNI={bk,id,page:0,quiz:null,saved:false,chk:(LU()[id]&&LU()[id].chk)||[]};draw();window.scrollTo(0,0)}
function closeUnit(){UNI=null;draw();restY()}
function unitPages(id){const u=UNITS.u[id],p=[{k:'intro'}];u.secs.forEach((s,i)=>p.push({k:'sec',s,i}));p.push({k:'quiz'},{k:'done'});return p}
function unitQuiz(id){const tags=UNITS.u[id].tags;let pool=Q.filter(q=>q.type==='mcq'&&!q.ext&&q.tags.some(t=>tags.indexOf(t)>=0));
 pool=shuffle(pool,Math.random);const out=[],cl={};
 for(const lv of [1,2,3,2,3]){const q=pool.find(x=>!cl[x.cl]&&out.indexOf(x)<0&&x.level===lv);if(q){cl[q.cl]=1;out.push(q)}}
 for(const q of pool){if(out.length>=5)break;if(cl[q.cl]||out.indexOf(q)>=0)continue;cl[q.cl]=1;out.push(q)}
 return out.sort((a,b)=>a.level-b.level)}
function liveEl(o){const d=h('div',{class:'live'});const r=d.attachShadow?d.attachShadow({mode:'open'}):null;
 if(r)r.innerHTML='<style>:host{display:block;padding:10px;font:16px system-ui,sans-serif;color:#222;background:#fff;border-radius:8px}'+o.css+'</style>'+o.body;else d.innerHTML=o.body;return d}
function resTable(r){const t=h('table',{class:'rt'});t.append(h('thead',null,h('tr',null,r.cols.map(c=>h('th',{text:c})))));t.append(h('tbody',null,r.rows.map(x=>h('tr',null,x.map(v=>h('td',{text:String(v)}))))));return h('div',{class:'tscroll'},t)}
function NO(id){const u=UNITS.u[id];const ti=UNITS.top.findIndex(x=>x[0]===u.topic)+1;return ti+'.'+(UNITS.order.filter(i=>UNITS.u[i].topic===u.topic).indexOf(id)+1)}
function DT(id,d,n,len){return 'Bài '+NO(id)+(len>1?String.fromCharCode(97+n):'')+' · '+(d[0].indexOf(': ')>0?d[0].split(': ').slice(1).join(': '):d[0])}
function vLearn(){
 const root=h('div',{class:'lv'});const all=UNITS.order;const done=all.filter(i=>uState(i).k==='good').length;
 root.append(h('h2',{text:'Học theo chủ đề'}),h('p',{class:'note',text:'Mỗi bài có mục tiêu, lý thuyết ngắn gọn, ví dụ có kết quả chạy thật, sơ đồ và bài kiểm tra cuối bài. Đã nắm '+done+'/'+all.length+' bài.'}));
 UNITS.top.forEach(([k,name,ic],ti)=>{const ids=all.filter(i=>UNITS.u[i].topic===k);const dn=ids.filter(i=>uState(i).k==='good').length;
  const card=h('div',{class:'card'},h('div',{class:'row',style:'justify-content:space-between;gap:8px'},h('h3',{text:ic+' Chủ đề '+(ti+1)+'. '+name}),h('span',{class:'note',text:dn+'/'+ids.length+' bài'})),h('div',{class:'lvbar','aria-hidden':'true',style:'margin:6px 0 8px'},ids.map(i=>h('i',{class:uState(i).k==='good'?'d':''}))));
  ids.forEach((i,n)=>{const u=UNITS.u[i],st=uState(i),col={good:'ok',mid:'warn',weak:'bad',new:'muted'}[st.k];const L=LU()[i];
   card.append(h('div',{class:'lrow'},h('div',{style:'min-width:0'},h('b',{text:'Bài '+NO(i)+'. '+u.t}),h('div',{class:'note',text:u.min+' phút · '+u.secs.length+' phần'+(L&&L.quiz&&L.quiz.length?' · kiểm tra gần nhất '+L.quiz[L.quiz.length-1].c+'/'+L.quiz[L.quiz.length-1].n:'')})),
    h('div',{class:'row',style:'gap:8px'},h('span',{class:'chip',style:'color:var(--'+col+')',text:st.t}),h('button',{class:'btn'+(L?' sec':'')+' sm',type:'button',text:L?'Học lại':'Học',onclick:()=>openUnit(i)}))))});
  root.append(card)});
 return root}
function vUnit(){
 const id=UNI.id,u=UNITS.u[id],pages=unitPages(id),pg=pages[UNI.page];
 const root=h('div',{class:'lv'});
 root.append(h('div',{class:'row',style:'justify-content:space-between;gap:8px;flex-wrap:wrap;margin-bottom:8px'},h('button',{class:'btn sec sm',type:'button',text:UNI.bk?'‹ Quay lại lời giải đề thi':'‹ Danh sách bài học',onclick:closeUnit}),h('span',{class:'note',text:'Bước '+(UNI.page+1)+'/'+pages.length})));
 root.append(h('div',{class:'lvbar','aria-hidden':'true'},pages.map((p,i)=>h('i',{class:i<UNI.page?'d':i===UNI.page?'c':''}))));
 root.append(h('h2',{text:'Bài '+NO(id)+'. '+u.t,style:'margin:10px 0 12px'}));
 const card=h('div',{class:'card'});
 if(pg.k==='intro'){
  if(DECK[id]){card.append(h('p',{class:'lab',text:'📽 Bài giảng chuyên sâu (slide) theo từng bài SGK'}));DECK[id].forEach((d,dn)=>card.append(h('a',{class:'btn'+(d[1].endsWith('w1.html')?' sec':''),href:d[1],onclick:()=>{STAT.dk=STAT.dk||{};STAT.dk[id]=(STAT.dk[id]||0)+1;save()},target:'_blank',rel:'noopener',style:'display:inline-block;margin:0 8px 8px 0;text-decoration:none',text:DT(id,d,dn,DECK[id].length)})))}
  if(DECK[id]){const cv=DECK[id].map(d=>[d[0],CV[d[1].split('/').pop().replace('.html','')]]).filter(x=>x[1]);if(cv.length){card.append(h('p',{class:'lab',text:'🎨 Bài giảng đầy đủ trên Canva (chữ to, đủ định nghĩa – công thức – ví dụ – cốt lõi)'}));cv.forEach((x,i)=>card.append(h('a',{class:'btn',href:x[1],target:'_blank',rel:'noopener',style:'display:inline-block;margin:0 8px 8px 0;text-decoration:none',text:'🎨 '+(cv.length>1?x[0]:'Mở bản Canva đầy đủ')})))}}
  card.append(h('p',{class:'lab',text:'Mục tiêu bài học ('+u.min+' phút)'}),h('ul',{style:'margin:0 0 10px;padding-left:20px'},u.goals.map(g=>h('li',{text:g}))),
   h('p',{class:'lab',text:'Nội dung'}),h('ol',{style:'margin:0 0 8px;padding-left:20px'},u.secs.map(s=>h('li',{text:s.h})),h('li',{text:'Kiểm tra cuối bài (5 câu)'})))}
 else if(pg.k==='sec'){const s=pg.s;
  card.append(h('h3',{text:s.h,style:'margin-bottom:8px'}));
  if(s.hard)card.append(h('p',{class:'lab',style:'color:var(--warn)',text:'Kiến thức khó, đọc kĩ'}));
  s.p.forEach(t=>card.append(h('p',{text:t})));
  if(s.key)card.append(h('div',{class:'tip'},h('b',{text:'Cần nhớ: '}),s.key));
  if(s.fig)card.append(figEl(s.fig),h('p',{class:'fighint',text:'↔ Vuốt ngang để xem hết sơ đồ'}));
  if(s.code){card.append(h('pre',{class:'code',text:s.code}));if(s.out!=null)card.append(h('p',{class:'note',text:'Kết quả khi chạy:'}),h('pre',{class:'code out',text:s.out}))}
  if(s.sql){card.append(h('pre',{class:'code',text:s.sql.q}),h('p',{class:'note',text:'Kết quả khi chạy trên bảng KhachHang, DonHang (ví dụ):'}),resTable(s.sql.res))}
  if(s.cmp)card.append(h('p',{class:'lab',text:s.cmp.t}),resTable({cols:s.cmp.cols,rows:s.cmp.rows}));
  if(s.html){card.append(h('p',{class:'note',text:'Ví dụ trực quan:'}),h('pre',{class:'code',text:(s.html.css?'<style>\n'+s.html.css.replace(/\}/g,'}\n').trim()+'\n</style>\n':'')+s.html.body}),h('p',{class:'note',text:'Kết quả hiển thị:'}),liveEl(s.html))}
  const cs=(typeof CASES!=='undefined'&&CASES[id+':'+pg.i])||[];
  if(cs.length){card.append(h('h4',{class:'cs-h',text:'Giảng chi tiết từng trường hợp ('+cs.length+')'}));
   cs.forEach((c,n)=>{const b=h('div',{class:'case'},h('div',{class:'case-t',text:'Trường hợp '+(n+1)+': '+c.t}));
    (c.p||[]).forEach(t=>b.append(h('p',{text:t})));
    if(c.code){b.append(h('pre',{class:'code',text:c.code}));if(c.inp)b.append(h('p',{class:'note',text:'Dữ liệu nhập vào: '+c.inp.replace(/\n/g,' ↵ ')}));if(c.out!=null&&c.out!=='')b.append(h('p',{class:'note',text:'Kết quả khi chạy:'}),h('pre',{class:'code out',text:c.out}))}
    if(c.sql)b.append(h('pre',{class:'code',text:c.sql.q}),h('p',{class:'note',text:'Kết quả khi chạy (bảng ví dụ KhachHang, SanPham, DonHang):'}),resTable(c.sql.res));
    if(c.html)b.append(h('pre',{class:'code',text:(c.html.css?'<style>\n'+c.html.css.replace(/\}/g,'}\n').trim()+'\n</style>\n':'')+c.html.body}),h('p',{class:'note',text:'Kết quả hiển thị:'}),liveEl(c.html));
    if(c.steps&&c.steps.length)b.append(h('p',{class:'lab',text:'Giải thích từng bước'}),h('ol',{class:'cs-steps'},c.steps.map(t=>h('li',{text:t}))));
    if(c.why)(Array.isArray(c.why)?c.why:[c.why]).forEach(t=>b.append(h('p',{class:'cs-why'},h('b',{text:'Vì sao: '}),t)));
    if(c.err)b.append(h('div',{class:'cs-err'},h('b',{text:'Lỗi hay gặp: '}),Array.isArray(c.err)?c.err.join(' · '):c.err));
    card.append(b)})}
  if(s.ex&&s.ex.length){const bx=h('div',{class:'exbox'},h('p',{class:'lab',text:'Bài tập nhanh'}));s.ex.forEach((e,i)=>bx.append(h('div',{class:'exq'},h('p',{text:(i+1)+'. '+e[0]}),h('details',null,h('summary',{text:'Xem đáp án'}),h('p',{class:'exa',text:e[1]})))));card.append(bx)}}
 else if(pg.k==='quiz'){
  if(!UNI.quiz){UNI.quiz={qs:unitQuiz(id),i:0,st:{},counted:{},ok:0,n:0}}
  const Z=UNI.quiz;
  if(!Z.qs.length)card.append(h('p',{text:'Bài này chưa có câu kiểm tra riêng. Hãy làm đề thi thử để kiểm chứng.'}));
  else{const q=Z.qs[Z.i];const st=Z.st[q.id]=Z.st[q.id]||{};
   card.append(h('p',{class:'lab',text:'Kiểm tra cuối bài: câu '+(Z.i+1)+'/'+Z.qs.length}),renderQ(q,st,{n:Z.i+1,reveal:st.reveal,instant:true,onInstant:(qq,ss)=>{const ok=mcqOk(qq,ss);if(!Z.counted[qq.id]){Z.counted[qq.id]=1;Z.n++;if(ok)Z.ok++;QUIZMODE=true;try{record(qq,ok,ss.sel)}finally{QUIZMODE=false}}},onChange:draw}));
   const row=h('div',{class:'row',style:'margin-top:8px'});
   if(!st.reveal)row.append(h('button',{class:'btn',type:'button',disabled:st.sel==null,text:'Kiểm tra',onclick:()=>{st.reveal=true;const ok=mcqOk(q,st);if(!Z.counted[q.id]){Z.counted[q.id]=1;Z.n++;if(ok)Z.ok++;QUIZMODE=true;try{record(q,ok,st.sel)}finally{QUIZMODE=false}}draw()}}));
   else row.append(h('button',{class:'btn',type:'button',text:Z.i<Z.qs.length-1?'Câu tiếp':'Xem kết quả',onclick:()=>{if(Z.i<Z.qs.length-1)Z.i++;else UNI.page++;draw();window.scrollTo(0,0)}}));
   card.append(row)}}
 else{
  const Z=UNI.quiz||{ok:0,n:0};const lv=levelOf(Z.ok,Z.n);
  if(!UNI.saved){UNI.saved=true;const L=LU()[id]=LU()[id]||{times:0,quiz:[]};L.times++;if(Z.n){L.quiz.push({d:Date.now(),c:Z.ok,n:Z.n});L.level=lv.k}else L.level=L.level||'mid';L.last=Date.now();saveL()}
  card.append(h('p',{class:'lab',text:'Kết quả kiểm tra'}),h('div',{class:'score',text:Z.n?Z.ok+'/'+Z.n:'—'}),h('span',{class:'chip',style:'color:var(--'+(lv.k==='good'?'ok':lv.k==='mid'?'warn':'bad')+')',text:Z.n?lv.t:'Chưa có câu kiểm tra'}),
   h('p',{class:'lab',style:'margin-top:12px',text:'Tự đánh giá mục tiêu'}));
  u.goals.forEach((g,i)=>{const id2='ck'+i;card.append(h('label',{class:'ck'},h('input',{type:'checkbox',checked:!!UNI.chk[i],onchange:e=>{UNI.chk[i]=e.target.checked;LU()[id].chk=UNI.chk.slice();saveL()}}),' '+g))});
  card.append(h('p',{style:'margin-top:10px',text:lv.k==='good'?'Bạn đã nắm bài này. Sang bài tiếp theo hoặc làm đề thi thử.':lv.k==='mid'?'Đọc lại phần "Kiến thức khó" rồi kiểm tra lại.':'Hãy học lại chậm từng phần, chú ý sơ đồ và kết quả chạy.'}));
  const acts=h('div',{class:'row',style:'gap:8px;flex-wrap:wrap;margin-top:8px'});
  const ord=UNITS.order,nx=ord[ord.indexOf(id)+1];
  if(nx)acts.append(h('button',{class:'btn',type:'button',text:'Bài tiếp: Bài '+NO(nx)+'. '+UNITS.u[nx].t,onclick:()=>openUnit(nx)}));
  acts.append(h('button',{class:'btn sec',type:'button',text:'Học lại',onclick:()=>openUnit(id)}),h('button',{class:'btn sec',type:'button',text:UNI.bk?'Quay lại lời giải đề thi':'Về danh sách',onclick:closeUnit}));
  card.append(acts)}
 root.append(card);
 if(pg.k!=='done'&&pg.k!=='quiz'||(pg.k==='quiz'&&UNI.quiz&&!UNI.quiz.qs.length)){
  const nav=h('div',{class:'row',style:'justify-content:space-between;gap:8px'});
  nav.append(h('button',{class:'btn sec',type:'button',disabled:UNI.page===0,text:'‹ Trước',onclick:()=>{UNI.page--;draw();window.scrollTo(0,0)}}),h('button',{class:'btn',type:'button',text:pages[UNI.page+1]&&pages[UNI.page+1].k==='quiz'?'Làm bài kiểm tra ›':'Tiếp ›',onclick:()=>{UNI.page++;draw();window.scrollTo(0,0)}}));
  root.append(nav)}
 return root}

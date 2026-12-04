const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const bank=JSON.parse(fs.readFileSync(path.join(__dirname,'..','bank.json'),'utf8'));
const Q=bank.q;const web=Q.filter(q=>q.topic==='web'&&q.type==='mcq'&&!q.ext);
const dn=()=>Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5);
const day=(o=0)=>{const d=new Date();d.setDate(d.getDate()-o);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
let fails=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)fails++};
(async()=>{const b=await chromium.launch();
async function open(seed,posts){const ctx=await b.newContext({viewport:{width:1100,height:900}});
 await ctx.route('https://script.google.com/**',async r=>{try{posts&&posts.push(JSON.parse(r.request().postData()||'{}'))}catch(e){}await r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify({ok:true})})});
 await ctx.addInitScript(s=>{if(!localStorage.getItem('__seeded')){localStorage.setItem('__seeded','1');localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}));if(s)localStorage.setItem('hsg.stat',JSON.stringify(s))}},seed);
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+path.resolve(__dirname,'..','..','index.html'));await p.waitForTimeout(400);p.errs=errs;return p}
const nav=(p,t)=>p.locator('nav button',{hasText:t}).click();
// ---- A. số liệu gieo sẵn, kiểm tra cách tính theo từng câu
const [w0,w1,w2,w3,w4,w5]=web;const T=dn();
const qh={};qh[w0.id]=[1,1,'1',T,-1];qh[w1.id]=[1,0,'0',T-3,(w1.key+1)%4];qh[w2.id]=[2,1,'01',T-1,(w2.key+1)%4];qh[w3.id]=[3,2,'011',T,(w3.key+1)%4];qh[w4.id]=[1,0,'0',T,(w4.key+2)%4];qh[w5.id]=[40,40,'111111',T,-1];
const seed={topic:{web:{n:48,c:44}},tag:{},wrong:[],exams:[],qh,day:{[day(0)]:[10,6],[day(1)]:[5,5]}};
let p=await open(seed);
await nav(p,'Sổ lỗi');await p.waitForTimeout(300);
let txt=await p.locator('main').innerText();
ok(/6\/\d+\s*\n?Câu đã làm/.test(txt.replace(/\n+/g,'\n'))||txt.includes('6/'+Q.length),'đã làm 6 câu khác nhau (câu làm 40 lần chỉ tính 1)');
ok(/4\/6/.test(txt),'đúng theo kết quả mới nhất: 4/6 (w0,w2,w3,w5)');
ok(/Câu đã vững/.test(txt)&&/\n2\nCâu đã vững/.test(txt),'2 câu vững (w3, w5)');
ok(/\n3\nCâu trong sổ lỗi/.test(txt),'3 câu trong sổ lỗi (w1, w2, w4)');
ok(/2\s*\n?Ngày liên tiếp|\n2\nNgày liên tiếp/.test(txt),'chuỗi 2 ngày');
await p.screenshot({path:'/tmp/stat1.png',fullPage:true});
await nav(p,'Ôn tập');await p.waitForTimeout(300);
txt=await p.locator('main').innerText();
ok(txt.includes('Sổ lỗi có 3 câu'),'ôn tập: sổ lỗi 3 câu');
ok(txt.includes('Bạn đã chọn '+'ABCD'[(w1.key+1)%4]),'hiện đáp án đã chọn sai');
ok(txt.includes('Đáp án đúng '+'ABCD'[w1.key]),'hiện đáp án đúng');
await p.screenshot({path:'/tmp/rev1.png',fullPage:true});
await p.getByRole('button',{name:/Ôn nhanh/}).click();await p.waitForTimeout(300);
ok(await p.locator('text=/Luyện tập: câu 1\\//').count()===1,'bấm Ôn nhanh vào luyện tập');
// làm đúng câu đầu: tìm đáp án đúng rồi chọn
const stem=await p.locator('.stem').first().innerText();const qq=Q.find(q=>q.stem===stem);
if(qq&&qq.type==='mcq'){await p.locator('.opt').nth(qq.key).click();await p.waitForTimeout(300)}
const st=await p.evaluate(()=>JSON.parse(localStorage.getItem('hsg.stat')));
if(qq&&qq.type==='mcq'&&seed.qh[qq.id]){const e=st.qh[qq.id];ok(e[0]===seed.qh[qq.id][0]+1&&e[2].endsWith('1'),'làm lại đúng được ghi vào lịch sử: '+JSON.stringify(e))}
ok(p.errs.length===0,'không lỗi JS A '+JSON.stringify(p.errs));
await p.context().close();
// ---- B. di chuyển dữ liệu cũ
p=await open({topic:{web:{n:30,c:20}},tag:{'html':{n:5,c:2}},wrong:[w1.id,w2.id],exams:[]});
await nav(p,'Sổ lỗi');await p.waitForTimeout(300);txt=await p.locator('main').innerText();
ok(txt.includes('Trước khi nâng cấp bạn đã làm 30 lượt'),'ghi chú số liệu cũ');
ok(txt.includes('2\nCâu trong sổ lỗi')||/\n2\nCâu trong sổ lỗi/.test(txt),'sổ lỗi cũ giữ 2 câu');
await nav(p,'Ôn tập');await p.waitForTimeout(300);txt=await p.locator('main').innerText();
ok(txt.includes('Sổ lỗi có 2 câu'),'ôn tập sau di chuyển');ok(p.errs.length===0,'không lỗi JS B '+JSON.stringify(p.errs));
await p.context().close();
// ---- C. thi thử: câu bỏ trống không ghi vào sổ lỗi
p=await open(null);
await nav(p,'Đề thi thử');await p.getByRole('button',{name:'Bắt đầu làm bài'}).first().click();await p.waitForTimeout(500);
await p.locator('.intro-box').getByRole('button',{name:'Bắt đầu làm bài'}).click();await p.waitForTimeout(500);
for(let i=0;i<3;i++){await p.locator('.opt').first().click().catch(()=>{});await p.getByRole('button',{name:'Câu sau'}).click();await p.waitForTimeout(80)}
for(let i=0;i<70&&!(await p.getByRole('button',{name:'Nộp bài',exact:true}).count());i++){await p.getByRole('button',{name:'Câu sau'}).click()}
await p.getByRole('button',{name:'Nộp bài',exact:true}).click();await p.waitForTimeout(200);
const nbtn=p.getByRole('button',{name:'Nộp bài luôn'});if(await nbtn.count())await nbtn.click();await p.waitForTimeout(500);
const s2=await p.evaluate(()=>JSON.parse(localStorage.getItem('hsg.stat')));
const nq=Object.keys(s2.qh||{}).length;ok(nq>=1&&nq<=3,'chỉ câu đã trả lời được ghi: '+nq);
ok(s2.exams.length===1&&s2.exams[0].ts>0,'lưu đề thi có thời điểm');
await nav(p,'Sổ lỗi');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/stat2.png',fullPage:true});
ok(p.errs.length===0,'không lỗi JS C '+JSON.stringify(p.errs));await p.context().close();
// ---- D. kích thước dữ liệu đồng bộ < 50.000 ký tự
const big={topic:{},tag:{},wrong:[],exams:[],qh:{},day:{}};
Q.forEach((q,i)=>{big.qh[q.id]=[3,2,'010110',T-(i%60),q.type==='mcq'?1:'1010']});
for(let i=0;i<30;i++){const ids=Q.slice(i*5,i*5+40).map(q=>q.id);const st={};ids.forEach(id=>st[id]={sel:1,tf:[true,false,true,true]});big.exams.push({seed:'x'+i,hard:false,total:10,score:6.5,date:'1/1/2026',ts:Date.now(),fk:'dn',used:3000,per:{web:{pts:3,max:4}},ids,st})}
const posts=[];p=await open(big,posts);
await nav(p,'Luyện theo');await p.getByRole('button',{name:'Bắt đầu luyện'}).click();await p.waitForTimeout(300);await p.locator('.opt').first().click();await p.waitForTimeout(2500);
const sv=posts.filter(x=>x.a==='save').pop();
ok(!!sv,'có gửi lưu');if(sv){const L=JSON.stringify(sv.state).length;ok(L<=47000,'trạng thái đồng bộ '+L+' ký tự (< 50.000)');ok(JSON.stringify(sv.sum).length<8000,'tóm tắt gọn')}
ok(p.errs.length===0,'không lỗi JS D '+JSON.stringify(p.errs));
await b.close();console.log(fails?('FAILS: '+fails):'ALL PASS')})();

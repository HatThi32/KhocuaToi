const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:800}});
await ctx.route('https://script.google.com/**',async route=>{const q=JSON.parse(route.request().postData()||'{}');
 const sum={n:20,c:10,topics:{python:[10,5]},exams:[],weak:[['thuat-toan',2,1],['S6',3,2],['css-box',3,3]],wrong:0,learned:0,dk:{}};
 const out=q.a==='admin_list'?(q.ap==='gv'?{ok:true,list:[{u:'vana',name:'Nguyễn Văn A',lop:'11A1',t:Date.now(),sum}]}:{ok:false,error:'x'}):{ok:false,error:'?'};
 await route.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:JSON.stringify(out)})});
const errs=[];const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+require('path').resolve(__dirname,'..','..','index.html'));
await p.getByRole('button',{name:'Giáo viên'}).first().click();await p.fill('#sa','gv');await p.press('#sa','Enter');await p.waitForTimeout(400);
// weak list
await p.getByRole('button',{name:'Quản trị lớp'}).click();await p.waitForTimeout(300);
await p.getByText('Nguyễn Văn A').first().click();await p.waitForTimeout(300);
const li=await p.locator('li:has-text("đúng")').allInnerTexts();console.log(JSON.stringify(li));
await p.locator('li:has-text("Mô hình hộp") button:has-text("Luyện tập")').click();await p.waitForTimeout(400);
console.log('practice view:',await p.locator('text=/Câu 1/').count());
// exam flow
await p.reload();await p.getByRole('button',{name:'Giáo viên'}).first().click();await p.fill('#sa','gv');await p.press('#sa','Enter');await p.waitForTimeout(400);
await p.getByRole('button',{name:'Bắt đầu làm bài'}).first().click();await p.waitForTimeout(500);
for(let i=0;i<60&&!(await p.getByRole('button',{name:'Nộp bài',exact:true}).count());i++){await p.getByRole('button',{name:'Câu sau'}).click()}
await p.getByRole('button',{name:'Nộp bài',exact:true}).click();await p.waitForTimeout(300);
const nb=p.getByRole('button',{name:'Nộp bài luôn'});if(await nb.count())await nb.click();await p.waitForTimeout(500);
await p.getByRole('button',{name:'Xem lời giải từng câu'}).click();await p.waitForTimeout(500);
await p.evaluate(()=>window.scrollTo(0,2500));await p.waitForTimeout(200);const y0=await p.evaluate(()=>scrollY);
const bt=p.locator('button:has-text("Ôn lại Bài")').first();await bt.scrollIntoViewIfNeeded();const y1=await p.evaluate(()=>scrollY);
await bt.click();await p.waitForTimeout(500);console.log('in lesson, scroll',await p.evaluate(()=>scrollY));
await p.getByRole('button',{name:/Quay lại lời giải|Về kết quả/}).first().click();await p.waitForTimeout(500);console.log('H',await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight));console.log('after close: review shown',await p.getByRole('button',{name:'Ẩn lời giải'}).count(),'scroll',await p.evaluate(()=>scrollY),'was',y1);
// close via unit nav
await p.evaluate(()=>closeUnit&&0).catch(()=>{});
console.log('buttons:',(await p.locator('button').allInnerTexts()).filter(t=>/Về|Đóng|Thoát|Trở/.test(t)).join('|'));
console.log('errs',JSON.stringify(errs));await b.close()})();

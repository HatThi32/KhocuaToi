const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:900}});
await ctx.route('https://script.google.com/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"ok":true}'}));
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(600);
const ids=[];
for(let r=0;r<3;r++){
 await p.locator('nav button',{hasText:'Đề thi thử'}).click();await p.waitForTimeout(300);
 await p.locator('main button',{hasText:/Bắt đầu/}).first().click();await p.waitForTimeout(400);
 await p.locator('button:has-text("Bắt đầu làm bài")').last().click();await p.waitForTimeout(500);
 await p.evaluate(()=>{});
 await p.click('text=Nộp bài sớm');await p.click('text=Chắc chắn, nộp bài');await p.waitForTimeout(400);
 ids.push(await p.evaluate(()=>JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>/stat/.test(k)))||'{}').exams?.slice(-1)[0]?.ids));
 await p.locator('button:has-text("Làm đề khác")').click();await p.waitForTimeout(300);}
const ov=(a,b)=>a.filter(x=>b.includes(x)).length;console.log(ids.map(x=>x&&x.length),ov(ids[0],ids[1]),ov(ids[1],ids[2]),ov(ids[0],ids[2]));
await p.locator('nav button',{hasText:'Sổ lỗi'}).click();await p.waitForTimeout(300);console.log((await p.locator('main').innerText()).match(/Kết quả các đề thi thử[\s\S]{0,330}/)?.[0]);console.log(errs);await b.close()})()

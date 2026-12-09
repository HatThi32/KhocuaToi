const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1000,height:800}});await ctx.route('https://script.google.com/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"ok":true}'}));await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(800);
console.log(await p.$$eval('nav button',a=>a.map(x=>x.textContent.trim())));
await p.locator('nav button',{hasText:/Thi thử|thi thử/}).first().click();await p.waitForTimeout(400);
console.log((await p.locator('main').innerText()).slice(0,500));console.log(await p.$$eval('main button',a=>a.map(x=>x.textContent.trim()).slice(0,12)));
await p.locator('main button',{hasText:/Bắt đầu/}).first().click();await p.waitForTimeout(800);console.log(await p.$$eval('main button',a=>a.map(x=>x.textContent.trim()).slice(0,8)));await p.locator('button:has-text("Bắt đầu làm bài")').last().click();await p.waitForTimeout(800);
console.log((await p.locator('main').innerText()).slice(0,500));console.log(await p.$$eval('main button',a=>a.map(x=>x.textContent.trim()).slice(0,8)));await p.click('text=Nộp bài sớm');await p.waitForTimeout(200);console.log(await p.$eval('.warn',e=>e.textContent));
await p.click('text=Chắc chắn, nộp bài');await p.waitForTimeout(500);
console.log(await p.$$eval('main h2,main h3',a=>a.map(x=>x.textContent).slice(0,6)),'cards',await p.$$eval('.card',a=>a.length),errs);await b.close()})()

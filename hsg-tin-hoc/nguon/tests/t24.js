const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:900}});
await ctx.addInitScript(()=>{if(!localStorage.getItem('hsg.sy'))localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(500);
await p.locator('nav button',{hasText:'Đề thi thử'}).click();await p.locator('main button',{hasText:/Bắt đầu/}).first().click();await p.locator('button:has-text("Bắt đầu làm bài")').last().click();await p.waitForTimeout(400);
console.log('nav before',await p.locator('.qnav').count());
await p.click('text=Thu gọn bảng số câu');console.log('nav collapsed',await p.locator('.qnav').count());
await p.click('text=Hiện bảng số câu');console.log('nav expanded',await p.locator('.qnav').count());
await p.locator('nav button',{hasText:'Luyện theo chủ đề'}).click();await p.waitForTimeout(300);
await p.locator('main button',{hasText:'Bắt đầu luyện'}).first().click().catch(()=>{});await p.waitForTimeout(500);
await p.locator('nav button',{hasText:'Sổ lỗi'}).first().click();await p.waitForTimeout(400);
console.log(await p.evaluate(()=>JSON.stringify(JSON.parse(localStorage.getItem('hsg.stat')).log)));console.log((await p.locator('main').innerText()).slice(0,400));console.log(errs);await b.close()})()

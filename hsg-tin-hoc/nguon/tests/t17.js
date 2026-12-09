const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1200,height:900}});
await ctx.route('https://script.google.com/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"ok":true}'}));
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8791/hsg-tin-hoc/index.html');await p.waitForTimeout(600);
await p.locator('nav button',{hasText:'Bài kiểm tra'}).click({timeout:5000});await p.waitForTimeout(1500);
await p.waitForTimeout(2500);const f=p.frames().find(x=>/kiem-tra/.test(x.url()));console.log('frame',!!f,f&&await f.$eval('#topbar',e=>getComputedStyle(e).display),f&&await f.$eval('#v-home',e=>!e.hidden));console.log(errs);await b.close()})()

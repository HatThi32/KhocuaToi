const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:400,height:800}});
await ctx.route('https://script.google.com/**',()=>{}); // treo mãi
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
const t=Date.now();await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html',{waitUntil:'commit'});
try{await p.waitForSelector('nav button',{timeout:15000});console.log('nav ms',Date.now()-t)}catch(e){console.log('NO NAV in 15s');console.log((await p.locator('body').innerText()).slice(0,300))}
console.log(errs);await b.close()})()

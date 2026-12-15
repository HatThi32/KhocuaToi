const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:900}});
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.clock.install();
await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(300);
await p.mouse.move(100,100);await p.clock.runFor(31000);await p.mouse.move(150,120);await p.clock.runFor(31000);
const st=await p.evaluate(()=>JSON.parse(localStorage.getItem('hsg.stat')||'{}').tm);
console.log('tm',st,errs);await b.close()})()

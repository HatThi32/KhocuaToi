const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:400,height:800}});
await ctx.route('https://script.google.com/**',()=>{});
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}));
 const qh={};for(let i=0;i<900;i++)qh['x'+i]={ok:i%2,n:3,ts:Date.now()};
 const ex=[];for(let i=0;i<25;i++)ex.push({ts:Date.now()-i*1e6,score:5,total:10,used:1000,ok:10,nq:30,ids:[],st:{},seed:i});
 const log=[];for(let i=0;i<80;i++)log.push([Date.now()-i*1e6,'p','x',Date.now(),3,2,'']);
 localStorage.setItem('hsg.stat',JSON.stringify({qh,exams:ex,log,topic:{},wrong:[],tm:{p:9999,e:999}}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
const c=await ctx.newCDPSession(p);await c.send('Emulation.setCPUThrottlingRate',{rate:6});
const t=Date.now();await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html',{waitUntil:'commit'});
const fp=await p.waitForFunction(()=>performance.getEntriesByName('first-contentful-paint').length>0,null,{timeout:60000}).then(()=>Date.now()-t).catch(()=>'none');console.log('first paint ms',fp);
try{await p.waitForSelector('nav button',{timeout:60000});console.log('nav ms',Date.now()-t)}catch(e){console.log('NO NAV')}
console.log(errs);await b.close()})()

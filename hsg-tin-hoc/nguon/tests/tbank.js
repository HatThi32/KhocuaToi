const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:800}});
await ctx.route('https://script.google.com/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"ok":false}'}));
const errs=[];const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///tmp/tb.html');
for(const fk of ['dn','nb']){
const r=await p.evaluate((fk)=>{const ex=[];for(let s=1;s<=15;s++){ex.push(examFor(s,false,fk).map(q=>q.id))}
 let mx=0,over=0,pairs=0;for(let i=0;i<ex.length;i++)for(let j=i+1;j<ex.length;j++){const a=new Set(ex[i]);const c=ex[j].filter(x=>a.has(x)).length;mx=Math.max(mx,c);pairs++;if(c>2)over++}
 return {n:ex.map(e=>e.length),mx,over,pairs}},fk);
console.log(fk,JSON.stringify(r));}
console.log('errs',JSON.stringify(errs));await b.close()})();

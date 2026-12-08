const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:400,height:850}});
await ctx.route('https://script.google.com/**',r=>r.fulfill({status:200,contentType:'application/json',headers:{'access-control-allow-origin':'*'},body:'{"ok":true}'}));
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve(__dirname,'..','..','index.html'));await p.waitForTimeout(400);
const nav=()=>p.locator('nav button',{hasText:'Học theo'}).click();
await nav();const n=await p.locator('button:text-is("Học")').count();console.log('units',n);
let tot=0,wide=[],shots={0:1,3:1,6:1,15:1,19:1,22:1};
for(let i=0;i<n;i++){
 await nav();await p.locator('button:text-is("Học")').nth(i).click();await p.waitForTimeout(150);
 let secs=0,cases=0;
 for(let k=0;k<14;k++){
  const c=await p.locator('.case').count();if(c){secs++;cases+=c;
    const w=await p.evaluate(()=>document.documentElement.scrollWidth);if(w>402)wide.push(i+':'+k+' w='+w);
    if(shots[i]&&secs===1){await p.screenshot({path:'/tmp/case_u'+i+'.png',fullPage:true})}}
  const nx=p.getByRole('button',{name:/^(Tiếp ›|Làm bài kiểm tra ›)$/});if(await nx.count()===0)break;
  const label=await nx.first().innerText();if(label.startsWith('Làm bài'))break;await nx.first().click();await p.waitForTimeout(80)}
 tot+=cases;console.log('bài',i+1,'phần có ví dụ',secs,'trường hợp',cases);
 await p.getByRole('button',{name:'Về danh sách'}).click().catch(()=>{});}
console.log('tổng',tot,'rộng quá',JSON.stringify(wide),'errs',JSON.stringify(errs));await b.close()})();

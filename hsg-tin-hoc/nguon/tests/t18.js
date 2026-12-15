const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1100,height:900}});
await ctx.addInitScript(()=>{localStorage.setItem('hsg.sy',JSON.stringify({u:'hs',t:'t',name:'HS',lop:'11'}))});
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(600);
let seen=0;
for(let r=0;r<4;r++){
 await p.locator('nav button',{hasText:'Đề thi thử'}).click();await p.waitForTimeout(200);
 const hb=p.locator('main button',{hasText:/Đề khó|khó/});
 await p.locator('main button',{hasText:/Bắt đầu/}).first().click();await p.waitForTimeout(300);
 await p.locator('button:has-text("Bắt đầu làm bài")').last().click();await p.waitForTimeout(300);
 for(let i=0;i<45;i++){const nx=p.locator('button:has-text("Câu sau")');if(!await nx.count())break;await nx.click();}
 seen++;
 await p.evaluate(()=>{});await p.goto('file:///home/claude/khocuatoi/hsg-tin-hoc/index.html');await p.waitForTimeout(300);
}
console.log('exams walked',seen,errs);await b.close()})()

const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1000}});
await p.goto('file:///tmp/idx_dbg.html');await p.waitForTimeout(500);
const ok=await p.evaluate(()=>{try{const SY=window.__SY,draw=window.__draw;SY.adminOn=true;SY.adminView='admin';SY.list=[{u:'a',name:'Hoang Trung Phan',lop:'12/4',t:Date.now(),sum:{n:85,c:60,ta:100,tc:75,ex:4,avg:68,tp:7300,te:5000,exams:[['15/12/2026',7.55,10,26,34,1,2,2000]],topics:{}}}];draw();return 1}catch(e){return String(e)}});
console.log(ok);await p.waitForTimeout(300);
console.log(await p.evaluate(()=>{const w=document.querySelector('.sy-adm'),t=document.querySelector('.sy-t');return w&&[w.getBoundingClientRect().width,t.getBoundingClientRect().width,t.parentElement.scrollWidth,t.parentElement.clientWidth]}));
await p.screenshot({path:'/tmp/adm.png'});await b.close()})()

// Kiểm màu/kiểu chữ của các câu CSS bằng trình duyệt thật
const {chromium}=require('playwright');const L=require('/tmp/css_chk.json');(async()=>{const b=await chromium.launch();const p=await b.newPage();let bad=0;
for(const [h,s,e] of L){await p.setContent(h);const r=await p.$eval(s,(x,k)=>{const c=getComputedStyle(x);return k.map(y=>c.getPropertyValue(y))},Object.keys(e));const w=Object.values(e);if(JSON.stringify(r)!==JSON.stringify(w)){bad++;console.log('SAI',s,r,w)}}
console.log('kiểm CSS',L.length,'sai',bad);await b.close()})()

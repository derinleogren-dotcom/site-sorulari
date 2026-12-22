const {chromium}=require('playwright'),fs=require('fs');const [H,D]=process.argv.slice(2);
(async()=>{const b=await chromium.launch(),L=fs.readdirSync(H).filter(f=>f.endsWith('.html'));
await Promise.all([0,1,2].map(async n=>{const g=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:1.5});
for(let i=n;i<L.length;i+=3){const k=L[i].slice(0,-5);await g.goto('file://'+H+'/'+L[i]);await g.evaluate(()=>document.fonts.ready);
const t=await g.evaluate(()=>{const o=[],R=document.querySelector('#g').getBoundingClientRect();if(R.height>1050)o.push('uzun '+Math.round(R.height));document.querySelectorAll('#g *').forEach(e=>{if(e.closest('svg'))return;if(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&getComputedStyle(e).display!='inline')o.push('taşma:'+e.className+':'+e.textContent.slice(0,30))});return o});
if(t.length)console.log(k,t.slice(0,3).join(' | '));await g.locator('#g').screenshot({path:D+'/'+k+'.png'})}}));await b.close()})();

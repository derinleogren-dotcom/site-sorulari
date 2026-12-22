// Elle yazılmış SVG sahnelerini 1600x900 PNG'ye çevirir.  node ciz.js [--montaj cikti.jpg] <kod>.svg ...
const fs=require('fs'),{chromium}=require('playwright'),{execFileSync}=require('child_process');
(async()=>{let a=process.argv.slice(2),m;const i=a.indexOf('--montaj');if(i>=0){m=a[i+1];a.splice(i,2)}
const b=await chromium.launch(),s=await b.newPage({viewport:{width:1600,height:900}});
for(const f of a){const t=fs.readFileSync(f,'utf8'),h=[];
 if(!t.includes('viewBox="0 0 1600 900"'))h.push('viewBox 0 0 1600 900 değil');
 if(/<text|<image|<foreignObject|<script/.test(t))h.push('yazı ya da gömülü öge var');
 await s.setContent('<style>html,body{margin:0}svg{display:block;width:1600px;height:900px}</style>'+t);
 await s.screenshot({path:f.replace(/svg$/,'png')});console.log(h.length?'✗':'✓',f,h.join('; '))}
await b.close();
if(m)execFileSync('montage',[...a.map(f=>f.replace(/svg$/,'png')),'-tile','2x','-geometry','780x439+6+6','-background','#888',m])})();

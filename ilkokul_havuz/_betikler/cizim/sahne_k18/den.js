const fs=require('fs');const Q=require('./o.js');const[,,dosya,...f]=process.argv;const{L}=require('./'+dosya);
(async()=>{const J={};for(const k in L)if(!f.length||f.some(q=>k.includes(q)))J[k]=L[k];await Q.baski(J,__dirname+'/png');
const ks=Object.keys(J);const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1840,height:900}});const kac=6;
for(let i=0;i<ks.length;i+=kac){await p.setContent('<style>*{margin:0}body{display:grid;grid-template-columns:900px 900px;gap:10px;font:16px sans-serif;width:1812px;background:#999}img{width:900px;display:block}</style>'+ks.slice(i,i+kac).map(k=>`<div>${k}<img src="data:image/png;base64,${fs.readFileSync(`${__dirname}/png/${k}.png`).toString('base64')}"></div>`).join(''));await p.screenshot({path:`${__dirname}/tem_${dosya}_${i/kac}.jpg`,fullPage:true,type:'jpeg',quality:80})}
await b.close();console.log(ks.length)})();

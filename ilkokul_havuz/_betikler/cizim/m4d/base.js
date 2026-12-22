const k=require('./k.js'),f=require('./f.js'),M=require('./nes.js'),fs=require('fs');
let ek={};try{ek=require('./ek.js')}catch(e){console.log('ek',e.message)}
const g={...k,A:f.A,N2:f.N2,M:M.M||M,ek,rot:(a,s,x=0,y=0,z=1)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${z})">${s}</g>`};
g.yaz=async(kod,X)=>{const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:2});const d='/tmp/w/ciz/'+kod;fs.mkdirSync(d,{recursive:true});const sec=process.argv[2];let n=0;
 for(const[a,[w,h,s]]of Object.entries(X)){if(sec&&!a.includes(sec))continue;n++;
 await pg.setContent(`<style>*{margin:0}body{background:#fff}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${[...Object.values(require('./lib.js').defs()),...Object.values(require('./tlib.js').defs())].join('')}</defs>${s}</svg>`);
 const tas=await pg.evaluate(([w,h])=>[...document.querySelectorAll('text')].filter(t=>{const r=t.getBoundingClientRect();return r.left<2||r.right>w-2||r.top<-8||r.bottom>h+8||r.height<30}).map(t=>t.textContent+' '+Math.round(t.getBoundingClientRect().height)),[w,h]);if(tas.length)console.log(a,'TASMA',tas.join(' | '));
 await(await pg.$('svg')).screenshot({path:`${d}/${kod}_${a}_y.png`})}await b.close();console.log(kod,n)};
module.exports=g;

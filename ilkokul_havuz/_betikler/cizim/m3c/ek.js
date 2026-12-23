const M=require('./lib.js');const {K,c,S,R,C,E,L,P,Q,T,G,N,H,arr}=M;const fs=require('fs');
let sd=7;const seed=n=>{sd=n;return ''};const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};const jit=a=>(rnd()-.5)*2*a;
const poly=(p,f,x='')=>P('M'+p.map(q=>q[0].toFixed(2)+' '+q[1].toFixed(2)).join('L')+'Z',f,x);
const pt=(x,y,r,a)=>[x+r*Math.cos(a*Math.PI/180),y+r*Math.sin(a*Math.PI/180)];
const wedge=(x,y,r,a,b,f,xx='')=>{const p=pt(x,y,r,a),q=pt(x,y,r,b);return P(`M${x} ${y}L${p}A${r} ${r} 0 ${b-a>180?1:0} 1 ${q}Z`,f,xx)}; // a->b saat yönü (ekran)
const daisy=(r=12,p='#fff',m=c.y,n=8)=>N(n,i=>{const a=i*360/n;return `<g transform="rotate(${a})"><ellipse cx="0" cy="${-r*.68}" rx="${r*.27}" ry="${r*.4}" fill="${p}" stroke="${K}" stroke-width="${Math.max(1,r/11)}"/></g>`})+`<circle r="${r*.32}" fill="${m}" stroke="${K}" stroke-width="${Math.max(1,r/11)}"/>`;
const tulipHead=(f)=>P('M-15 -14L-8 -4L0 -18L8 -4L15 -14V6Q12 20 0 20Q-12 20 -15 6Z',f);
const D=(x,y,w,h,rx=8)=>R(x,y,w,h,'#fff',rx,'stroke-dasharray="11 9"');
const DL=(a,b,d,e,w=3,s=K)=>L(a,b,d,e,w,s,'stroke-dasharray="10 9"');
const grass=(x,y,w,f='#6DA84F')=>N(Math.floor(w/40),i=>Q(`M${x+i*40+8} ${y}l-4 -10M${x+i*40+10} ${y}v-13M${x+i*40+12} ${y}l5 -9`,2,f));
const clip=(id,shape,b)=>`<clipPath id="${id}">${shape}</clipPath><g clip-path="url(#${id})">${b}</g>`;
const defs=`<defs><pattern id="sb" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="14" height="14" fill="#6BAFE3"/><rect width="4" height="14" fill="#fff"/></pattern><pattern id="dr" width="18" height="18" patternUnits="userSpaceOnUse"><rect width="18" height="18" fill="#E4604F"/><circle cx="5" cy="5" r="2.8" fill="#fff"/><circle cx="14" cy="14" r="2.8" fill="#fff"/></pattern><pattern id="cg" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="16" height="16" fill="#8CCB88"/><path d="M0 0H16M0 0V16" stroke="#2f6b34" stroke-width="2.5"/></pattern><pattern id="pn" width="22" height="22" patternUnits="userSpaceOnUse"><rect width="22" height="22" fill="#fff"/><circle cx="6" cy="6" r="1.8" fill="#777"/><circle cx="17" cy="17" r="1.8" fill="#777"/></pattern></defs>`;
const run=async(set)=>{const only=process.argv.slice(2);const {chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1000,height:1000}});const F=fs.readFileSync(__dirname+'/caveat.ttf').toString('base64');let n=0;
 for(const [k,v] of Object.entries(set)){if(only.length&&!only.some(o=>k.endsWith(o)))continue;const d=`/tmp/w/ciz/${k.split('_')[0]}`;fs.mkdirSync(d,{recursive:true});if(/undefined|NaN/.test(v[2]))console.log('BOZUK',k);
 await p.setContent(`<style>@font-face{font-family:Cav;src:url(data:font/ttf;base64,${F});font-weight:400 700}</style><body style="margin:0"><span style="font-family:Cav;position:absolute;top:-99px">a</span><svg xmlns="http://www.w3.org/2000/svg" width="${v[0]}" height="${v[1]}" style="display:block;background:#fff">${defs}${v[2]}</svg>`);await p.evaluate(()=>document.fonts.ready);
 const o=await p.evaluate(([w,h])=>[...document.querySelectorAll('svg>*:not(defs):not(clipPath)')].map(e=>{const r=e.getBoundingClientRect();return (r.width&&(r.left<-1||r.right>w+1||r.top<-1||r.bottom>h+1))?e.outerHTML.slice(0,90):0}).filter(Boolean).slice(0,3),[v[0],v[1]]);if(o.length)console.log('TAŞMA',k,o);
 await p.locator('svg').screenshot({path:`${d}/${k}_y.png`});n++}
 await b.close();console.log(n)};
module.exports={...M,seed,rnd,jit,poly,pt,wedge,daisy,tulipHead,D,DL,grass,clip,run};

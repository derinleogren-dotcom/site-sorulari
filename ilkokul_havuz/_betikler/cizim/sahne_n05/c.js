const b=require('./b.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta}=b;
const go=(x,y,a,q=a*.14)=>E(x,y,a,q,'#000',0,'opacity=".14"');
const J='#4A5B86';
const C={
 kerem:{stil:'kisa',sac:'#221c1a',giysi:'#4F8FCB',kol:'kisa',altR:J},
 can:{stil:'kisa',sac:'#1f1a18',giysi:'#EE8F3F',cizgi:'#FBE3C0',kol:'kisa',altR:'#8A929B'},
 ece:{stil:'at',sac:'#5B3A26',giysi:'#F08FB0',kol:'kisa',alt:'elbise',altR:'#F08FB0',toka:'#F5C842'},
 ayse:{stil:'kut',sac:'#221c1a',giysi:'#5FA05A',hirka:'#fff',alt:'etek',altR:'#8A5A34'},
 yusuf:{stil:'kisa',sac:'#A8733F',giysi:'#D94B45',altR:J},
 efe:{stil:'dik',sac:'#46342A',giysi:'#5FA552',altR:'#5B6670'},
 elif:{stil:'uzun',sac:'#7B4B2C',giysi:'#FFFFFF',alt:'etek',altR:'#D94B45'},
 defne:{stil:'kivirK',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',alt:'etek',altR:'#5B7FB0'},
 zeynep:{stil:'orgu',sac:'#5B3A26',giysi:'#9A78BE',alt:'elbise',altR:'#9A78BE',toka:'#F5C842'},
 mert:{stil:'kisa',sac:'#46342A',gozluk:1,giysi:'#A9B1B8',altR:J}};
const k=(ad,o)=>kisi({...C[ad],...o});const p=(ad,o)=>parcalar({...C[ad],...o});const n=(ad,o)=>nokta({...C[ad],...o});
const Y='yetiskin';const yt=o=>kisi({yas:Y,...o});const dede={yas:'yasli',stil:'kisa',sac:'#C9CDD1',kas:'#aaa',biyik:1},nine={yas:'yasli',stil:'topuz',sac:'#C9CDD1',kas:'#aaa',gozluk:1};
const all=q=>q.arka+q.govde+q.bas+q.kol;
// n panel
const pan=(W,H,fs,et,o={})=>{const g=10,N=fs.length,ws=o.ws||Array(N).fill((W-g*(N+1))/N),ph=H-(et?62:20);let q=R(0,0,W,H,'#fff',0,0),x=g;fs.forEach((f,i)=>{q+=A.panel(x,10,ws[i],ph,f(ws[i],ph));if(et)q+=T(x+ws[i]/2,H-16,et[i],28);x+=ws[i]+g});return[W,H,q]};
const r3=['1. resim','2. resim','3. resim'],r2=['1. resim','2. resim'];
const kay=(dx,dy,s,z=1)=>`<g transform="translate(${dx},${dy}) scale(${z})">${s}</g>`;
const ses=(x,y,s=1,yon=1,c='#D94B45')=>G(x,y,s,`<g transform="scale(${yon},1)">`+ln('M8,-14Q18,0 8,14M20,-26Q38,0 20,26M32,-38Q58,0 32,38',4.5,c)+'</g>');
// eller cepte değil; levha
const lev=(x,y,w,h,t,s=40)=>RS(x-w/2,y-h/2,w,h,'#fff',5,-3,-3,2.8)+T(x,y+s*.36,t,s);
const L={};
module.exports={...b,go,C,k,p,n,Y,yt,dede,nine,all,pan,r3,r2,kay,ses,lev,J,
 run(L){const s=process.argv[2];const F={};for(const a in L)if(!s||s.split(',').some(z=>a.includes(z)))F[a]=L[a];return b.baski(F,'/tmp/w/ciz/n05/png')}};
// sevinçle bağıran: guler + büyük açık ağız
module.exports.nese=(ad,o)=>{const q={...C[ad],...o,yuz:'guler'},a=nokta(q).agiz,s=o.s||1;return kisi(q)+G(a[0],a[1]-3*s,s,D('M-17,-9Q0,-4 17,-9Q19,22 0,24Q-19,22 -17,-9Z','#8E3B34',2.4)+E(0,16,9,6,'#E0857C',0)+D('M-13,-7Q0,-3 13,-7L11,-2H-11Z','#fff',0))};

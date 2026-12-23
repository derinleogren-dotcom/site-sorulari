const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar}=Q;
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const H=require(D0+'sahne_12/kod/h_.js'),V=require(D0+'sahne_10/kod/hv.js'),N=require(D0+'sahne_01/nes.js'),B=require(D0+'m4d/nes.js'),n3=require(D0+'sahne_03/n.js').n;
// ölçekle, ince konturu sabit tut
const ol=(x,y,k,s,yon=1)=>`<g transform="translate(${x},${y}) scale(${k*yon},${k})">`+s.replace(/stroke-width="([\d.]+)"/g,(m,v)=>+v<=4.6?`stroke-width="${(v/k).toFixed(2)}"`:m)+'</g>';
// çok panelli yerleşim. ps: (W,H)=>svg ; et: etiketler
const pan=(ps,et,o={})=>{const n=ps.length,ko=o.kol||(n==4?2:n),g=n==2?16:12,W=(900-12-(ko-1)*g)/ko,Hh=o.H||({2:460,3:400,4:300}[n]),sat=Math.ceil(n/ko),eh=et?48:12;
 return[900,6+sat*(Hh+eh),R(0,0,900,6+sat*(Hh+eh),'#fff',0,0)+ps.map((p,i)=>{const x=6+(i%ko)*(W+g),y=6+(i/ko|0)*(Hh+eh);return A.panel(x,y,W,Hh,p(W,Hh))+(et?T(x+W/2,y+Hh+36,et[i],28):'')}).join('')]};
const rk=(n,s='')=>[...Array(n)].map((_,i)=>`${i+1}${s}`);
const P=(o,ara='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+ara+p.kol};
const katman=(...os)=>{const p=os.map(parcalar);return{alt:p.map(k=>k.arka+k.govde+k.bas).join(''),kol:p.map(k=>k.kol).join('')}};
const Y='yetiskin';
module.exports={...Q,Q,A,H,V,N,B,N2:B.N2,M:B.M,n3,go,ol,pan,rk,P,katman,Y,OUT:'/tmp/w/ciz/k12/png'};

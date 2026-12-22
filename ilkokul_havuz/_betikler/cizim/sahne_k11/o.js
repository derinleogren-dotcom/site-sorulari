const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(B+'kisi.js'),A=require(B+'arkaplan.js');
const M=require(B+'s4a/nes.js');const N=M.M||M;const X1=require(B+'sahne_01/nes.js');const H2=require(B+'sahne_02/h.js'),H5=require(B+'sahne_05/hay.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta}=Q;
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
const Y='yetiskin';
// yan yana panolar: fns (w,h) → svg; lab: etiketler
const pans=(h,fns,lab,o={})=>{const n=fns.length,g=o.g||12,w=o.w||[],top=6;const tw=900-12-g*(n-1);let x=6,q=R(0,0,900,h+66,'#fff',0,0);fns.forEach((f,i)=>{const W=w.length?w[i]:tw/n;q+=A.panel(x,top,W,h,f(W,h))+(lab?T(x+W/2,top+h+40,lab[i],n>3?26:28):'');x+=W+g});return[900,lab?h+62:h+12,q]};
const res=n=>[...Array(n)].map((_,i)=>`${i+1}. resim`);
const olc=(k,s)=>G(0,0,k,s);
const kz=(o)=>{const p=parcalar(o);return p.arka+p.govde+p.bas+p.kol};
// kulağa telefon: yon 1 sağ el
const telKonus=(o,yon=1,ph,ex={})=>{const n=nokta(o),s=o.s||1,b=n.bas;const h=[b[0]+yon*60*s,b[1]+20*s];const kk=o.durus&&o.yon?(yon==o.yon?'yakin':'uzak'):(yon>0?'sag':'sol');const tel=ph||(()=>RS(-9,-24,18,46,'#3C4654',4,-3,-2,2.2));const p=parcalar({...o,[kk]:{hedef:h,el:'tut',aci:180,k:.97,dirsek:'asagi',nesne:rot(yon*8,tel(),-yon*3,-8),...ex}});return p.arka+p.govde+p.bas+p.kol};
const drone=(x,y,k=1)=>{const pr=(a,b,r)=>ln(`M${a},${b}v-12`,4)+E(a,b-14,r,r*.17,'#DDE3E8',2)+O(a,b-14,2.5,'#3b3b3b',0);return G(x,y,k,limb([[-20,-4],[-52,-14]],5,'#DDE3E8')+limb([[20,-4],[52,-14]],5,'#DDE3E8')+pr(-54,-14,26)+pr(54,-14,26)+ln('M-24,14L-32,34H-44M24,14L32,34H44',4)+S('M-34,2C-34,-16 -18,-20 0,-20C18,-20 34,-16 34,2C34,14 20,18 0,18C-20,18 -34,14 -34,2Z','#fff',-5,-5,2.6,'#CFD6DC')+limb([[-26,8],[-74,14]],6,'#fff')+limb([[26,8],[74,14]],6,'#fff')+pr(-78,12,32)+pr(78,12,32)+ES(0,20,9,8,'#3C4654',-2,-2,2.2)+O(0,21,3.5,'#8CCBEE',1.5)+O(-14,-4,2.6,'#6BAF5B',1.2)+O(14,-4,2.6,'#D94B45',1.2))};
// kırmızı ay
const kizay=(x,y,r)=>D(`M${x+r*.55},${y-r*.72}A${r},${r} 0 1 0 ${x+r*.55},${y+r*.72}A${r*.76},${r*.76} 0 1 1 ${x+r*.55},${y-r*.72}Z`,'#D8232A',0);
const tel=(k=1,ic='#8CCBEE')=>G(0,0,k,RS(-11,-24,22,46,'#3C4654',4,-2,-2,2.2)+R(-8,-20,16,36,ic,1,0));
const tablet=(w,h,ic)=>RS(-w/2-7,-h/2-7,w+14,h+14,'#fff',8,-3,-3)+clip(rr(-w/2,-h/2,w,h,3),ic)+D(rr(-w/2,-h/2,w,h,3),'none',2);
const elma=(x,y,k=1,c='#D94B45')=>G(x,y,k,S('M0,-15C10,-24 26,-16 24,2C22,18 10,24 0,20C-10,24 -22,18 -24,2C-26,-16 -10,-24 0,-15Z',c,-4,-4,2.2)+ln('M0,-14q1,-8 5,-11',2.6,'#6b4526')+D('M4,-20q8,-9 16,-4q-5,8 -16,4Z','#6DB35A',1.6)+D('M-14,-6q2,-6 7,-6',"none",2.4,'#fff'));
const kitapAcik=(x,y,k=1,c='#4F8FCB')=>G(x,y,k,S('M-50,-24Q-24,-34 0,-22Q24,-34 50,-24V18Q24,8 0,20Q-24,8 -50,18Z',c,0,-3)+D('M-45,-28Q-22,-36 0,-24V14Q-22,4 -45,12Z','#fff',2)+D('M45,-28Q22,-36 0,-24V14Q22,4 45,12Z','#fff',2)+ln('M-37,-19Q-22,-24 -9,-17M-37,-9Q-22,-14 -9,-7M37,-19Q22,-24 9,-17M37,-9Q22,-14 9,-7',1.6,'#A9B1B8'));
const teker=(x,y,r,c='#C9CDD1')=>O(x,y,r,'#3b4046')+O(x,y,r*.55,c,2)+O(x,y,r*.16,'#3b3b3b',0);
// eldiven, not kağıdı vb. gerekirse
const bardak=(x,y,k=1,f='#BFE5F7')=>G(x,y,k,D('M-14,-34H14L10,0H-10Z','#fff',2.2)+D('M-12.5,-22H12.5L10,-1H-10Z',f,0)+D('M-14,-34H14L10,0H-10Z','none',2.2));
const yaslik=(w,h)=>'';
// bez/duvar arka: sahne (tiyatro)
const sahne=(w,h,zy,o={})=>{const p=o.perde||'#B93A3A',kk=koy(p,.72);const kd=(x0,x1,a)=>{const n=Math.max(2,Math.round((x1-x0)/30));let q=D(`M${x0},0H${x1}V${zy+18}Q${(x0+x1)/2},${zy+30} ${x0},${zy+18}Z`,p);for(let i=1;i<n;i++){const x=x0+(x1-x0)*i/n;q+=D(`M${x-5},0L${x-3},${zy+22}H${x+5}L${x+4},0Z`,kk,0)+ln(`M${x-5},0L${x-3},${zy+22}`,1.6,kk)}return q};const kw=o.kw||w*.11;let q=R(0,0,w,h,o.arka||'#E9E2D2',0,0)+(o.ic||'')+D(`M0,${zy}H${w}V${h}H0Z`,o.zemin||'#C6935A')+ln([1,2,3,4].map(i=>`M0,${zy+(h-zy)*(i/5)**1.3}H${w}`).join(''),1.7,koy(o.zemin||'#C6935A',.82))+(o.ust===0?'':'');q+=(o.perdesiz?'':kd(0,kw)+kd(w-kw,w));const n=Math.round(w/75);if(!o.perdesiz){for(let i=0;i<n;i++)q+=S(`M${i*w/n},-4H${(i+1)*w/n}V${h*.05}Q${(i+.5)*w/n},${h*.12} ${i*w/n},${h*.05}Z`,p,-3,-4)}return q};
const basArka=(x,y,s,o)=>kisi({x,y,s,arkadan:1,golge:false,...o});
let iz=0;const izole=s=>{const p='z'+(++iz)+'_';return s.replace(/id="([^"]+)"/g,(m,a)=>`id="${p}${a}"`).replace(/url\(#([^)]+)\)/g,(m,a)=>`url(#${p}${a})`)};
const At=(c)=>izole(require(B+'sahne_21/d.js').at(c)),kediUyku=(...a)=>izole(require(B+'sahne_19/h.js').h.kediUyku(...a));
const solgun=(w,h,k=.24)=>R(0,0,w,h,'#E0B46A',0,0,`opacity="${k}"`);
const TK={yas:'yetiskin'};
// yürüyen deve (sağa), ayaklar y=0
const deve=(yuk=0,f='#D9A25F')=>{const bc=(a,b,c,q)=>D(`M${a-9},-84L${b-6},-44L${c-6},-6H${c+10}L${b+7},-44L${a+11},-84Z`,q,2.4)+D(`M${c-8},-6H${c+13}V0H${c-9}Z`,koy(q,.6),2);const y=['#C0504A','#4F8FCB','#6BAF5B','#E0A32E'][yuk%4];return go(0,0,100,8)+bc(-56,-50,-66,koy(f,.8))+bc(44,54,44,koy(f,.8))+ln('M-84,-120Q-100,-100 -92,-76',5)+ln('M-84,-120Q-100,-100 -92,-76',2.4,f)+S('M-80,-90C-92,-132 -60,-146 -40,-148C-28,-184 16,-184 26,-148C44,-146 58,-138 64,-128C80,-130 86,-160 88,-186C88,-206 102,-214 116,-212L140,-202C150,-196 146,-186 134,-184L116,-182C118,-150 116,-110 86,-92C60,-74 -50,-70 -80,-90Z',f,-6,-6)+D('M98,-210L94,-224L106,-214Z',f,2.2)+O(114,-202,3,'#2a2220',0)+ln('M126,-190Q134,-188 140,-191',2)+ln('M112,-212L116,-184M116,-198H138',2.4,'#8E3B34')+bc(-68,-80,-70,f)+bc(56,50,66,f)+S('M-42,-150Q-8,-186 30,-150L36,-108Q-6,-98 -50,-108Z',y,-4,-3)+ln('M-46,-124Q-6,-114 34,-124M-48,-116Q-6,-106 36,-116',2.4,'#F5E3B0')+(yuk%2?limb([[-52,-160],[42,-160]],15,'#B9553F')+ln('M-46,-167v14M-38,-167v14M32,-167v14M24,-167v14',2.4,'#F5E3B0')+limb([[-46,-140],[36,-140]],15,'#5F7FA8')+ln('M-40,-147v14M-32,-147v14M26,-147v14M18,-147v14',2.4,'#F5E3B0'):cuval(-30,-108,.62)+cuval(16,-106,.62))};
const cuval=(x,y,k=1,f='#D9BE8C')=>G(x,y,k,S('M-34,0C-46,-20 -40,-54 -22,-62L-28,-78Q0,-86 26,-78L20,-62C40,-52 46,-20 34,0Q0,8 -34,0Z',f,-6,-4)+ln('M-22,-62Q0,-54 20,-62',4,'#8A5A34')+ln('M-18,-40q4,16 0,30M14,-42q-4,16 2,30',1.8,koy(f,.7)));
const dalgaL=(w,y0,y1,n=16)=>ln([...Array(n)].map((_,i)=>`M${(i*137)%(w-30)},${y0+(i*29)%(y1-y0)}q10,-7 20,0t20,0`).join(''),2.4,'#fff');
module.exports={izole,At,kediUyku,solgun,deve,cuval,dalgaL,...Q,A,N,N1:X1.N||X1,H2,H5,go,Y,pans,res,olc,kz,telKonus,drone,kizay,tel,tablet,elma,kitapAcik,teker,bardak,sahne,basArka,
 bas(L){const s=process.argv[2];return Q.baski(L,'/tmp/w/ciz/k11/png',s)}};

const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(D0+'kisi.js'),A=require(D0+'arkaplan.js');
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta}=Q;
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');const J=(...a)=>a.join('');
const dz=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');
const N1=require(D0+'sahne_01/nes.js'),N=N1.N||N1;
// masa arkasında oturanlar/duranlar: gövde, masa+üstü, kollar
const masali=(ks,masa,ust='')=>{const p=ks.map(parcalar);return p.map(k=>k.arka+k.govde+k.bas).join('')+masa+ust+p.map(k=>k.kol).join('')};
const arka=(x,y,s,o)=>{const t=Q.sanArka(x,y,s,o.san),p=parcalar({x,y,s,durus:'oturArka',...o});return t.arka+p.arka+p.govde+p.bas+t.on+p.kol};
const serit=(w,y,h,l,sz=30)=>R(0,y,w,h-y,'#fff',0,0)+ln(`M0,${y}H${w}`)+l.map(([x,t])=>T(x,y+(h-y)/2+sz*.36,t,sz)).join('');
const paneller=(n,W,H,ps,l,g=16,sz=28)=>{const w=n*W+(n+1)*g;return[w,H+64,R(0,0,w,H+64,'#fff',0,0)+ps.map((p,i)=>A.panel(g+i*(W+g),8,W,H,p)+T(g+i*(W+g)+W/2,H+46,l[i],sz)).join('')]};
const testi=(x,y,k=1,c='#B9693A')=>G(x,y,k,go(0,0,44,6)+ln('M20,-108C62,-112 66,-66 40,-54',13)+ln('M20,-108C62,-112 66,-66 40,-54',8,c)+S('M-20,-122H20L14,-98C16,-86 46,-76 46,-44C46,-18 30,-6 24,0H-24C-30,-6 -46,-18 -46,-44C-46,-76 -16,-86 -14,-98Z',c)+S('M-24,-128H24V-118H-24Z',c,-3,-2)+ln('M-45,-52Q0,-40 45,-52M-42,-62Q0,-50 42,-62',2.2,koy(c,.65)));
const kil=(x,y,k=1,c='#9C7B62')=>G(x,y,k,go(0,0,52,6)+S('M-52,0C-62,-20 -44,-34 -34,-36C-28,-58 4,-62 16,-46C40,-48 58,-22 50,0Q0,6 -52,0Z',c,-7,-5)+ln('M-30,-22q10,-8 22,-2M6,-34q10,-2 14,8M-8,-10q14,6 26,-2',2.2,koy(c,.7)));
const cark=(x,y,k=1,ust='kase',c='#9C7B62')=>G(x,y,k,go(0,0,66,7)+RS(-60,-14,120,14,'#7A828A',3)+RS(-12,-34,24,22,'#5B6670',2)+ES(0,-38,62,13,'#B9BEC4',-3,-3)+ES(0,-41,52,9,'#D5DBE0',0,-1,2)+(ust=='kase'?S('M-34,-82C-36,-60 -24,-46 -16,-42H16C24,-46 36,-60 34,-82Z',c,-5,-2)+E(0,-82,34,9,koy(c,.7))+ln('M-31,-68Q0,-58 31,-68M-24,-56Q0,-48 24,-56',2,koy(c,.7)):ust));
const kitap=(x,y,w,h,c,ic='')=>S(rr(x,y,w,h,4),c,-4,-3)+ln(`M${x+w*.1},${y}v${h}`,2.2,koy(c,.65))+ic;
const kagit=(x,y,w,d,e=12,f='#fff')=>D(`M${x-w/2+e},${y}H${x+w/2-e}L${x+w/2},${y+d}H${x-w/2}Z`,f,2.2);
const fidan=0;
module.exports={Q,A,N,...Q,go,J,dz,masali,arka,serit,paneller,testi,kil,cark,kitap,kagit};

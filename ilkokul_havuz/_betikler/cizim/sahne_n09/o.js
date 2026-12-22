const Z0=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_k15/o.js');
const Q=Z0,{A,X,go,D0}=Z0;const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,scal,kisi,nokta}=Q;
const parcalar=Q.parcalar;
const H={};
H.tum=o=>{const p=parcalar(o);return p.arka+p.govde+p.bas+p.kol};
// önden görünen sırada oturan çocuk. x orta, y zemin
H.on=(o,x,y,s=.8,ust='',w=170)=>{const p=parcalar({golge:false,...o,x,y:y+4*s,s,durus:'otur',otur:92});return G(x,y-14*s,s,A.sanOn(0,0,.95,'#B97F48'))+p.arka+p.govde+p.bas+G(x,y,s,A.sira(0,0,w,118,o.sr||'#DDB074'))+(ust?G(x,y-120*s,s,ust):'')+p.kol};
// yandan sırada oturan; yon 1 sağa bakar
H.yan=(o,x,y,s=.8,yon=1,ust='')=>{const p=parcalar({x,y,s,durus:'oturYan',otur:96,yon,golge:false,uzak:{hedef:[x+yon*92*s,y-172*s]},yakin:{hedef:[x+yon*104*s,y-166*s]},...o});
 const dx=x+yon*122*s;const m=go(dx,y+2,66*s,8*s)+RS(dx-50*s,y-150*s,9*s,150*s,'#7A828A',1,-3,0)+RS(dx+41*s,y-150*s,9*s,150*s,'#7A828A',1,-3,0)+RS(dx-50*s,y-138*s,100*s,24*s,koy('#DDB074',.86),2)+D(`M${dx-52*s},${y-172*s}H${dx+52*s}L${dx+62*s},${y-156*s}H${dx-62*s}Z`,'#DDB074')+RS(dx-62*s,y-157*s,124*s,10*s,koy('#DDB074',.9),2);
 return go(x,y+2,60*s,8*s)+A.sanYan(x-yon*4*s,y,s*.98,'#B97F48',yon)+p.arka+p.govde+p.bas+m+(ust?G(dx,y-160*s,s,ust):'')+p.kol};
// sahne kaydırma+ölçek
H.kr=(svg,dx=0,k=1,dy=0)=>`<g transform="translate(${-dx},${-dy}) scale(${k})">${svg}</g>`;
H.mik=(k=1)=>G(0,0,k,RS(-5,-6,10,40,'#33393e',4,-2,0)+ES(0,-16,11,13,'#9AA3AB',-3,-3)+ln('M-9,-20H9M-10,-13H10M-4,-27V-5M4,-27V-5',1.2,'#59626B')+R(-8,-6,16,6,'#33393e',2,1.6));
H.kitapA=(k=1,c='#4F8FCB')=>G(0,0,k,D('M-46,-22H46V30H-46Z',c,2.2)+D('M-42,-25Q-20,-32 0,-23Q20,-32 42,-25V25Q20,18 0,27Q-20,18 -42,25Z','#fff',2)+ln('M0,-23V27',1.8)+ln([-14,-5,4,13].map(y=>`M-35,${y-1}q14,-4 28,2M7,${y+1}q14,-6 28,-2`).join(''),2,'#B4BDC4'));
// okurken tutulan kitabın dış kapağı (bize dönük)
H.kapak=(k=1,c='#F5C842',ic='')=>G(0,0,k,D('M-44,-34L-40,-40H40L44,-34','#fff',2)+S('M-46,-34Q-22,-40 0,-33Q22,-40 46,-34V28Q22,22 0,30Q-22,22 -46,28Z',c,-3,-3)+ln('M0,-33V30',2,koy(c,.7))+ic);
H.kagit=(k=1,n=5,w=48,h=62)=>G(0,0,k,S(rr(-w/2,-h/2,w,h,2),'#fff',-2,-2,2.2,'#E3E8EB')+ln([...Array(n)].map((_,i)=>`M${-w/2+7},${-h/2+11+i*(h-18)/n}q${w*.2},-3 ${w*.36},0t${w*(i%2?.2:.34)},0`).join(''),2.2,'#A9B1B8'));
H.balon=(x,y,rx,ry,tx,ty,ic)=>D(`M${x-14},${y+ry-8}L${tx},${ty}L${x+16},${y+ry-9}Z`,'#fff')+E(x,y,rx,ry,'#fff')+D(`M${x-12},${y+ry-9}L${tx},${ty-5}L${x+14},${y+ry-10}V${y+ry-18}H${x-12}Z`,'#fff',0)+ic;
H.top=(x,y,r,c='#F5C842')=>ES(x,y,r,r,c,-r*.2,-r*.2)+ln(`M${x-r*.9},${y-r*.3}Q${x},${y+r*.3} ${x+r*.9},${y-r*.3}`,2.2,koy(c,.65));
H.sac=[];
H.yet={yas:'yetiskin'};H.nine={yas:'yasli',stil:'topuz',sac:'#C9CDD1',kas:'#aaa'};
H.masaY=(x,y,w,h,c='#C98F52',d=26)=>go(x,y+2,w/2+4,9)+[-1,1].map(a=>RS(x+a*(w/2-22)-8,y-h+10,16,h-10,koy(c,.88),2,-3,0)).join('')+D(`M${x-w/2+d},${y-h-d}H${x+w/2-d}L${x+w/2},${y-h}H${x-w/2}Z`,c)+RS(x-w/2,y-h,w,14,koy(c,.88),2);
H.L={};
H.kosu=L=>{const sec=process.argv.slice(2);const P=Object.fromEntries(Object.entries(L).filter(([k])=>!sec.length||sec.some(s=>k.includes(s))));
 Q.baski(P,__dirname+'/png').then(()=>{require('child_process').execFileSync('python3',['-I','-c',`
import sys
from PIL import Image
ks=sys.argv[1:]
for b in range(0,len(ks),6):
  W=[Image.open('${__dirname}/png/'+k+'.png').convert('RGB') for k in ks[b:b+6]]
  W=[w.resize((800,int(w.height*800/w.width))) for w in W]
  rows=[W[i:i+2] for i in range(0,len(W),2)]
  H=sum(max(w.height for w in r)+12 for r in rows)
  o=Image.new('RGB',(1612 if len(W)>1 else 800,H),(255,0,255));y=0
  for r in rows:
    for i,w in enumerate(r): o.paste(w,(i*812,y))
    y+=max(w.height for w in r)+12
  o.save('${__dirname}/t/s%d.jpg'%(b//6),quality=88)`,...Object.keys(P)]);console.log(Object.keys(P).join(' | '))})};
module.exports={...Z0,Q,H,parcalar};
H.agiz=(o,k=1,l=0)=>{const n=nokta(o),s=(o.s||1)*k,a=n.agiz;return G(a[0]+l,a[1]+3*s,s,E(0,-1,15,13,o.ten||'#F8D3AE',0)+D('M-13,-7Q0,-12 13,-7Q14,14 0,15Q-14,14 -13,-7Z','#8C2F2A',2.2)+D('M-9,-7Q0,-10 9,-7L8,-3H-8Z','#fff',0)+D('M-7,9Q0,3 7,9Q3,14 0,14Q-3,14 -7,9Z','#E9807A',0))};
H.ters=(o,ek='')=>`<g transform="translate(${2*o.x},0) scale(-1,1)">${kisi(o)}${ek}</g>`;
H.matkap=(x,y,k=1,yn=1)=>`<g transform="translate(${x},${y}) scale(${k*yn},${k})">`+S('M-7,-70H7L4,-14L0,0L-4,-14Z','#9AA3AB',-2,0)+S('M-20,-176H20V-100L12,-70H-12L-20,-100Z','#F2A93B',-6,-3)+ln('M-20,-150H20M-20,-122H20',2.4,'#B87418')+RS(-56,-196,112,20,'#4B535B',9,0,-4)+'</g>';
H.toz=(x,y,k=1)=>G(x,y,k,[[-60,0,22],[-34,-14,26],[0,-6,20],[34,-16,26],[62,0,20],[0,8,26]].map(([a,b,r])=>O(a,b,r,'#D9D2C4',2)).join('')+E(0,14,76,14,'#D9D2C4',0)+[[-84,-34],[-54,-52],[52,-54],[88,-30]].map(a=>S(`M${a[0]-6},${a[1]}l5,-8l8,4l-3,9Z`,'#8D949B',-1,-1,1.8)).join(''));
H.isci=(x,y,s,yn=1,ek={})=>{const o={x,y,s,yas:'yetiskin',durus:'ayakta',govde:'yan',yon:yn,stil:'kisa',giysi:'#4F6F9A',yelek:'#EE8F3F',serit:'#F5E27A',baret:'#F5C842',altR:'#4B5563',ayakTip:'bot',ayakkabi:'#6b4a3a',yuz:'zor',goz:'acik',don:.3,ly:.4,eg:6,eldiven:'#C98F52',golge:false,...ek};const mx=x+yn*92*s;const p=parcalar({...o,yakin:{hedef:[mx+yn*-34*s,y-266*s],el:'tut',aci:yn*-90},uzak:{hedef:[mx+yn*36*s,y-270*s],el:'tut',aci:yn*-90}});const b=nokta(o).bas;
 return go(x,y+2,60*s,8*s)+p.arka+p.govde+p.bas+S(rr(b[0]-yn*46*s-13*s,b[1]-16*s,26*s,42*s,11*s),'#D94B45',-2,-2)+H.matkap(mx,y-6*s,1.38*s,yn)+p.kol+H.toz(mx,y+2,s*1.2)};
H.acikK=(x,y,k=1,c='#4F8FCB')=>G(x,y,k,D('M-62,2L-50,-26H50L62,2Z',c,2.2)+D('M-56,-2L-46,-27Q-22,-36 0,-26Q22,-36 46,-27L56,-2Q28,-12 0,-1Q-28,-12 -56,-2Z','#fff',2)+ln('M0,-26V-1',1.8)+ln('M-40,-22q16,-5 32,0M-43,-15q17,-5 34,0M-46,-8q18,-5 36,0M8,-22q16,-5 32,0M9,-15q17,-5 34,0M10,-8q18,-5 36,0',1.8,'#B4BDC4'));

const B=require('./b.js');const{X,A,Q,N,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,scal,kisi,parcalar,nokta,go,F,YET,YAS}=B;const Y={};
Y.ITF={meslek:'itfaiyeci',palto:'#D0453C',altR:'#8E2F2A',serit:'#F2D83B'};Y.MED={yas:'yetiskin',giysi:'#D0453C',altR:'#8E2F2A',serit:'#F2D83B',ayakkabi:'#22262E'};
const m_=q=>q.yas&&q.yas!='cocuk'?1.3:1;
Y.kolTut=(q,a=-1)=>{const s=(q.s||1)*m_(q),{x,y}=q;const k1={hedef:[x+a*12*s,y-50*s]},k2={hedef:[x+a*62*s,y-100*s],el:'kavra',aci:-a*60,dirsek:'asagi'};return kisi({durus:'bagdas',yuz:'aci',...q,...(a<0?{sol:k1,sag:k2}:{sag:k1,sol:k2})})};
Y.ayakTut=q=>{const s=q.s||1,v=q.yon||1;return kisi({durus:'uzunOtur',yuz:'aci',eg:18,diz:[[60,-60],[70,-70]],ayak:[[130,0],[120,0]],...q,yon:v,yakin:{hedef:[q.x+v*119*s,q.y-37*s]},uzak:{hedef:[q.x+v*131*s,q.y-37*s]}})};
Y.dizTut=q=>{const s=q.s||1,v=q.yon||1;return kisi({durus:'uzunOtur',yuz:'aci',eg:8,diz:[[74,-26],[48,-62]],ayak:[[148,-12],[88,0]],...q,yon:v,yakin:{hedef:[q.x+v*62*s,q.y-64*s],el:'kavra'},uzak:{hedef:[q.x+v*60*s,q.y-48*s]}})};
Y.bis=(x,y,k=1,c='#D94B45',o={})=>{const r=36;const tk=(a,p)=>(p?D(`M${a-34},-30A34,34 0 1 1 ${a+34},-30Q${a+40},-2 ${a+20},0H${a-20}Q${a-40},-2 ${a-34},-30Z`,'none',7):O(a,-r,34,'none',7))+ln([0,45,90,135].map(g=>{const u=Math.cos(g/57.3)*(p?26:31),v=Math.sin(g/57.3)*(p?26:31);return`M${a-u},${-r-v}L${a+u},${-r+v}`}).join(''),1.4,'#8d969e')+O(a,-r,5,'#C9CDD1',2);const cr='M-58,-36L-24,-96L36,-92L0,-34L-24,-96M-58,-36L0,-34M60,-36L34,-112';
 return `<g transform="translate(${x},${y}) ${o.don||''} scale(${k*(o.yon||1)},${k})">`+(o.don?'':go(0,1,96,7))+tk(-58)+tk(60,o.patlak)+ln(cr,9.5)+ln(cr,5.5,c)+ln('M-24,-96L-28,-108',6)+S('M-46,-112Q-28,-120 -8,-110Q-26,-102 -46,-106Z','#4b3a2c',-1,-1)+ln('M34,-112L20,-120M34,-112L46,-122',6)+O(0,-34,8,'#C9CDD1',2.4)+ln('M0,-34L10,-20M4,-20h14',4)+'</g>'};
// yerde yatan bisiklet (perspektif bastırılmış)
Y.bisYat=(x,y,k,c,yon=1)=>go(x,y-14,100*k,12*k)+Y.bis(x,y,k,c,{yon,don:'skewX(-28) scale(1,.52)'});
Y.telsiz=(k=1)=>G(0,0,k,ln('M-6,-26V-48',5)+RS(-11,-28,22,50,'#3C4654',4,-2,-2,2.2)+R(-6,-20,12,10,'#A9D3B8',1,1.4)+ln('M-5,-3h10M-5,3h10',1.8,'#8B949C'));
Y.heli=(x,y,k=1,yon=1)=>F(x,y,k,yon,ln('M0,-54V-70',6)+E(0,-72,120,5,'#59626B',1.8)+S('M-40,-20L-150,-34L-158,-62L-144,-64L-130,-44L-30,-50Z','#D94B45',0,-4)+E(-152,-48,5,24,'#8B949C',1.8)+S('M-58,-10C-64,-50 -30,-56 6,-54C48,-52 70,-24 72,-6C60,14 -40,16 -58,-10Z','#D94B45',-4,-5)+D('M16,-44C42,-42 56,-24 60,-10H16Z','#CFEAF7',2.2)+RS(-30,-40,34,26,'#CFEAF7',4)+ln('M-30,8L-36,28M28,10L34,28M-56,28H56',4,'#3b3b3b'));
Y.su=(x,y,h,w=30)=>D(`M${x-8},${y}H${x+8}C${x+w},${y+h*.5} ${x+w*1.2},${y+h*.8} ${x+w*1.3},${y+h}H${x-w*1.3}C${x-w*1.2},${y+h*.8} ${x-w},${y+h*.5} ${x-8},${y}Z`,'#8CCBEE',2)+ln(`M${x-4},${y+14}Q${x-w*.7},${y+h*.6} ${x-w*.7},${y+h*.9}M${x},${y+20}V${y+h*.9}M${x+4},${y+14}Q${x+w*.7},${y+h*.6} ${x+w*.7},${y+h*.9}`,2,'#fff');
Y.kus=(x,y,k=1)=>G(x,y,k,ln('M-18,-8Q-8,-14 0,0Q8,-14 18,-8',3.4));
Y.karo=(w,h,zy,d,z)=>A.duvar(w,h,zy,d,z,{zemin:'karo'});
Y.kir_=(x,y,k)=>G(x,y,k,D('M-22,0L-16,-26L-4,-8L2,-32L12,-10L20,-22L24,0Q0,8 -22,0Z','#D8EFF8',2)+E(0,2,22,6,'#BFE0EE',2)+[[-46,6,20],[-34,-10,-30],[40,8,60],[34,-8,10],[54,-2,-20],[-58,-4,70]].map(([a,b,r])=>rot(r,D('M-7,6L0,-8L8,5Z','#D8EFF8',1.8),a,b)).join(''));
module.exports={...B,Y,ITF:Y.ITF,MED:Y.MED};

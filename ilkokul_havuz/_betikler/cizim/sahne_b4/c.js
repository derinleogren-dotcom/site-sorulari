const B=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/sahne_n03/y.js');
const{X,A,Q,N,K,D,R,E,O,G,T,ln,rot,koy,clip,S,rr,RS,ES,limb,kisi,parcalar,nokta,go,F}=B;const C={};
C.dz=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');const dz=C.dz;
// karakterler
C.ECE={stil:'at',giysi:'#E98BB0',alt:'elbise'};C.KER={stil:'kisa',giysi:'#4F8FCB',sac:'#3b2a20'};C.AYS={stil:'kut',giysi:'#5FA552',hirka:'#fff',sac:'#3b2a20',altR:'#59626B'};
C.DEF={stil:'kivir',giysi:'#F5C842',alt:'elbise'};C.ELI={stil:'kut',giysi:'#9A78BE',alt:'elbise'};C.CAN={stil:'dik',giysi:'#F5C842',kol:'kisa'};C.YUS={stil:'yan',giysi:'#D94B45',sac:'#B07A45'};C.EFE={stil:'kivirK',giysi:'#5FA552'};C.MER={stil:'kisa',giysi:'#FDFDFB',cizgi:'#4F6FB0'};C.ZEY={stil:'orgu',giysi:'#5AA6A6'};
C.BABA={yas:'yetiskin',giysi:'#FDFDFB',yaka:'gomlek',stil:'kisa',altR:'#4A5F86'};C.ANNE={yas:'yetiskin',giysi:'#EE8F3F',stil:'uzun',altR:'#59626B'};C.NINE={yas:'yasli',sac:'#C9CDD1',kas:'#aaa',stil:'topuz',giysi:'#7A6FA8',alt:'etek',altR:'#59626B'};C.DEDE={yas:'yasli',sac:'#E3E6E8',kas:'#aaa',biyik:1,stil:'kisa',giysi:'#8A9A6A',yelek:'#7B5B3A',altR:'#59626B'};C.DAYI={yas:'yetiskin',giysi:'#C0504A',ekose:'#7B2F2B',sakal:1,stil:'kisa',altR:'#4A5F86'};C.ABLA={yas:'yetiskin',k:1,stil:'orgu',giysi:'#5AA6A6',altR:'#4A5F86'};C.OGR={yas:'yetiskin',giysi:'#9BA3AA',yaka:'v',stil:'topuz',altR:'#3f4a5a'};
// lambalar: y taban
C.isA=(x,y,k,on,H=150)=>{const c={k:['#E03A32','#5b3b3a'],s:['#F5C233','#5e5538'],y:['#3FB24F','#36503a']};return G(x,y,k,go(0,0,22,5)+RS(-6,-H,12,H,'#8B949C',1,-3,0)+RS(-29,-H-150,58,154,'#33393f',10,-4,-4)+['k','s','y'].map((a,i)=>O(0,-H-124+i*49,20,on==a?c[a][0]:c[a][1],2.4)).join(''))};
C.adam=(d,f)=>O(0,-19,5.5,f,0)+(d?ln('M0,-12V4M0,2L-9,18M0,2L7,10L6,19M0,-9L-9,0M0,-9L9,-1',5.4,f):ln('M0,-12V4M-3,2V19M3,2V19M0,-10L-7,2M0,-10L7,2',5.4,f));
C.isY=(x,y,k,on,H=150)=>G(x,y,k,go(0,0,22,5)+RS(-6,-H,12,H,'#8B949C',1,-3,0)+RS(-33,-H-126,66,130,'#33393f',9,-4,-4)+[['k',0,'#E03A32'],['y',1,'#3FB24F']].map(([a,i,f])=>O(0,-H-95+i*60,26,on=='bos'?'#fff':'#1d2124',2.2)+G(0,-H-95+i*60,1,C.adam(i,on=='bos'?'#fff':on==a?f:'#4a5157').replace(/^/,on=='bos'?G(0,0,1,C.adam(i,'#3a3a3a').replace(/stroke-width="[\d.]+"/g,'stroke-width="9"')+O(0,-19,7.5,'#3a3a3a',0)):''))).join(''));
// yandan yol üstünde geçit
C.gec=(x,y0,y1,w,n=5)=>{const h=(y1-y0)/n;return dz(n,i=>R(x-w/2,y0+h*(i+.22),w,h*.56,'#fff',0,1.4))};
// yandan sokak
C.sk=(o={})=>{const h=o.h||600,z=o.z||270,y0=o.y0||320,y1=o.y1||450;return R(0,0,900,h,o.gok||'#CDEBFA',0,0)+(o.gunes?A.gunes(800,70,38):'')+(o.bulut==0?'':A.bulut(160,64,.9)+A.bulut(620,88,.7))+(o.tepe?A.tepe(900,z-22,h,'#93C98A',30)+R(0,z-2,900,h,'#A5D286',0,0):'')+(o.arka||'')+R(-5,z,910,y0-z,o.kal||'#D6D0C6',0,2.2)+R(-5,y0,910,y1-y0,o.yol||'#80868C',0,2.4)+(o.cizgi==0?'':ln(dz(9,i=>`M${20+i*110},${(y0+y1)/2}h58`),5,'#fff'))+R(-5,y0-4,910,8,'#F4F1EA',0,1.8)+R(-5,y1,910,h-y1+5,o.on||'#D6D0C6',0,2.2)+R(-5,y1-4,910,10,'#F4F1EA',0,1.8)+(o.on?'':ln(dz(9,i=>`M${i*115},${y1+8}l-22,${h-y1}`)+`M0,${(y1+h)/2+10}H900`,1.6,'#BDB5A8'))};
// derinliğe giden yol (önde geçit y a..b)
C.der=(o={})=>{const h=600,u=230,L=y=>390-(y-u)*(o.lk||.62),Rr=y=>510+(y-u)*(o.rk||.62),a=o.a||450,b=o.b||530;return R(0,0,900,h,o.gok||'#CDEBFA',0,0)+A.bulut(450,60,.8)+A.tepe(900,u-14,h,'#93C98A',14)+(o.arka||'')+D(`M-5,${u+16}H${L(u+16)}L${L(605)},605H-5Z`,'#D6D0C6',2.2)+D(`M905,${u+16}H${Rr(u+16)}L${Rr(605)},605H905Z`,'#D6D0C6',2.2)+D(`M${L(u)},${u}H${Rr(u)}L${Rr(605)},605H${L(605)}Z`,'#80868C',2.4)+D(`M${L(u)},${u}L${L(605)},605h-12L${L(u)-5},${u}ZM${Rr(u)},${u}L${Rr(605)},605h12L${Rr(u)+5},${u}Z`,'#F4F1EA',1.6)+[.05,.2,.4].map(t=>{const y=u+t*370;return D(`M${448-t*8},${y}h${4+t*14}l3,${20+t*40}h${-10-t*14}Z`,'#fff',0)}).join('')+(o.gec==0?'':dz(9,i=>{const f=(i+.25)/9,g=(i+.75)/9,p=(t,y)=>L(y)+t*(Rr(y)-L(y));return D(`M${p(f,a)},${a}L${p(g,a)},${a}L${p(g,b)},${b}L${p(f,b)},${b}Z`,'#fff',1.6)})+(o.dur?D(`M${L(a-26)+6},${a-26}H${Rr(a-26)-6}l5,9H${L(a-17)+6}Z`,'#fff',0):''))};
C.KISI=(o,...e)=>kisi(Object.assign({},...e,o));const kk=C.KISI;
// el ele, ikisi önden: a yetişkin b çocuk; dx ekrandaki çocuk yönü
C.ele=(a,b)=>{const v=b.x>a.x?1:-1,d=118*(((a.s||1)+(b.s||1))/2);const sa=a.s||1,sb=b.s||1;b={...b,x:a.x+v*160*sa};const h=[a.x+v*88*sa,a.y-222*sa],p=v>0?'sag':'sol',q=v>0?'sol':'sag';return kisi({...b,[q]:{hedef:h,el:'tut',dirsek:'asagi'}})+kisi({...a,[p]:{hedef:h,el:'tut'}});};
C.apt=(x,y,k=62,f='#F0C5A8',t=2)=>A.apart(x,y,150,3,2,{f,kh:k});
C.pan=(fs,h,o)=>X.yaz(fs,h,o||['1. resim','2. resim','3. resim'].slice(0,fs.length));
C.pan2=(f1,f2,h=440)=>N.p2(f1,f2,h,['1. resim','2. resim']);
C.kem=(x,y,k,s=1)=>G(x,y,k,ln(`M${-34*s},-44L${30*s},46M-40,46H40`,13)+ln(`M${-34*s},-44L${30*s},46M-40,46H40`,8,'#4b535b')+RS(20*s-9,36,20,16,'#D94B45',3,0,0,2));
C.bas=L=>Q.baski(L,'/tmp/w/ciz/b4/png',process.argv[2]);
module.exports={...B,...C,C,kk};
// ek parçalar
C.kosan=(f='#fff',k=1)=>G(0,0,k,O(12,-30,8,f,0)+ln('M6,-18L-4,6L14,16L8,36M-4,6L-16,20L-34,18M6,-16L22,-6L32,-14M4,-16L-12,-14L-20,0',9,f));
C.cikis=(x,y,k)=>G(x,y,k,RS(-70,-46,140,92,'#2E9E57',6)+R(14,-34,38,68,'#fff',0,0)+G(-14,2,.86,C.kosan()));
C.duman=(x,y,k,f)=>X.dumanK(x,y,k,f);
C.zil=(x,y,k=1)=>G(x,y,k,O(0,0,22,'#D94B45')+O(0,0,8,'#F4C7C4',2)+RS(-5,20,10,12,'#8B949C',1)+ln('M-34,-14Q-42,0 -34,14M34,-14Q42,0 34,14M-44,-20Q-56,0 -44,20M44,-20Q56,0 44,20',3,'#D94B45'));
C.alarm=(x,y,k=1)=>G(x,y,k,S('M-20,0V-16C-20,-38 20,-38 20,-16V0Z','#E03A32',-3,-3)+RS(-26,0,52,10,'#59626B',2)+ln('M-34,-20L-50,-28M34,-20L50,-28M0,-46V-62M-24,-38L-34,-52M24,-38L34,-52',4,'#E03A32'));
C.MED={yas:'yetiskin',giysi:'#EE7A2F',altR:'#EE7A2F',serit:'#F5F1E6'};C.KUR={yas:'yetiskin',giysi:'#EE7A2F',altR:'#EE7A2F',serit:'#F5F1E6',baret:'#fff'};
C.lamba=(x,y,a=0,k=1)=>rot(a,ln('M0,0V70',4)+S('M-34,104C-30,74 -14,68 0,68C14,68 30,74 34,104Z','#F5C842',-3,-3)+E(0,104,34,7,'#FBE9A0',2.2),x,y,k)+(a?ln(`M${x-70},${y+60}q-14,18 -6,38M${x+70},${y+60}q14,18 6,38`,3.4,'#8B949C'):'');
C.fener=(x,y,k=1)=>G(x,y,k,RS(-52,-26,64,26,'#F5C842',4)+S('M12,-28L36,-38V12L12,2Z','#F5C842',-2,-3)+R(34,-38,8,50,'#CFEAF7',2,2.4)+RS(-34,-32,18,8,'#D94B45',2,0,0,2));
C.duduk=(x,y,k=1)=>G(x,y,k,ln('M-30,-6C-70,-30 -80,20 -40,16C-10,12 -50,-50 -4,-40',4)+S('M0,0A24,24 0 1 1 -4,-34H44V-14H20Q18,-2 8,2Z','#EE7A2F',-3,-3)+O(-6,-12,8,'#3b3b3b',0)+R(6,-36,12,8,'#3b3b3b',1,1));
C.su=(x,y,k=1)=>G(x,y,k,S('M-24,0V-74Q-24,-90 -10,-98V-112H10V-98Q24,-90 24,-74V0Z','#BFE5F7',-3,-3)+R(-24,-66,48,34,'#4F8FCB',0,2)+ln('M-10,-46q5,-6 10,0t10,0',3,'#fff')+RS(-12,-126,24,15,'#4F8FCB',3));
module.exports=Object.assign(module.exports,C);

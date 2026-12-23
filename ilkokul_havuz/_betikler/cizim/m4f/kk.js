const g=require('./og.js');const {K,C,R,O,E,D,G,T,ln,pat}=g;const Wd=require('./w.json');
const tw=(t,s)=>[...t].reduce((a,c)=>a+(Wd[c]||.7),0)*s;
const B0='#222';
// ortalı levha
const et=(x,y,t,s=30,f='#fff',o={})=>{const w=o.w||tw(t,s)+s*1.1,h=o.h||s*1.7;return R(x-w/2,y-h/2,w,h,f,o.r??8,3)+T(x,y+s*.36,t,s,'middle',o.c||B0)};
// ipli fiyat etiketi (delik solda)
const fiy=(x,y,t,s=30,f='#FFF3C4')=>{const w=tw(t,s)+s*1.5,h=s*1.7,l=x-w/2,r=x+w/2;return D(`M${l},${y}L${l+h*.42},${y-h/2}H${r}V${y+h/2}H${l+h*.42}Z`,f)+O(l+h*.38,y,s*.15,'#fff',2.5)+T(x+s*.35,y+s*.36,t,s)};
// ölçü oku
const olcu=(x1,y1,x2,y2,t,o={})=>{const a=Math.atan2(y2-y1,x2-x1),c=o.c||'#B8322D',u=Math.cos(a),v=Math.sin(a),h=o.h||16;const bas=(x,y,k)=>D(`M${x},${y}L${x+k*(u*h)-v*h*.5},${y+k*(v*h)+u*h*.5}L${x+k*(u*h)+v*h*.5},${y+k*(v*h)-u*h*.5}Z`,c,1.5,c);
 const e=o.e??20;const uc=(x,y)=>ln(`M${x-v*e},${y+u*e}L${x+v*e},${y-u*e}`,3,c);const s=o.s||30;const mx=(x1+x2)/2,my=(y1+y2)/2;
 let r=uc(x1,y1)+uc(x2,y2)+ln(`M${x1+u*h*.8},${y1+v*h*.8}L${x2-u*h*.8},${y2-v*h*.8}`,3.5,c)+bas(x1,y1,1)+bas(x2,y2,-1);
 if(t){const w=tw(t,s)+16;if(o.yan)r+=T(mx+o.yan,my+s*.36,t,s,o.yan>0?'start':'end');else r+=o.ust?T(mx,my+o.ust,t,s):R(mx-w/2,my-s*.7,w,s*1.4,o.bg||'#fff',0,0)+T(mx,my+s*.36,t,s)}return r};
// ---- para: şematik, gerçek banknot deseni yok
const PR={5:['#D9B48F','#F6E9DA','nokta'],10:['#E58A84','#FBE3E0','cizgi'],20:['#8CC17C','#E4F2DE','yatay'],50:['#F0A95C','#FCEBD5','dik'],100:['#7FAFDB','#E0ECF7','nokta'],200:['#B696CF','#EFE6F6','cizgi']};
const para=(x,y,v,w=150)=>{const h=w*.5,[a,b]=PR[v],s=w*.21,t=v+' ₺';const k=w/150;return R(x,y,w,h,a,5*k,3)+R(x+8*k,y+8*k,w-16*k,h-16*k,b,3*k,2)+T(x+w/2,y+h/2+s*.36,t,s)+[[18,18],[132,57]].map(p=>D(`M${x+p[0]*k-5},${y+p[1]*k}l5,-5l5,5l-5,5Z`,a,1.5)).join('')};
const pw=150;
const mad=(x,y,v,k=1)=>{const o={1:[50,'#E0B84C','#E9ECEF','1','₺'],50:[46,'#CDD2D7','#EBCB6B','50','kr'],25:[42,'#D9A94B','#F0D68E','25','kr'],10:[38,'#C98F4E','#E8C08C','10','kr']}[v];const r=o[0]*k;return O(x,y,r,o[1],3)+O(x,y,r*.8,o[2],2)+(v==1?T(x,y+r*.27,'1 ₺',r*.74):T(x,y+r*.12,o[3],r*.66)+T(x,y+r*.62,o[4],r*.54))};
// yedi parçalı rakam
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
const yedi=(x,y,h,t,c='#1d2b1f')=>{const w=h*.5,k=h*.12;let X=x,s='';const q={a:[0,0,1,0],b:[1,0,1,1],c:[1,1,1,2],d:[0,2,1,2],e:[0,1,0,2],f:[0,0,0,1],g:[0,1,1,1]};
 for(const ch of t){if(ch==':'){s+=R(X,y+h*.25,k,k,c,0,0)+R(X,y+h*.65,k,k,c,0,0);X+=k+h*.17;continue}
 for(const z of SEG[ch]){const[a,b,d,e]=q[z];const u=.12*k;const hz=b==e;s+=`<path d="M${X+a*w+(hz?k*.45:0)},${y+b*h/2+(hz?0:k*.45)}L${X+d*w-(hz?k*.45:0)},${y+e*h/2-(hz?0:k*.45)}" stroke="${c}" stroke-width="${k}" stroke-linecap="round" fill="none"/>`}X+=w+h*.2}return s};
const yw=(h,t)=>[...t].reduce((a,c)=>a+(c==':'?h*.29:h*.7),0)-h*.2;
const lcd=(x,y,w,h,t,dh=h*.55,f='#CFE3C6')=>R(x-w/2,y-h/2,w,h,f,8,3)+yedi(x-yw(dh,t)/2,y-dh/2,dh,t);
// terazi: orta (x,y)=zemin; e: +sol aşağı px; sol/sag: kefe üstü 0,0 taban ortası
const terazi=(x,y,e,sol,sag,o={})=>{const L=o.l||230,H=o.h||300,f=o.f||C.mav,pw=o.pw||130,dr=o.d||150;const kefe=(cx,cy,ic)=>ln(`M${cx},${cy}L${cx-pw},${cy+dr}M${cx},${cy}L${cx+pw},${cy+dr}`,2.5,'#666')+G(cx,cy+dr,1,ic)+D(`M${cx-pw-12},${cy+dr}H${cx+pw+12}Q${cx+pw-10},${cy+dr+34} ${cx},${cy+dr+34}Q${cx-pw+10},${cy+dr+34} ${cx-pw-12},${cy+dr}Z`,'#D3D8DD');
 const yt=y-H;return D(`M${x-90},${y}Q${x-80},${y-26} ${x-24},${y-30}H${x+24}Q${x+80},${y-26} ${x+90},${y}Z`,f)+R(x-10,yt,20,H-28,f)+kefe(x-L,yt+e,sol)+kefe(x+L,yt-e,sag)+D(`M${x-L},${yt+e-7}L${x},${yt-11}L${x+L},${yt-e-7}V${yt-e+7}L${x},${yt+11}L${x-L},${yt+e+7}Z`,f)+O(x,yt,17,C.sar)+O(x-L,yt+e,7,'#fff')+O(x+L,yt-e,7,'#fff')};
const agir=(x,y,t,w=104,h=74,f='#AEB6BE')=>R(x-13,y-h-22,26,16,f,6)+R(x-6,y-h-8,12,10,f,0)+D(`M${x-w/2+10},${y-h}H${x+w/2-10}Q${x+w/2-2},${y-h} ${x+w/2},${y-h+10}V${y}H${x-w/2}V${y-h+10}Q${x-w/2+2},${y-h} ${x-w/2+10},${y-h}Z`,f)+T(x,y-h/2+11,t,28);
const masa=(y,w=900,h=44,f='#DDB27F')=>R(-5,y,w+10,h,f)+ln(`M40,${y+15}H${w*.3}M${w*.42},${y+29}H${w*.74}M${w*.7},${y+13}H${w*.94}`,2,'#B98B55');
const ayaklimasa=(x1,x2,y,yb,f='#C98F52')=>R(x1+22,y+10,20,yb-y-10,f)+R(x2-42,y+10,20,yb-y-10,f)+R(x1,y,x2-x1,22,f,4);
const defter=(x,y,w,h,sat,o={})=>{const s=o.s||32,g=o.g||60,t=o.t||64;let r=R(x,y,w,h,o.f||'#FFFEF8',8,3);for(let i=0;y+t+14+i*g<y+h-10;i++)r+=ln(`M${x+8},${y+t+14+i*g}H${x+w-8}`,1.8,'#A9CBE8');r+=ln(`M${x+56},${y+4}V${y+h-4}`,2,'#E9A0A0');if(o.sp)for(let i=0;y+30+i*46<y+h-14;i++)r+=O(x+20,y+30+i*46,7,'#fff',2)+ln(`M${x+20},${y+30+i*46}H${x-12}`,4,'#888');sat.forEach((l,i)=>r+=T(x+74,y+t+i*g,l,s,'start','#26417a'));return r};
const kagit=(x,y,w,h,sat,o={})=>R(x,y,w,h,o.f||'#fff',o.r??5,3)+sat.map((l,i)=>T(o.a?x+w/2:x+(o.px||26),y+(o.t||54)+i*(o.g||54),l,o.s||30,o.a||'start')).join('');
const kron=(x,y,s,t,o={})=>G(x,y,s,(o.ip?ln('M-20,-150C-70,-230 60,-250 20,-150',7,'#444'):'')+R(-14,-150,28,30,'#8d97a3',4)+R(-24,-166,48,20,o.b||C.kir,6)+`<g transform="rotate(38)">`+R(-12,-142,24,24,o.b||C.kir,5)+'</g>'+(o.kare?R(-125,-122,250,226,o.f||C.mav,44,4):O(0,0,128,o.f||C.sar,4)+O(0,0,108,'#fff',3))+(o.kare?lcd(0,-22,204,112,t,66)+O(-60,68,17,C.kir)+O(60,68,17,C.yes):lcd(0,-4,176,84,t,54)));
// nesneler
const topac=(f=C.kir,f2=C.sar)=>R(-8,-100,16,34,'#C98F52',5)+D('M-70,-52Q-74,-70 -40,-70H40Q74,-70 70,-52Q56,-6 6,30L0,46L-6,30Q-56,-6 -70,-52Z','#D9A25F')+D('M-68,-46H68Q62,-28 48,-14H-48Q-62,-28 -68,-46Z',f)+D('M-36,-2H36Q24,14 12,24H-12Q-24,14 -36,-2Z',f2);
const kutu=(w,h,f,o={})=>{const d=o.d??Math.min(w,h)*.22;return D(`M0,${-h}L${d},${-h-d*.7}H${w+d}L${w},${-h}Z`,o.u||f)+D(`M${w},0V${-h}L${w+d},${-h-d*.7}V${-d*.7}Z`,o.y||f)+R(0,-h,w,h,f,0)+(o.bant?R(w/2-14,-h,28,h*.24,'#F0DDB4',0,2)+D(`M${w/2-14},${-h}l${d},${-d*.7}h28l${-d},${d*.7}Z`,'#F0DDB4',2):'')};
const nar=(r=50,f='#C8433F')=>G(0,-r,r/50,D('M-14,-44L-20,-66L-6,-56L0,-70L6,-56L20,-66L14,-44Z',f)+O(0,0,50,f)+D('M-30,-10Q-28,-28 -14,-34','none',4,'#F2A9A0'));
const ayva=(r=50)=>G(0,-r,r/50,ln('M0,-46Q2,-60 12,-68',6,C.kes)+D('M4,-58Q22,-76 42,-62Q26,-46 4,-58Z',C.yes,2.5)+D('M0,-48C20,-58 34,-34 38,-18C62,6 46,50 14,48Q0,42 -14,48C-46,50 -62,6 -38,-18C-34,-34 -20,-58 0,-48Z','#F3D34A')+ln('M-28,2q-4,14 6,26',4,'#fff'));
const kapi=(x,y,w,h,f='#C98F52')=>R(x-14,y-h-14,w+28,h+14,'#EADBC0',0)+R(x,y-h,w,h,f,0)+R(x+w*.16,y-h*.92,w*.68,h*.36,'#D9A86C',3)+R(x+w*.16,y-h*.46,w*.68,h*.38,'#D9A86C',3)+O(x+w*.88,y-h*.5,9,C.sar);
const tezgah=(x,y,w,h,f)=>R(x,y-h,w,h,'#D9A86C',0)+D(`M${x-14},${y-h}H${x+w+14}V${y-h+30}${[...Array(8)].map((_,i)=>`q${-(w+28)/16},22 ${-(w+28)/8},0`).join('')}Z`,f);
const tente=(x,y,w,h,f)=>{const n=8,q=w/n;let s='';for(let i=0;i<n;i++)s+=D(`M${x+i*q},${y}h${q}v${h}a${q/2},${q/3} 0 0 1 ${-q},0Z`,i%2?'#fff':f);return s};
const kumbara=(f='#E9A3AE')=>E(0,-62,84,58,f)+R(-54,-20,24,24,f,5)+R(30,-20,24,24,f,5)+R(-50,-22,100,14,f,0,0)+D('M-60,-104L-74,-132L-40,-116Z',f)+E(-84,-62,17,22,'#D98695')+O(-88,-68,3,'#333',0)+O(-88,-56,3,'#333',0)+O(-52,-78,5,'#222',0)+R(-20,-122,44,8,'#444',3,0)+ln('M82,-72q22,-4 14,-22q-10,-10 -12,6',5,'#C06E7E');
const zarf=(x,y,w,h,f)=>R(x,y,w,h,f,5)+ln(`M${x+3},${y+h-3}L${x+w*.4},${y+h*.5}M${x+w-3},${y+h-3}L${x+w*.6},${y+h*.5}`,2.5)+D(`M${x+2},${y+2}L${x+w/2},${y+h*.6}L${x+w-2},${y+2}Z`,f);
const makas=(x,y,s=1,a=0,f=C.kir)=>`<g transform="translate(${x},${y}) rotate(${a}) scale(${s})">`+D('M-3,6L-22,-62L-12,-60L8,2Z','#D3D8DD',2.5)+D('M3,6L22,-62L12,-60L-8,2Z','#D3D8DD',2.5)+E(-15,28,12,18,'none',2,'')+E(-15,28,12,18,'none',0,`stroke="${f}" stroke-width="8"`)+E(15,28,12,18,'none',0,`stroke="${f}" stroke-width="8"`)+O(0,2,3.5,'#444',0)+'</g>';
const araba=(f=C.kir)=>D('M-78,-16V-40Q-78,-48 -68,-50L-46,-52L-28,-80Q-24,-86 -16,-86H22Q30,-86 36,-80L56,-54L74,-48Q82,-46 82,-36V-16Z',f)+D('M-34,-54L-20,-76H-2V-54ZM6,-54V-76H22L40,-54Z',C.su,2.5)+[-44,44].map(a=>O(a,-16,17,'#444')+O(a,-16,7,'#ddd',2)).join('')+R(74,-42,8,10,C.sar,2,2);
const ekmek=()=>D('M-96,0Q-116,-60 -60,-72Q0,-92 60,-72Q116,-60 96,0Z','#D99A4E')+[-46,-10,26].map(a=>ln(`M${a},-62q18,14 22,34`,5,'#F6DDB0')).join('');
module.exports={...g,tw,et,fiy,olcu,para,mad,yedi,lcd,terazi,agir,masa,ayaklimasa,defter,kagit,kron,topac,kutu,nar,ayva,kapi,tezgah,tente,kumbara,zarf,makas,araba,ekmek};

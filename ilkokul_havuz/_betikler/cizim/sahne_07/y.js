const Bz='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const k=require(Bz+'sahne_06/kod/k.js'),s=require(Bz+'sahne_06/kod/s.js').s,l=require(Bz+'sahne_01/lib.js'),N=require(Bz+'sahne_01/nes.js'),H=require(Bz+'sahne_02/h.js'),OO=require(Bz+'sahne_02/o.js'),p2=require(Bz+'sahne_02/p.js'),L6=require(Bz+'sahne_06/kod/lib.js');
const{K,C,dark,D,L,rp,ep,B,BR,BE,R,O,G,clip,T,rnd,golge,bulut,gunes,agac,cam,ot,cicek,cali,pen,kapi,cati,tepeler,BL}=l;const P=k.P;
const dz=(n,f)=>[...Array(n)].map((_,i)=>f(i)).join('');
const Y={};
// kişiler
const KS={kerem:{sac:'#2E2622',stil:'kisa',giysi:'#4F8FCB',kol:'kisa',alt:'#46618F'},can:{sac:'#2E2622',stil:'dik',giysi:'#EE8F3F',cizgi:'#FBE3C0',kol:'kisa',alt:'#8A929B'},zeynep:{sac:'#5B3A26',stil:'orgu',kuma:'elbise',giysi:'#9A78BE',corap:'#fff',toka:'#F5C842'},ayse:{sac:'#2E2622',stil:'kut',giysi:'#5FA05A',hirka:'#fff',kuma:'etek',alt:'#8A5A2B'},ece:{sac:'#5B3A26',stil:'at',kuma:'elbise',giysi:'#EE9BB0',kol:'kisa',toka:'#D94B45'},yusuf:{sac:'#B07C46',stil:'kisa',giysi:'#D94B45',alt:'#46618F'},defne:{sac:'#6B4226',stil:'kivirK',giysi:'#F5C842',kol:'kisa',kuma:'etek',alt:'#5577A8'},mert:{sac:'#4A3426',stil:'yan',giysi:'#A9B0B7',alt:'#46618F',gozluk:1}};
Y.kis=(ad,x,y,sc,o={})=>P(x,y,sc,{...KS[ad],...o,...(o.a?{a:o.a.map((q,i)=>q&&q.h&&q.b===undefined?{...q,b:i?-1:1}:q)}:{})});
// taş dokusu
const tas=(x,y,w,h,f,sd=1,rh=16,bw=28)=>{const r=rnd(sd*7919+13);let z='';for(let j=0;j*rh<h;j++){let a=x-r()*bw;while(a<x+w){const b=bw*(.7+r()*.7),q=r();z+=R(a+1,y+j*rh+1,b-2,rh-2,q>.75?dark(f,.88):q<.2?dark(f,1.06>1?.95:1):f,3.5,1.3,dark(f,.62));a+=b}}return z};
const yos=(l_)=>l_.map(([x,y,s=1])=>G(x,y,s,D('M-14,0C-18,-8 -8,-12 -4,-7C0,-14 10,-12 9,-5C18,-6 18,2 12,3C4,8 -10,7 -14,0Z','#7BAA58',1.6,'#4d7436'))).join('');
Y.tas=tas;Y.yos=yos;
const kayaPar=(x,y,s=1,f='#A9A59B')=>G(x,y,s,B('M-34,0C-42,-12 -30,-30 -14,-32C2,-40 26,-32 32,-16C40,-8 38,0 34,0Z',f)+L('M-12,-28L-4,-16L-12,-6M14,-26L18,-14',1.8,dark(f,.62)));
Y.kaya=kayaPar;
const saz=(x,y,s=1)=>G(x,y,s,L('M-14,0Q-16,-30 -24,-48M-6,0V-62M4,0Q6,-34 2,-56M12,0Q16,-26 24,-44',3,'#4E8A3E')+BR(-9,-74,7,22,'#7A4B2A',3,{w:1.8})+BR(-1,-68,7,20,'#7A4B2A',3,{w:1.8}));
Y.saz=saz;
Y.gok=(w,h,f='#CDE9F7')=>R(-5,-5,w+10,h+10,f,0,0);
Y.dag=(x,y,w,h,f='#9AA9B5',kar=1,sx=1)=>G(x,y,1,B(`M${-w/2},0L${-w*.3},${-h*.5}L${-w*.2},${-h*.46}L0,${-h}L${w*.14},${-h*.7}L${w*.22},${-h*.72}L${w*.38},${-h*.3}L${w/2},0Z`,f,{dx:w*.09,dy:0})+(kar?D(`M0,${-h}L${w*.14},${-h*.7}L${w*.09},${-h*.6}L${w*.03},${-h*.7}L${-w*.03},${-h*.58}L${-w*.08},${-h*.68}L${-w*.13},${-h*.65}Z`,'#fff',2.2):''),0,sx);
const dalga=(x,y,w,h,sd=3,c='#D4EEF9')=>{const r=rnd(sd*101);return dz(Math.round(w*h/2600)+2,()=>{const a=x+r()*(w-30),b=y+r()*h;return L(`M${a},${b}q7,-6 14,0t14,0`,2.2,c)})};
Y.dalga=dalga;
// --- doğa sahneleri (panel içi)
Y.selale=(w,h,o={})=>{const cx=o.cx??w/2,fw=o.fw||64,ty=o.ty||h*.24,py=o.py||h*.74,f=o.f||'#A39F97',r=rnd(o.sd||5);
 let z=o.gok===0?'':Y.gok(w,h,o.g);z+=o.arka||bulut(w*.25,h*.1,.55)+gunes(w-40,40,17);
 const sp=(o.s||1);const e=[cx-fw/2,cx+fw/2];
 // arka ağaçlar
 z+=(o.ag||[[.1,.5],[.24,.4],[.86,.52]]).map(([a,b])=>(o.agf||cam)(a*w,ty+8,b*sp)).join('');
 const cat=()=>dz(o.cat||22,()=>{const a=r()*w,b=ty+30+r()*(py-ty-50);return L(`M${a},${b}l${-8+r()*8},${12+r()*12}l${6+r()*10},${8+r()*10}`,1.9,dark(f,.68))});
 const cl=`M-5,${ty+6}L${w*.12},${ty-4}L${e[0]-34},${ty+4}L${e[0]-8},${ty+2}L${e[0]+4},${ty+12}H${e[1]-4}L${e[1]+10},${ty+2}L${e[1]+40},${ty-6}L${w+5},${ty+4}V${py+30}H-5Z`;
 z+=B(cl,f,{dx:0,dy:0,ic:B(`M-5,${ty}L${e[0]-46},${ty+30}L${e[0]-30},${(ty+py)/2}L${e[0]-54},${py}V${py+40}H-5Z`,dark(f,.92),{dx:0,dy:0,w:2,c:dark(f,.6)})+B(`M${w+5},${ty}L${e[1]+50},${ty+36}L${e[1]+30},${(ty+py)/2+20}L${e[1]+58},${py}V${py+40}H${w+5}Z`,dark(f,.86),{dx:0,dy:0,w:2,c:dark(f,.6)})+cat()});
 // çim örtüsü
 for(const[a,b]of[[-8,e[0]-4],[e[1]+4,w+8]]){let d=`M${a},${ty-10}Q${(a+b)/2},${ty-22} ${b},${ty-4}`;const m=5;for(let i=0;i<=m;i++){const x=b+(a-b)*i/m;d+=`L${x},${ty+8+(i%2)*10}`}z+=B(d+'Z','#7DB65C',{dx:3,dy:3})}
 const S=fw*.18;const fl=`M${e[0]},${ty-2}Q${cx},${ty-14} ${e[1]},${ty-2}C${e[1]+4},${ty+40} ${e[1]+S},${py-60} ${e[1]+S},${py+8}H${e[0]-S}C${e[0]-S},${py-60} ${e[0]-4},${ty+40} ${e[0]},${ty-2}Z`;
 z+=B(fl,'#EAF7FD',{k:'#A9D8EE',dx:fw*.16,dy:0,ic:dz(7,i=>{const x=e[0]+fw*(i+.6)/7,q=(x-cx)*.35;return L(`M${x},${ty+8+r()*24}C${x},${ty+60} ${x+q},${py-70} ${x+q},${py-14-r()*40}`,i%2?3:4.5,i%2?'#6FB7DF':'#A9D8EE')})});
 z+=B(`M-5,${py+14}C${w*.12},${py} ${w*.3},${py+2} ${cx},${py}C${w*.7},${py+2} ${w*.88},${py-2} ${w+5},${py+12}V${h+5}H-5Z`,'#6FB7DF',{dx:0,dy:0,ic:dalga(0,py+26,w,h-py-34,o.sd||2)});
 z+=dz(7,i=>{const x=e[0]-S-8+(fw+2*S+16)*i/6;return O(x,py+6+(i%2)*6,13,10,'#fff',2,'#8fb9cd')})+R(e[0]-S-4,py+6,fw+2*S+8,8,'#fff',0,0);
 z+=(o.kaya||[[w*.12,py+30,1],[w*.88,py+34,1.1],[w*.27,py+18,.6]]).map(q=>kayaPar(q[0],q[1],q[2],dark(f,1))).join('');
 return z+D(`M-5,${h-20}Q${w*.2},${h-44} ${w*.42},${h-14}T${w+5},${h-26}V${h+5}H-5Z`,'#8CC46C',2.4)+(o.on||ot(w*.18,h-14,1)+ot(w*.85,h-12,1))};
Y.magara=(w,h,o={})=>{const cx=o.cx??w/2,a=o.a||w*.33,yy=o.y||h*.84,HH=o.H||h*.42,f=o.f||'#B5A48C',r=rnd(o.sd||9);let z=Y.gok(w,h,o.g)+(o.arka||bulut(w*.75,h*.1,.55)+gunes(38,40,17))+tepeler(w,h*.52,h*.3,'#A3CF85',o.sd||4);
 const t=yy-HH*1.62;const hd=`M-8,${yy+6}C${-w*.02},${yy-HH*.8} ${w*.06},${t+HH*.5} ${w*.2},${t+HH*.32}C${w*.28},${t+4} ${w*.4},${t-8} ${w*.52},${t}C${w*.68},${t+2} ${w*.78},${t+HH*.16} ${w*.84},${t+HH*.4}C${w*.96},${t+HH*.62} ${w*1.02},${yy-HH*.6} ${w+8},${yy+6}Z`;
 z+=B(hd,f,{dx:10,dy:0,ic:dz(26,()=>{const x=r()*w,y=t+20+r()*(yy-t-30);return L(`M${x},${y}l${8+r()*12},${-6+r()*8}l${4+r()*8},${8+r()*12}`,1.9,dark(f,.68))})})+clip(hd,D(`M-10,${t-20}H${w+10}V${t+HH*.3}${dz(9,i=>`q${-(w+20)/18},${16+(i%3)*4} ${-(w+20)/9},${[-6,-10,-8,-4,2,6,10,16,20][i]}`)}V${t-20}Z`,'#7DB65C',0));
 z+=D(hd);
 const ag=`M${cx-a},${yy}C${cx-a*1.12},${yy-HH*.5} ${cx-a*.72},${yy-HH*.98} ${cx-a*.2},${yy-HH}C${cx+a*.3},${yy-HH*1.04} ${cx+a*.86},${yy-HH*.8} ${cx+a},${yy}Z`;
 const TOP=x=>{const u=(x-cx)/a;return yy-HH*Math.pow(Math.max(0,1-Math.pow(Math.abs(u),2.4)),.55)};
 let ic=D(ag,'#2E2A2C',0)+D(`M${cx-a*.2},${yy}C${cx-a*.34},${yy-HH*.3} ${cx-a*.02},${yy-HH*.62} ${cx+a*.3},${yy-HH*.56}C${cx+a*.66},${yy-HH*.5} ${cx+a*.72},${yy-HH*.2} ${cx+a*.66},${yy}Z`,'#171416',0)+L(`M${cx-a*.86},${yy-HH*.3}l${a*.12},${-HH*.12}M${cx-a*.7},${yy-HH*.12}l${a*.16},${-HH*.08}`,2.2,'#5b524e');
 z+=clip(ag,ic);const st=o.sark||[[-.56,.26],[-.36,.42],[-.16,.22],[.06,.5],[.27,.27],[.5,.38]];
 z+=clip(ag,st.map(([u,q])=>{const x=cx+u*a,b=a*(.05+q*.09),y0=TOP(x)-14;return B(`M${x-b},${y0}C${x-b*.7},${y0+HH*q*.5} ${x-b*.2},${y0+HH*q*.8} ${x},${y0+HH*q+14}C${x+b*.2},${y0+HH*q*.8} ${x+b*.7},${y0+HH*q*.5} ${x+b},${y0}Z`,'#D3C096',{dx:3,dy:0,w:2})}).join('')+[[-.56,.2],[-.4,.1],[.42,.26],[.6,.13]].map(([u,q])=>{const x=cx+u*a,b=a*.1;return B(`M${x-b},${yy+4}Q${x-b*.2},${yy-HH*q*.6} ${x},${yy-HH*q}Q${x+b*.2},${yy-HH*q*.6} ${x+b},${yy+4}Z`,'#C2AE85',{dx:3,dy:0,w:2})}).join(''))+D(ag,'none',3.2);
 z+=D(`M-5,${yy-2}Q${w*.3},${yy-10} ${w*.5},${yy}T${w+5},${yy-4}V${h+5}H-5Z`,'#8CC46C',2.4)+D(`M${cx-a*.5},${yy}H${cx+a*.5}Q${cx+a*.7},${(yy+h)/2} ${cx+a*.95},${h+5}H${cx-a*.8}Q${cx-a*.4},${(yy+h)/2} ${cx-a*.5},${yy}Z`,'#DCC79A',2.2);
 return z+(o.on||kayaPar(w*.1,yy+20,.8,f)+cali(w*.9,yy+16,.6)+ot(w*.12,h-14)+ot(w*.86,h-10))};
Y.gol=(w,h,o={})=>{const hy=o.hy||h*.46;let z=Y.gok(w,h,o.g)+(o.arka||gunes(42,42,17)+bulut(w*.7,h*.09,.6));z+=(o.dag||[[.2,.7,.3,'#9FB0BD'],[.75,.8,.36,'#8D9DAA']]).map(([x,a,b,f])=>Y.dag(x*w,hy+4,a*w,b*h,f,o.kar??1)).join('');
 z+=o.tepe?tepeler(w,hy+6,30,o.tepe,o.sd||3):'';z+=(o.ag||[.06,.18,.82,.94]).map((x,i)=>cam(x*w,hy+10+(i%2)*6,.5+(i%2)*.12)).join('');z+=D(`M-5,${hy+6}Q${w*.4},${hy-8} ${w+5},${hy+6}V${h+5}H-5Z`,'#9BCB78',2.4);
 const g=o.gol||`M${w*.1},${h*.62}C${w*.14},${h*.53} ${w*.3},${h*.57} ${w*.4},${h*.52}C${w*.54},${h*.49} ${w*.62},${h*.56} ${w*.76},${h*.53}C${w*.94},${h*.52} ${w*.98},${h*.64} ${w*.9},${h*.7}C${w*.98},${h*.8} ${w*.78},${h*.88} ${w*.62},${h*.84}C${w*.46},${h*.92} ${w*.3},${h*.88} ${w*.24},${h*.81}C${w*.04},${h*.82} ${w*.02},${h*.68} ${w*.1},${h*.62}Z`;
 z+=D(g,'#E8D9AC',2.4)+G(w*.03,h*.02,.94,B(g,o.su||'#6FB7DF',{dx:0,dy:-6,k:'#57A3CF',ic:dalga(w*.15,h*.58,w*.68,h*.24,o.sd||6)}));
 return z+(o.on||kayaPar(w*.17,h*.86,.7)+kayaPar(w*.27,h*.89,.45)+saz(w*.86,h*.84,.8)+cam(w*.09,h*.98,.62)+ot(w*.4,h-10)+ot(w*.6,h-8))};
Y.nehir=(w,h,o={})=>{const f=[`M${w*.47},${h*.42}C${w*.3},${h*.5} ${w*.7},${h*.53} ${w*.6},${h*.61}C${w*.5},${h*.69} ${w*.14},${h*.7} ${w*.2},${h*.83}C${w*.24},${h*.92} ${w*.4},${h*.96} ${w*.42},${h+5}H${w*.95}C${w*.92},${h*.9} ${w*.56},${h*.86} ${w*.62},${h*.79}C${w*.68},${h*.72} ${w*.95},${h*.68} ${w*.84},${h*.58}C${w*.76},${h*.51} ${w*.46},${h*.5} ${w*.53},${h*.42}Z`][0];
 return Y.gok(w,h)+bulut(w*.3,h*.1,.55)+B(`M-5,${h*.5}C${w*.1},${h*.2} ${w*.34},${h*.24} ${w*.5},${h*.43}V${h}H-5Z`,'#86BD68',{dx:8,dy:0})+B(`M${w+5},${h*.46}C${w*.9},${h*.16} ${w*.66},${h*.24} ${w*.48},${h*.43}V${h}H${w+5}Z`,'#79B05C',{dx:8,dy:0})+D(`M-5,${h*.48}Q${w*.3},${h*.4} ${w*.5},${h*.425}T${w+5},${h*.47}V${h+5}H-5Z`,'#A3CF85',2.4)+B(f,'#6FB7DF',{dx:5,dy:0,k:'#4F9BCB',ic:dalga(w*.2,h*.58,w*.55,h*.38,8)})+[[.1,.6,.42],[.28,.58,.34],[.93,.64,.45],[.1,.82,.6],[.86,.84,.62]].map(([a,b,c])=>agac(a*w,b*h,c*.9)).join('')+cali(w*.1,h*.97,.6)+ot(w*.3,h*.94)};
// --- yapılar (taban ortası 0,0)
Y.kopru=(x,y,s,o={})=>{const f=o.f||'#C2B59B',q=o.r||58,u=o.u||74,W=o.w||200,t=o.t||104;const top=`M${-W},-28C${-W*.6},-34 ${-W*.35},${-t*.72} ${-W*.16},${-t*.93}Q0,${-t*1.07} ${W*.16},${-t*.93}C${W*.35},${-t*.72} ${W*.6},-34 ${W},-28`;const d=top+`V18H${q}V0C${q},${-u*1.34} ${-q},${-u*1.34} ${-q},0V18H${-W}Z`;
 let v='';for(let i=0;i<=12;i++){const a=Math.PI*i/12,c=Math.cos(a),n=Math.sin(a);v+=L(`M${q*c},${-u*n}L${(q+15)*c},${-(u+13)*n}`,1.8,dark(f,.6))}
 return G(x,y,s,B(d,f,{dx:0,dy:0,ic:tas(-W,-t*1.1,2*W,t*1.1+20,f,o.sd||3,15,26)})+D(`M${-q-15},18V0C${-q-15},${-(u+13)*1.34} ${q+15},${-(u+13)*1.34} ${q+15},0V18H${q}V0C${q},${-u*1.34} ${-q},${-u*1.34} ${-q},0V18Z`,dark(f,1)=='x'?f:'#D3C7AE',2.2)+v+L(top,9,K)+L(top,5,dark(f,.92))+yos(o.yos||[[-120,-20,1],[-80,10,.8],[96,-34,1],[130,4,.9],[30,-86,.6]])+L('M-104,-10l8,8l-4,8M92,-8l6,10',1.8,dark(f,.5)))};
Y.kule=(x,y,s,o={})=>{const f=o.f||'#CDB890';return G(x,y,s,BR(-52,-14,104,14,dark(f,.85),0)+BR(-40,-150,80,136,f,0,{dx:16,dy:0,ic:tas(-40,-150,80,136,f,5,15,24)})+BR(-46,-160,92,11,dark(f,.9),0)+BR(-36,-226,72,66,f,0,{dx:14,dy:0,ic:tas(-36,-226,72,66,f,8,15,24)})+BE(0,-193,25,25,'#FDFBF2',{dx:3,dy:3})+O(0,-193,20,20,'none',1.6)+dz(12,i=>{const a=i*30/57.3;return L(`M${18*Math.sin(a)},${-193-18*Math.cos(a)}L${14.5*Math.sin(a)},${-193-14.5*Math.cos(a)}`,2)})+L('M0,-193V-206M0,-193L9,-188',3)+BR(-42,-236,84,11,dark(f,.9),0)+[-24,0,24].map(q=>D(`M${q-8},-236V-262Q${q},-272 ${q+8},-262V-236Z`,'#4a4038',2)).join('')+D('M-34,-236V-276H34V-236','none',2.6)+BR(-36,-278,72,11,f,0)+B('M-44,-278Q-20,-292 0,-330Q20,-292 44,-278Z','#8C6A54',{dx:9,dy:0})+L('M0,-330V-346',3.4)+D('M-14,-14V-46Q0,-62 14,-46V-14Z','#6B4A32',2.4)+L('M0,-54V-14',1.8)+D('M-7,-92V-112Q0,-120 7,-112V-92Z','#4a4038',2)+yos([[-30,-24,.8],[28,-60,.6],[-24,-140,.5]])+L('M22,-130l-6,12l5,10',1.8,dark(f,.5)))};
Y.hamam=(x,y,s,o={})=>{const f=o.f||'#D0BE9C',ku='#93A3AE';const kb=(X,Yy,r)=>BR(X-r*.94,Yy-14,r*1.88,15,f,0,{ic:tas(X-r,Yy-14,2*r,15,f,X+99,15,20)})+B(`M${X-r},${Yy-14}C${X-r},${Yy-14-r*1.22} ${X+r},${Yy-14-r*1.22} ${X+r},${Yy-14}Z`,ku,{dx:r*.2,dy:0})+[[-.5,-.35],[0,-.3],[.5,-.35],[-.26,-.62],[.26,-.62]].map(q=>O(X+q[0]*r,Yy-14+q[1]*r,r*.085,r*.085,'#E9F6FC',1.7)).join('')+L(`M${X},${Yy-14-r*.915}v-11`,3.4)+O(X,Yy-28-r*.915,3,3,'#E0B84A',1.6);
 const cm=(X)=>o.kirik?D(`M${X-15},-34V-62Q${X},-80 ${X+15},-62V-34Z`,'#3E4650',2.6)+D(`M${X-15},-34V-52L${X-6},-46L${X-9},-34ZM${X+15},-60L${X+5},-56L${X+9},-44L${X+15},-40ZM${X-10},-66L${X-2},-58L${X+4},-72Z`,'#BFE3F5',1.6):B(`M${X-15},-34V-62Q${X},-80 ${X+15},-62V-34Z`,'#BFE3F5',{dx:9,dy:0})+L(`M${X},-71V-34M${X-15},-52H${X+15}`,2.2);
 let z=kb(-92,-104,44)+kb(92,-104,44)+kb(0,-104,56)+BR(-150,-104,300,104,f,0,{dx:0,dy:0,ic:tas(-150,-104,300,104,f,o.sd||21,17,30)})+BR(-157,-112,314,12,dark(f,.9),1);
 z+=BR(-30,-92,60,92,dark(f,.95),0)+D('M-19,0V-50C-19,-68 -6,-72 0,-80C6,-72 19,-68 19,-50V0Z','#6B4A32',2.6)+L('M0,-78V0',2)+O(6,-36,2.4,2.4,'#E0B84A',1.4)+cm(-68)+cm(68);
 if(o.kirik)z+=D('M-153,-104L-128,-104L-132,-88L-112,-82L-116,-62L-94,-52L-102,-32L-88,-20L-92,2H-153Z','#4a4038',2.8)+D('M-153,-104L-128,-104L-132,-88L-112,-82L-116,-62L-124,-66L-122,-78L-140,-84L-138,-98H-153Z',dark(f,.7),0)+D('M-151,-100H-151','none')+[[-168,3,.6],[-132,4,.8],[-96,6,.6],[-150,-18,.6],[-116,-18,.56],[-132,-36,.46],[-186,7,.42],[-74,8,.36]].map(q=>kayaPar(q[0],q[1],q[2],f)).join('');
 else if(o.kirik===0)z+=L('M-140,-70h20M-134,-40h22',0);
 return G(x,y,s,z+(o.yos===0?'':yos([[128,-20,.8],[110,-88,.7],[-60,-96,.6],[40,-8,.6]])))};
Y.cesme=(x,y,s,o={})=>{const f=o.f||'#CFC3AA',m='#EFE9DC';const gul=(X,Yy,r)=>dz(6,i=>O(X+r*.62*Math.cos(i*1.047),Yy+r*.62*Math.sin(i*1.047),r*.36,r*.36,m,1.7))+O(X,Yy,r*.3,r*.3,'#D9A93E',1.7);
 const lale=(X,Yy,k_)=>G(X,Yy,k_,D('M0,0C-16,-6 -14,-24 -9,-32L-3,-22L0,-36L3,-22L9,-32C14,-24 16,-6 0,0Z',m,2)+L('M0,0V22M0,18Q-14,14 -14,2M0,18Q14,14 14,2',2.4));
 let z=BR(-128,-16,256,16,dark(f,.85),2)+BR(-104,-236,208,220,f,0,{dx:0,dy:0,ic:tas(-104,-236,208,220,f,o.sd||17,19,34)})+BR(-104,-236,20,220,dark(f,.94),0)+BR(84,-236,20,220,dark(f,.94),0);
 z+=B('M-70,-16V-108C-70,-146 -26,-150 0,-180C26,-150 70,-146 70,-108V-16Z',m,{dx:0,dy:0})+B('M-56,-16V-104C-56,-134 -20,-138 0,-161C20,-138 56,-134 56,-104V-16Z',dark(f,.78),{dx:-6,dy:-6});
 z+=BR(-30,-116,60,72,m,2)+lale(0,-90,.62)+L('M-24,-110H24M-24,-50H24',1.6)+gul(-72,-172,13)+gul(72,-172,13);
 z+=BR(-6,-66,12,9,'#B87333',2,{w:2})+B('M-6,-62H12Q20,-62 20,-52V-46H12V-52H-6Z','#C98A3E',{w:2.2,dx:2})+L('M4,-66V-74M-4,-75H12',3.4)+(o.su?L('M16,-45V-30',5,'#6FB7DF'):'');
 z+=B('M-46,-34H46L38,-16H-38Z',m,{dx:6,dy:0})+BR(-50,-40,100,9,m,2);
 z+=o.kitabe?BR(-56,-226,112,38,'#F7F4EC',2)+R(-51,-221,102,28,'none',1,1.6)+[-214,-202].map((yy,j)=>L(dz(6,i=>`M${-45+i*15.5},${yy+4}q3,-9 6,-2t5,-3q3,5 -3,5`),2,'#5d564a')).join(''):dz(5,i=>lale(-44+i*22,-206,.5));
 z+=BR(-116,-250,232,16,dark(f,.92),1)+B('M-126,-250L-104,-282H104L126,-250Z','#B9664A',{dx:14,dy:0,ic:dz(15,i=>L(`M${-126+i*18},-250L${-104+i*14.9},-282`,1.8,'#7a3f2c'))})+D('M-126,-250L-104,-282H104L126,-250Z');
 return G(x,y,s,z+(o.yos===0?'':yos([[-94,-30,1],[92,-60,.9],[-88,-150,.7],[60,-20,.8],[96,-226,.7],[-40,-14,.7]]))+L('M-90,-120l8,12l-6,12M94,-110l-8,14',1.9,dark(f,.5)))};
Y.konak=(x,y,s,o={})=>{const f=o.f||'#B9814E',t='#CFC2A6';const tht=(X,Yy,w,h,F=f)=>BR(X,Yy,w,h,F,0,{dx:0,dy:0,ic:dz(Math.ceil(h/11),i=>L(`M${X},${Yy+i*11}H${X+w}`,1.5,dark(F,.7)))});
 const cm=(X,Yy)=>BR(X-11,Yy,22,40,'#BFE3F5',0,{dx:7,w:2.2})+L(`M${X-11},${Yy+20}H${X+11}M${X},${Yy}V${Yy+40}M${X-11},${Yy+10}H${X+11}M${X-11},${Yy+30}H${X+11}`,1.5)+[-1,1].map(q=>BR(q>0?X+11:X-22,Yy-1,11,42,'#6B4327',0,{w:2,dx:2})+L(`M${q>0?X+13:X-20},${Yy+10}h7M${q>0?X+13:X-20},${Yy+20}h7M${q>0?X+13:X-20},${Yy+30}h7`,1.3)).join('')+D(`M${X-13},${Yy-3}Q${X},${Yy-13} ${X+13},${Yy-3}Z`,'#6B4327',2);
 let z=BR(-100,-76,200,76,t,0,{dx:0,dy:0,ic:tas(-100,-76,200,76,t,31,16,28)})+D('M-18,0V-44Q0,-62 18,-44V0Z','#6B4327',2.6)+L('M0,-54V0M-12,-34h7M5,-34h7M-12,-16h7M5,-16h7',2)+[-64,64].map(X=>BR(X-14,-56,28,32,'#BFE3F5',0,{dx:9,w:2.2})+L(`M${X-7},-56v32M${X},-56v32M${X+7},-56v32`,2)).join('');
 z+=[-112,-60,60,112].map(X=>D(X<0?`M${X},-78L${X+20},-78L${X+20},-50Z`:`M${X},-78L${X-20},-78L${X-20},-50Z`,'#6B4327',2.2)).join('');
 z+=tht(-116,-166,232,90)+BR(-120,-80,240,9,'#6B4327',0)+cm(-80,-140)+cm(80,-140);
 z+=D('M-44,-68L-26,-44M44,-68L26,-44','none',8)+D('M-44,-68L-26,-44M44,-68L26,-44','none',4,'#8a5a35')+tht(-48,-176,96,108,dark(f,1.0))+BR(-54,-72,108,9,'#6B4327',0)+cm(-22,-140)+cm(22,-140);
 z+=B('M-140,-164L-104,-214H104L140,-164Z','#C75F43',{dx:14,dy:0,ic:dz(4,j=>L(`M-140,${-166-j*13}H140`,1.7,'#833a28'))+dz(24,i=>L(`M${-140+i*12},${-166}v-50`,1.3,'#833a28'))})+B('M-62,-170L0,-206L62,-170Z','#C75F43',{dx:6,dy:0})+B('M-46,-172L0,-198L46,-172Z',dark(f,.9),{dx:0,dy:0})+BR(66,-240,18,36,'#A9654A',0)+BR(62,-244,26,8,'#8a4f39',0);
 return G(x,y,s,z+(o.cat===0?'':L('M-108,-112l12,6l-4,8l10,6M100,-96l-10,4l4,10M-112,-90l10,4',2.4,'#3d2716')+D('M88,-164L112,-160L108,-154L90,-157Z','#4a3222',1.8)))};
Y.kale=(x,y,s,o={})=>{const f=o.f||'#C4B99F';const mz=(X,Yy,w,n=4)=>{const q=w/(n*2-1);let d=`M${X},${Yy}`;for(let i=0;i<n;i++)d+=`V${Yy-q*1.1}H${X+q*(i*2+1)}V${Yy}`+(i<n-1?`H${X+q*(i*2+2)}`:'');return B(d+'Z',f,{dx:2,dy:0,w:2.4})};Y.mazgal=mz;
 const kul=(X,w,h)=>mz(X-w/2-5,-h,w+10,4)+BR(X-w/2,-h,w,h,f,0,{dx:w*.24,dy:0,ic:tas(X-w/2,-h,w,h,f,Math.abs(X)+3,14,22)})+BR(X-w/2-5,-h-1,w+10,9,dark(f,.9),0,{w:2.2})+D(`M${X-5},${-h+46}V${-h+30}Q${X},${-h+22} ${X+5},${-h+30}V${-h+46}Z`,'#4a4038',1.8);
 return G(x,y,s,kul(-34,34,150)+BR(-20,-104,68,104,f,0,{dx:12,dy:0,ic:tas(-20,-104,68,104,f,4,14,22)})+mz(-24,-104,76,4)+BR(-86,-74,172,74,f,0,{dx:0,dy:0,ic:tas(-86,-74,172,74,f,11,14,24)})+mz(-86,-74,172,9)+kul(-86,42,112)+kul(86,42,124)+D('M-18,0V-30Q0,-54 18,-30V0Z','#5b4334',2.4)+L('M-9,-39V0M0,-42V0M9,-39V0M-18,-22H18M-18,-8H18',1.8,'#2b2019')+yos([[-56,-30,.7],[44,-46,.6],[78,-84,.6],[-92,-60,.6]]))};
Y.apt=(x,y,w,kat,sut,o={})=>s.apart(x-w/2,y,w,kat,sut,o);
Y.et=(x,y,t,z=28)=>T(x,y,t,z);
// n panel
Y.pn=(ics,et,o={})=>{const n=ics.length,W=900,g=o.g||14,m=o.m||14,w=(W-2*m-g*(n-1))/n,h=o.h||390,ty=14;let z='';ics.forEach((f,i)=>{const x=m+i*(w+g);z+=o.kart?R(x,ty,w,h,'#fff',6,3)+clip(rp(x+11,ty+11,w-22,h-22,2),G(x+11,ty+11,1,f(w-22,h-22)))+R(x+11,ty+11,w-22,h-22,'none',2,2.2):clip(rp(x,ty,w,h,10),G(x,ty,1,f(w,h)))+R(x,ty,w,h,'none',10,3.2);if(et)z+=T(x+w/2,ty+h+48,et[i],o.s||30)});return[W,ty+h+(et?74:14),z]};
Y.oda=(w,h,yz,d,z,o)=>s.oda(w,h,yz,d,z,o);
const{chromium}=require('/opt/node-tools/node_modules/playwright'),{execSync}=require('child_process');
Y.bas=async(M,ad)=>{const sec=process.argv.slice(2),b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:900},deviceScaleFactor:2});const L_=[];for(const kk in M){if(sec.length&&!sec.some(q=>kk.includes(q)))continue;let q;try{q=M[kk]()}catch(e){console.log('HATA',kk,e.stack.split('\n').slice(0,3).join('|'));continue}const[w,h,c]=q;if(/NaN|undefined/.test(c))console.log('!!',kk,c.match(/.{50}(NaN|undefined).{30}/)?.[0]);await p.setContent(`<style>*{margin:0}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${L6.defsAl()}</defs><rect width="${w}" height="${h}" fill="#fff"/>${c}</svg>`);const f=(kk[0]=='_'?'t/'+kk:'png/'+kk+'_y')+'.png';await(await p.$('svg')).screenshot({path:f});L_.push(f)}await b.close();
 for(let i=0;i<L_.length;i+=6)execSync(`montage ${L_.slice(i,i+6).join(' ')} -tile 2x -geometry 780x+6+6 t/${ad}${i/6}.jpg`);console.log(L_.length)};
module.exports={Y,k,s,l,N,H,OO,p2,dz,P,KS,kis:Y.kis,...l};

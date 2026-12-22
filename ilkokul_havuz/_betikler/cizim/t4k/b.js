const n=require('./ky.js'),p=require('./p.js'),z=require('./sek.js'),L=require('./lib.js'),q=require('./tortak.js');
const{K,C,pat,R,O,E,D,G,T,ln,yildiz,gen,sar}=n;const Z=z.Z,P=p.M;
// dik temel harf (çizgi): temel 0, orta -100, üst -200, alt 100
const el='M84,-50A42,50 0 1 0 0,-50A42,50 0 1 0 84,-50';
const GL={a:[84,el+'M84,-100V0'],b:[84,'M0,-200V0'+el],c:[74,'M74,-80C66,-94 54,-100 42,-100C18,-100 0,-78 0,-50C0,-22 18,0 42,0C54,0 66,-6 74,-20'],d:[84,el+'M84,-200V0'],e:[82,'M2,-52H82C82,-80 64,-100 42,-100C18,-100 0,-78 0,-50C0,-22 18,0 44,0C58,0 70,-6 78,-18'],g:[84,el+'M84,-100V50C84,86 66,100 42,100C24,100 10,94 2,80'],h:[74,'M0,-200V0M0,-56C4,-84 20,-100 40,-100C64,-100 74,-84 74,-60V0'],'ı':[0,'M0,-100V0'],j:[30,'M30,-100V60C30,90 16,102 -6,96'],k:[70,'M0,-200V0M66,-100L0,-42M22,-60L70,0'],l:[0,'M0,-200V0'],m:[124,'M0,-100V0M0,-60C4,-86 18,-100 34,-100C54,-100 62,-86 62,-62V0M62,-60C66,-86 80,-100 96,-100C116,-100 124,-86 124,-62V0'],n:[74,'M0,-100V0M0,-56C4,-84 20,-100 40,-100C64,-100 74,-84 74,-60V0'],o:[84,el],p:[84,'M0,-100V100'+el],r:[48,'M0,-100V0M0,-54C4,-84 22,-102 48,-98'],s:[68,'M66,-84C56,-96 46,-100 34,-100C16,-100 4,-90 4,-76C4,-44 68,-58 68,-26C68,-8 52,0 34,0C18,0 6,-6 0,-18'],t:[58,'M26,-200V-32C26,-6 40,2 58,-6M0,-100H54'],u:[74,'M0,-100V-40C0,-14 14,0 36,0C56,0 74,-16 74,-42M74,-100V0'],v:[72,'M0,-100L36,0L72,-100'],y:[80,'M0,-100L42,0M80,-100L4,100'],z:[68,'M0,-100H66L0,0H68'],B:[86,'M0,-200V0M0,-200H40C94,-200 94,-104 40,-104H0M40,-104C102,-104 102,0 40,0H0'],D:[98,'M0,-200V0H30C120,0 120,-200 30,-200H0'],E:[78,'M78,-200H0V0H78M0,-102H66'],H:[96,'M0,-200V0M96,-200V0M0,-102H96'],',':[8,'M8,-6L-2,26'],'U':[74,'M0,-60V-12C0,-4 4,0 12,0H62C70,0 74,-4 74,-12V-60C74,-88 56,-104 32,-99M0,-60C0,-88 18,-104 42,-99']};
const ced='M38,0V14C58,14 58,38 38,38C32,38 28,37 24,34';GL['ç']=[74,GL.c[1]+ced];GL['ş']=[68,GL.s[1]+'M34,0V14C54,14 54,38 34,38C28,38 24,37 20,34'];GL['ğ']=[84,GL.g[1]+'M18,-152C24,-128 60,-128 66,-152'];
const DOT={i:[[0,-140]],'ü':[[18,-140],[56,-140]],'ö':[[24,-140],[60,-140]],j:[[30,-140]],'.':[[4,-6]]};GL.i=GL['ı'];GL['ü']=GL.u;GL['ö']=GL.o;GL['.']=[8,''];
// yol dönüşümü: x'=ox+x*kx, y'=oy+y*ky
const don=(d,ox,oy,kx,ky)=>d.replace(/([MLHVCA])([^MLHVCAZ]*)/g,(_,c,a)=>{const v=a.trim().split(/[ ,]+/).map(Number),X=i=>(ox+i*kx).toFixed(2),Y=i=>(oy+i*ky).toFixed(2);if(c=='H')return'H'+X(v[0]);if(c=='V')return'V'+Y(v[0]);if(c=='A')return`A${v[0]*kx},${v[1]*ky} 0 ${v[3]} ${v[4]} ${X(v[5])},${Y(v[6])}`;return c+v.map((q,i)=>i%2?Y(q):X(q)).join(' ')});
// u: orta-temel arası px. o.f(harf,i)=>{kx,ky,dy}
function yaz(x,yb,u,t,o={}){const k=u/100,sw=o.sw||u*.13,c=o.c||'#1d2b53';let S='',cx=x;[...t].forEach((h,i)=>{if(h==' '){cx+=(o.bos||78)*k;return}const[w,d]=GL[h],m={kx:1,ky:1,dy:0,...(o.f?o.f(h,i):{})};if(d)S+=`<path d="${don(d,cx,yb+m.dy*k,k*m.kx,k*m.ky)}" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`;for(const[a,b]of DOT[h]||[])S+=O(cx+a*k*m.kx,yb+(b*m.ky+m.dy)*k,sw*.72,c,0);cx+=w*k*m.kx+(o.ar||42)*k});return{S,x:cx-(o.ar||42)*k}}
const yazG=(u,t,o)=>yaz(0,0,u,t,o).x;
// kılavuz çizgileri; y=üst çizgi
const kl=(x,y,w,u,c='#5B9BD0')=>[0,1,3].map(i=>ln(`M${x},${y+i*u}H${x+w}`,2.2,c)).join('')+ln(`M${x},${y+2*u}H${x+w}`,5.5,'#2F6BA3');
const met=(x,y,t,s,w,b=400,a='start',lh=1.36,c='#222')=>{const l=sar(t,s,w,b);return{S:l.map((q,i)=>T(x,y+s*.95+i*s*lh,q,s,a,c,b)).join(''),h:l.length*s*lh,n:l.length}};
const kal=t=>t.replace(/\*(.+?)\*/g,'<tspan font-weight="700">$1</tspan>');
const MR='#1d2b53';
// desenli nesneler
const Y={
marti:(k=1)=>G(0,0,k,D('M-64,-10C-46,-34 -22,-30 -4,-8C10,-32 38,-40 62,-22C44,-20 30,-10 18,6C10,16 -6,16 -14,6C-26,-6 -44,-14 -64,-10Z','#fff')+D('M-64,-10C-54,-24 -44,-28 -36,-28L-40,-14C-48,-14 -56,-12 -64,-10ZM62,-22C52,-29 44,-32 36,-32L40,-18C48,-22 56,-22 62,-22Z','#555',2)+D('M14,8L30,12L16,16Z',C.sar,2)),
pilav:()=>E(0,18,56,20,'#fff')+D('M-34,16C-32,-26 32,-26 34,16Q0,26 -34,16Z','#FFFBEA')+[[-16,2],[-4,-8],[10,-4],[20,8],[-8,10],[6,8]].map(([a,b],i)=>`<g transform="rotate(${i*50} ${a} ${b})">`+E(a,b,5,2.2,'#EBD9A8',1.5)+'</g>').join(''),
ayran:()=>D('M-26,-40H26L20,42H-20Z','#EAF5FB')+D('M-24.5,-22H24.5L19,40H-19Z','#fff',2)+[-16,-4,8,18].map(a=>O(a,-24,7,'#fff',2)).join('')+ln('M-10,-6V26',3,'#C9D8E2'),
komposto:()=>D('M-48,-8H48Q44,38 16,42H-16Q-44,38 -48,-8Z','#EAF5FB')+E(0,-8,48,13,'#F6C79A')+[[-22,-8,C.kir],[0,-4,C.tur],[20,-9,C.kir],[-6,-13,C.sar]].map(([a,b,f])=>O(a,b,8,f,2.5)).join('')+D('M-30,46H30','none',6,'#8AA'),
cuval:()=>D('M-26,-34C-54,-10 -50,40 -38,46H38C50,40 54,-10 26,-34Z','#D9BC8A')+D('M-26,-34L-34,-56Q-16,-46 0,-56Q16,-46 34,-56L26,-34Z','#D9BC8A')+ln('M-28,-34H28',7,C.kir)+ln('M-22,-10Q-28,10 -22,30M10,-6Q18,12 14,32',2.5,'#9A7A45'),
kukla:()=>ln('M-30,-78H30M0,-92V-66',7,C.kah)+ln('M-28,-78L-34,4M28,-78L34,4M0,-70V-40',2.2)+G(0,10,1,n.M.bezbebek()),
sapkaS:()=>D('M-30,30V-34Q0,-42 30,-34V30Z','#3F3F55')+R(-31,12,62,14,C.kir,0)+E(0,32,56,12,'#3F3F55')+D('M-30,28Q0,36 30,28','none',2)+ln('M40,-46L66,14',8)+ln('M40,-46L66,14',4,'#fff')+yildiz(36,-62,14),

sutun:(h=150)=>R(-30,-12,60,12,'#F4EBD6',2)+R(-20,-h+20,40,h-32,'#FBF5E6',0)+ln([-9,2,12].map(a=>`M${a},${-h+24}V-16`).join(''),2.5,'#B9AB88')+D(`M-34,${-h}H34L22,${-h+20}H-22Z`,'#F4EBD6'),
ekmek:()=>D('M-58,14C-66,-26 -30,-36 0,-36C30,-36 66,-26 58,14Q54,26 40,26H-40Q-54,26 -58,14Z','#D99A4E')+ln('M-30,-24L-20,2M-6,-28L4,0M18,-26L28,0',5,'#8A5A2B'),
kurek:()=>ln('M10,10L84,-64',13)+ln('M10,10L84,-64',7,C.kah)+D('M-44,24Q-54,-6 -20,-24L6,-20Q26,-6 24,8L-4,46Q-30,56 -44,24Z','#C99A62'),
denizyildizi:()=>Z.yildizdeniz(),
terazi:()=>'',
kum:()=>R(-38,-62,76,14,C.kah,4)+R(-38,48,76,14,C.kah,4)+D('M-28,-48H28C28,-14 6,-10 6,0C6,10 28,14 28,48H-28C-28,14 -6,10 -6,0C-6,-10 -28,-14 -28,-48Z','#EAF5FB')+D('M-20,-24H20C14,-8 4,-6 3,0L2,30L24,46H-24L-2,30L-3,0C-4,-6 -14,-8 -20,-24Z',C.sar,2),
kaykay:()=>D('M-62,-14Q-52,2 -36,2H36Q52,2 62,-14L70,-8Q56,14 38,14H-38Q-56,14 -70,-8Z',C.mor)+[-34,34].map(a=>R(a-10,14,20,7,'#777',1,2.5)+O(a,30,13,C.sar)+O(a,30,4,'#333',0)).join(''),
teleskop:()=>ln('M0,10L-28,66M0,10L28,66M0,10V66',6,'#666')+'<g transform="rotate(-32)">'+R(-52,-12,60,24,C.mav,3)+R(8,-17,46,34,C.mav,3)+R(50,-20,10,40,'#333',2)+R(-64,-7,14,14,'#333',2)+'</g>',
makara:()=>R(-24,-30,48,60,pat('yatay',C.kir,'#fff',9),0)+R(-34,-42,68,14,C.kah,4)+R(-34,28,68,14,C.kah,4)+ln('M24,20q30,10 20,34t26,20',3.5,C.kir),
pati:(f='#A8733F')=>D('M0,-4C14,-4 24,14 16,22C10,28 6,22 0,22C-6,22 -10,28 -16,22C-24,14 -14,-4 0,-4Z',f,0)+[[-22,-8],[-9,-20],[9,-20],[22,-8]].map(a=>E(a[0],a[1],6.5,9,f,0)).join(''),
ip:()=>[0,1,2].map(i=>E(0,-4+i*3,34-i*8,22-i*5,'none',5,`style="stroke:${C.tur}"`)).join('')+ln('M30,8q26,10 22,34',5,C.tur),
bayraklar:(x,y,w,m)=>{let s=ln(`M${x},${y}Q${x+w/2},${y+34} ${x+w},${y}`,3.5);const r=[C.kir,C.sar,C.mav,C.yes,C.tur,C.mor];for(let i=0;i<m;i++){const t=(i+.5)/m,a=x+w*t,b=y+68*t*(1-t);s+=D(`M${a-19},${b}H${a+19}L${a},${b+36}Z`,i%2?r[i%6]:pat('nokta',r[i%6],'#fff',12),2.5)}return s},
pul:(x,y,w,h,ic,f='#DCEFF8')=>{let s=R(x,y,w,h,'#fff',0,2.5,'stroke-dasharray="6 5"')+R(x+8,y+8,w-16,h-16,f,0,2.5);return s+ic},
saksiF:(f)=>n.saksi(f)+ln('M0,-60V-112',6,C.kes)+[[-60,-74],[60,-84],[-40,-96],[40,-102],[0,-108]].map(([a,b])=>n.yaprak(0,b,a,.85)).join(''),
};
Y.comlek=n.N.vazo;
const gd=(o,f)=>p.ds(o,f);
const calis=(kod,o)=>L.uret('T.4.4.'+kod,o);
const kos=f=>L.basla(async()=>{await q.hazirla();await f()});
module.exports={...n,p,P,Z,L,q,yaz,yazG,kl,met,kal,MR,Y,ds:p.ds,calis,kos,ln,H:n.H,GL,num:q.num,balon:q.balon,bant:q.bant,igne:q.igne,tik2:q.tik,car:q.car,defterZ:q.defterZ,DF:q.DF,kiv:p.kiv,okk:z.okk,notk:q.notk,kutu:q.kutu};

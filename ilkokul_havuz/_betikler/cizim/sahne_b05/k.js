const Z='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const b=require(Z+'sahne_n05/b.js');const{A,Q,K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,RS,ES,kisi,parcalar,nokta}=b;
const N18=b.o18.N,N6=b.o6.N,N7=b.o7.N,N11=b.o11.N;
const J='#4A5B86',Y='yetiskin';
const C={kerem:{stil:'kisa',sac:'#221c1a',giysi:'#4F8FCB',kol:'kisa',altR:J},can:{stil:'dik',sac:'#46342A',giysi:'#F5C842',kol:'kisa',altR:'#5B7FB0'},
ece:{stil:'at',sac:'#5B3A26',giysi:'#F08FB0',kol:'kisa',alt:'elbise',altR:'#F08FB0',toka:'#D94B45'},ayse:{stil:'kut',sac:'#221c1a',giysi:'#5FA05A',hirka:'#fff',alt:'etek',altR:'#8A5A34'},
yusuf:{stil:'kisa',sac:'#A8733F',giysi:'#D94B45',altR:J},efe:{stil:'dik',sac:'#46342A',giysi:'#5FA552',altR:'#5B6670'},
elif:{stil:'kisaK',sac:'#46342A',giysi:'#9A78BE',kol:'kisa',alt:'elbise',altR:'#9A78BE'},elifU:{stil:'uzun',sac:'#7B4B2C',giysi:'#9A78BE',alt:'elbise',altR:'#9A78BE'},
defne:{stil:'kivirK',sac:'#7B4B2C',giysi:'#F5C842',kol:'kisa',alt:'elbise',altR:'#F5C842'},zey:{stil:'kuyruk',sac:'#5B3A26',giysi:'#D94B45',kol:'kisa',alt:'elbise',altR:'#D94B45',toka:'#F5C842'},
mert:{stil:'yan',sac:'#46342A',giysi:'#fff',cizgi:'#4F8FCB',kol:'kisa',altR:J},deniz:{stil:'kisa',sac:'#5B3A26',giysi:'#EE8F3F',kol:'kisa',altR:J},
abla:{stil:'orgu',sac:'#5B3A26',giysi:'#7CC0B4',altR:J,toka:'#D94B45'},kiv:{stil:'kivir',sac:'#46342A',giysi:'#5FA552',kol:'kisa',altR:J},goz:{stil:'kisa',sac:'#221c1a',gozluk:1,giysi:'#EE8F3F',altR:'#5B6670'},
kk:{stil:'kivir',sac:'#7B4B2C',giysi:'#EE8F3F',kol:'kisa',altR:J},kkiz:{stil:'kuyruk',sac:'#5B3A26',giysi:'#F29BB2',alt:'etek',altR:'#9A78BE'},
anne:{yas:Y,stil:'uzun',sac:'#6B4226',giysi:'#EE8F3F',altR:'#5B6670'},baba:{yas:Y,stil:'kisa',sac:'#221c1a',giysi:'#4F8FCB',ekose:'#DCEBF5',yaka:'gomlek',altR:'#6B5A4A'},
babaG:{yas:Y,stil:'kisa',sac:'#221c1a',giysi:'#A9B1B8',altR:J},babaB:{yas:Y,stil:'yan',sac:'#46342A',giysi:'#fff',yaka:'gomlek',altR:'#5B6670'},
dede:{yas:'yasli',stil:'kisa',sac:'#D8DCDF',kas:'#aaa',biyik:1,giysi:'#F1E9D6',yelek:'#8A5A34',altR:'#5B6670'},nine:{yas:'yasli',stil:'topuz',sac:'#D8DCDF',kas:'#aaa',gozluk:1,giysi:'#9A78BE',alt:'etek',altR:'#5B4A6E'},
hala:{yas:Y,stil:'kisaK',sac:'#46342A',giysi:'#9A78BE',alt:'elbise',altR:'#9A78BE'},dayi:{yas:Y,stil:'kisa',sac:'#46342A',sakal:1,giysi:'#C0504A',ekose:'#F1D9A0',yaka:'gomlek',altR:J}};
const a=(n,x,y,s,o={})=>({...C[n],x,y,s,...o});
const k=(n,x,y,s,o)=>kisi(a(n,x,y,s,o)),p=(n,x,y,s,o)=>parcalar(a(n,x,y,s,o)),n=(m,x,y,s,o)=>nokta(a(m,x,y,s,o));
const all=q=>q.arka+q.govde+q.bas+q.kol;
// masa ardındakiler
const ardi=(L,m,ust='')=>L.map(q=>q.arka+q.govde+q.bas).join('')+m+ust+L.map(q=>q.kol).join('');
const pan=(W,H,fs,et,o={})=>{const g=10,N=fs.length,ws=o.ws||Array(N).fill((W-g*(N+1))/N),ph=H-(et?62:20);let q=R(0,0,W,H,'#fff',0,0),x=g;fs.forEach((f,i)=>{q+=A.panel(x,10,ws[i],ph,f(ws[i],ph,i));if(et)q+=T(x+ws[i]/2,H-16,et[i],28);x+=ws[i]+g});return[W,H,q]};
const r3=['1. resim','2. resim','3. resim'],r2=['1. resim','2. resim'],f3=['1. fotoğraf','2. fotoğraf','3. fotoğraf'];
const go=(x,y,w,q=w*.14)=>E(x,y,w,q,'#000',0,'opacity=".14"');
const sofa=(x,y,w,f,z=1.2)=>G(x,y,z,A.kanepe(0,0,w/z,f));
const ot={durus:'otur'};
const cekic=(r=0,z=1)=>G(0,0,z,rot(r,RS(-5,-62,10,78,'#C98F52',4)+RS(-24,-78,48,22,'#8A939B',4)));
const firca=(r=0,c='#5FA552',z=1)=>G(0,0,z,rot(r,RS(-4,-46,8,60,'#C98F52',3)+RS(-7,-56,14,12,'#A9B1B8',1)+S('M-8,-56L-5,-76L5,-76L8,-56Z',c)));
const kase=(x,y,z=1,c='#F2A65A')=>G(x,y,z,S('M-36,-20H36C34,4 20,14 0,14S-34,4 -36,-20Z','#fff',-3,-3)+E(0,-20,36,9,'#fff')+E(0,-20,28,6,c,1.6));
const tab=(x,y,z=1,ic='')=>G(x,y,z,E(0,0,44,14,'#fff')+E(0,-1,29,8,'#EDF2F5',1.6)+ic);
const bardak=(x,y,z=1,su=1,c='#EDF7FC')=>G(x,y,z,D('M-14,-40H14L10,0H-10Z',c,2.4)+(su?D('M-12.6,-26H12.6L10,0H-10Z','#8CC5E8',1.8):''));
const ekmek=(x,y,z=1)=>G(x,y,z,N7.ekmek());
const kitap=(x,y,z=1,c='#D94B45')=>N6.kitapT(x,y,z,c);
const saz=(x,y,z,r=0)=>G(x,y,z,rot(r,RS(30,-6,190,11,'#8A5A34',4)+RS(214,-10,34,18,'#6B4226',5)+S('M40,0C30,-34 -10,-46 -46,-36C-84,-24 -84,24 -46,36C-10,46 30,34 40,0Z','#D9A265',-4,-4)+O(-6,0,9,'#5B3A26',2)+RS(-52,-14,8,28,'#5B3A26',2)+ln('M-46,-6L216,-4M-46,0H216M-46,6L216,4',1.2)+ln('M70,-6v11M100,-6v11M130,-6v11M160,-6v11',1.6,'#F1E3C2')));
const ayk=(x,y,z,f='#8A5A34',o={})=>G(x,y,z,go(0,6,46,8)+[-1,1].map(i=>`<g transform="translate(${i*22},-24) scale(${i},1)">`+S('M-13,-32C-6,-42 10,-42 14,-30C17,-14 14,-6 17,8C21,26 10,36 -1,36C-15,36 -19,22 -16,6C-14,-8 -18,-18 -13,-32Z',f,-3,-3)+E(0,-20,9,13,koy(f,.45),2)+(o.bag?ln('M-9,2L10,2M-9,10H11',3.4,'#fff')+O(1,6,3,'#fff',1):ln('M-8,0L9,6M9,0L-8,6M-9,9L10,15M10,9L-9,15',2.2,'#fff'))+'</g>').join(''));
const top=(x,y,r=22)=>b.H.top(x,y,r);
const cerceve=(x,y,w,h,ic,f='#A8733F')=>A.resim(x,y,w,h,`<g transform="translate(${-w/2+9},${-h/2+9})">${ic}</g>`,f);
const gokcim=(w,h,zy,g='#CDEBFA',c='#A5D286')=>R(0,0,w,h,g,0,0)+A.tepe(w,zy,h,koy(c,.88),24)+D(`M-5,${zy+14}Q${w/2},${zy-10} ${w+5},${zy+14}V${h}H-5Z`,c,2);
const balon=(x,y,rx,ry,tx,ty)=>D(`M${x-14},${y+ry-8}L${tx},${ty}L${x+22},${y+ry-10}Z`,'#fff',3)+E(x,y,rx,ry,'#fff',3)+D(`M${x-12},${y+ry-12}L${tx},${ty}L${x+20},${y+ry-14}Z`,'#fff',0);
const clip2=(d,s)=>{let m;if(m=/^<path d="([^"]*)"/.exec(d))d=m[1];else if(/^<rect/.test(d)){const g=t=>+((new RegExp(' '+t+'="([-0-9.]+)"').exec(d)||[0,0])[1]);const x=g('x'),y=g('y'),w=g('width'),h=g('height');d=`M${x},${y}H${x+w}V${y+h}H${x}Z`}return b.clip(d,s)};
module.exports={...b,clip:clip2,N18,N6,N7,N11,C,J,Y,a,k,p,n,all,ardi,pan,r3,r2,f3,go,sofa,ot,cekic,firca,kase,tab,bardak,ekmek,kitap,saz,ayk,top,cerceve,gokcim,balon,
run(L){const s=process.argv[2];const F={};for(const q in L)if(!s||s.split(',').some(z=>q.includes(z)))F[q]=L[q];return b.baski(F,'/tmp/w/ciz/b5/png')}};

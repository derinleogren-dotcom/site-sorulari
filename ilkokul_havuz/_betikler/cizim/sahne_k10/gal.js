const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const K=require(B+'kisi.js');
const M=require(B+'s4a/nes.js').M,P=require(B+'sahne_17/kod/p.js').M,D=require(B+'sahne_22/kod/d.js').d,W=require(B+'sahne_18/kod/w.js').w,c=require(B+'sahne_17/kod/c.js').c,o=require(B+'sahne_24/kod/b1.js');
const a=[];const e=(n,s)=>a.push([n,s]);
for(const n of 'kemence baglama kilim kagni atarabasi gugum gazlamba bestas telaraba kumandali bezbebek vapur otobus siper cini horon zeybek mum topac masal'.split(' '))if(M[n])e('M.'+n,M[n]());
e('kedi',P.uykuKedi());e('uc',P.ucurtma());e('koltuk',P.koltuk());
for(const n of 'kayik cadir araba arabaOn itfaiye kaya kabin kopek yabani'.split(' '))e('d.'+n,D[n](0,40,1));e('d.kopru',D.kopru(-90,-20,180,60));e('d.ahsapev',D.ahsapev(-80,60,160,110));e('d.tasev',D.tasev(-80,60,160,110));e('w.cami',W.cami(0,60,.5));e('c.at',c.at());e('c.topac',c.topac());e('c.sandik',c.sandik(1));for(const n of ['kaykay','paten'])if(o[n])e('o.'+n,o[n]('#D94B45'));e('w.ekmek',W.ekmek(0,0,1));e('w.fener',W.fener(0,0,1));e('w.yuvEkmek',W.yuvEkmek(0,0,1));e('w.kase',W.kase(0,0,1));e('d.gir',D.irmak([[-90,0],[90,30]]));
const y7=require(B+'sahne_07/y.js');const YY=y7.Y||y7.y||y7;console.log(Object.keys(y7).slice(0,80).join(' '));for(const n of ['cesme','konak','kale'])if(YY[n])e('y.'+n,YY[n](0,60,.45));for(const [f,n] of [['sahne_17/kod/s.js','lamba']]){}
K.baski({g:()=>[1000,Math.ceil(a.length/6)*200,a.map(([n,s],i)=>K.R(i%6*166,(i/6|0)*200,166,200,'#fff',0,1)+K.G(i%6*166+83,(i/6|0)*200+100,.75,s)+K.T(i%6*166+83,(i/6|0)*200+192,n,16)).join('')]},'t');

const r=require('./r.js');const{L,run,G,T,H5,H2,s,O,D,ln,S,A}=r;const grid=(o,ks,sc,cw,ch,n,oy)=>[n*cw,Math.ceil(ks.length/n)*ch,ks.map((k,i)=>{let v='';try{v=typeof o[k]=='function'?o[k]():o[k]}catch(e){}if(typeof v!='string'||/NaN|undefined/.test(v))v='';return G((i%n+.5)*cw,((i/n|0)+1)*ch-oy,sc,v)+T((i%n+.5)*cw,((i/n|0)+1)*ch-4,k,14)}).join('')];
L._k1=()=>grid(H5,'ayi ceviz deveY fil horoz kopekDil kopekUyur marti maymun salyangoz sincap tasKaplum tilki yavru yuva zurafa'.split(' '),.7,250,250,4,70);
const h2={...H2,elma:()=>H2.elma(),balik:()=>H2.balik('#EE8F3F'),salyangoz:()=>H2.salyangoz('#C97'),karinca:()=>H2.karinca(''),penguen:()=>H2.penguen(0)};
L._k2=()=>grid(h2,Object.keys(H2),.8,230,200,5,70);
L._k3=()=>grid(A,Object.keys(A),.8,120,120,9,55);
const N=require('./kod/nes.js');L._k4=()=>grid({...N.N,...N.N2},Object.keys({...N.N,...N.N2}),.8,120,120,9,55);
L._k5=()=>[1000,500,s.gok(1000,500)+s.agac(100,400,1)+s.cam(250,400,1)+s.cali(370,400,1)+s.ev(520,400,150,110,{})+s.masa(760,300,300,60,100)+s.saksi(600,480,.8)+s.raf(900,280,150,260,3)+s.bulut(300,80,1)];
run();

const X=require('./o7.js');const{D,R,E,O,G,T,ln,rot,koy,clip,S,rr,el,RS,ES,limb,kisi,parcalar,nokta,A,cek,go,flip,M,H5,H2}=X;
const C='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const x1=require(C+'sahne_n01/x.js');const{uz}=X;
const sr=m=>new Proxy(m,{get:(t,k)=>typeof t[k]=='function'?(...a)=>uz(t[k](...a)):t[k]});
const e1=sr(cek('sahne_n01/e.js',['e']).e),H=sr(x1.H),N6=sr(x1.N6),N16=sr(x1.N16),N18=sr(x1.N18),N19=sr(x1.N19);
const U2=sr({kukla:cek('sahne_k02/s4.js',['P']).P.kukla,kuzu7:cek('sahne_k07/a3.js',['kuzu']).kuzu,kardan:cek('sahne_k07/a1.js',['kardanAdam']).kardanAdam,dikis:(()=>{for(const i of[1,2,3,4,5,6,7,8,9])try{const q=cek(`sahne_k09/a${i}.js`,['dikis']).dikis;if(q)return q}catch(e){}})(),hortum:cek('m4d/ek.js',['hortum']).hortum,gemiK:cek('sahne_k12/a5.js',['gemi']).gemi,tavsan:cek('sahne_10/kod/hv.js',['h']).h.tavsan,kelebek:cek('sahne_01/nes.js',['N']).N.kelebek});
const J={ // kadro
 ayse:{stil:'kut',sac:'#3b2a20',giysi:'#5FA552',hirka:'#fff',altR:'#7A5A44'},
 can:{stil:'kivir',sac:'#5b3a24',giysi:'#EE8F3F',kol:'kisa',altR:'#4A5F86'},
 kerem:{stil:'kisa',giysi:'#4F8FCB',kol:'kisa',altR:'#5B6670'},
 yusuf:{stil:'yan',sac:'#2F2723',giysi:'#D0443E',altR:'#59626B'},
 ece:{stil:'at',sac:'#7B4B2C',giysi:'#F29BB2',alt:'elbise',altR:'#F29BB2'},
 zeynep:{stil:'kivirK',sac:'#4a3020',giysi:'#8C68B4',altR:'#59626B'},
 elif:{stil:'orgu',sac:'#7B4B2C',giysi:'#F5C842',altR:'#4A5F86'},
 deniz:{stil:'dik',giysi:'#fff',cizgi:'#4F8FCB',kol:'kisa',altR:'#4A5F86'},
 efe:{stil:'dik',sac:'#5b3a24',giysi:'#fff',cizgi:'#D94B45',kol:'kisa',altR:'#4A5F86'},
 defne:{stil:'at',sac:'#8A5A34',giysi:'#4FB5B0',altR:'#4A5F86'},
 anne:{yas:'yetiskin',stil:'uzun',sac:'#5b3a24',giysi:'#EE8F3F',alt:'etek',altR:'#59626B'},
 baba:{yas:'yetiskin',stil:'kisa',sac:'#3b2a20',giysi:'#C9584E',ekose:'#F1E3C2',yaka:'gomlek',altR:'#4A5060'},
 ogrK:{yas:'yetiskin',stil:'topuz',sac:'#3b2a20',giysi:'#8F99A3',yaka:'gomlek',alt:'etek',altR:'#4B535B'},
 ogrE:{yas:'yetiskin',stil:'yan',sac:'#3b2a20',giysi:'#8E5F3E',altR:'#59626B'},
 nine:{yas:'yasli',stil:'topuz',sac:'#C9CDD1',kas:'#aaa',giysi:'#B79AD0',hirka:'#fff',alt:'etek',altR:'#6A5A7E'},
 dede:{yas:'yasli',stil:'kisa',sac:'#C9CDD1',kas:'#aaa',biyik:1,giysi:'#F4F1EA',yelek:'#7A5238',altR:'#59606E'}};
const k=(a,o)=>kisi({...J[a],...o}),kk=(a,o)=>({...J[a],...o});
const kal=(q=1,e='isaret')=>({yer:[26*q,-118],aci:180,el:e});
const pk=o=>{const p=parcalar(o);p.on=p.arka+p.govde+p.bas;return p};
const oturt=(o,c='#B97F48')=>A.sanOn(o.x,o.y,o.s*(o.yas?1.3:1),c)+kisi({durus:'otur',...o});
const sirada=(o,c,w)=>{const p=pk({durus:'otur',golge:false,...o});return A.sanOn(o.x,o.y-6,o.s*1.02,'#8FA3B2')+p.on+A.sira(o.x,o.y+22,w||190*o.s,128*o.s,c||'#DDB074')+p.kol};
const kitap=(kk=1,c='#D94B45')=>X.kitapE(kk,c);
const kitapArka=(c='#EE8F3F',q=1)=>G(0,0,q,D('M-46,-30Q-22,-24 0,-30Q22,-24 46,-30V28Q22,34 0,28Q-22,34 -46,28Z',c)+ln('M0,-30V28',3)+ln('M-46,28q23,6 46,0q23,6 46,0',2,'#fff'));
const kitapK=(c='#D94B45',q=1)=>G(0,0,q,RS(-24,-32,48,64,c,4)+R(-14,-20,28,14,'#fff',2,1.6));
const panB=(w,h,zy,d,z)=>R(0,0,w,h,d||'#FBEFD6',0,0)+R(-4,zy,w+8,h-zy+4,z||'#DDB483',0,2.2);
const perde=(w,h,zy,c='#C93F39',o={})=>R(0,0,w,h,o.d||'#F3DDB8',0,0)+D(`M-4,${zy}H${w+4}V${h+4}H-4Z`,'#C08A50')+ln(`M-4,${zy+(h-zy)*.45}H${w+4}`,2,'#8E5F30')+[0,1].map(i=>{const q=i?`translate(${w},0) scale(-1,1)`:'';const pw=o.pw||w*.17;return`<g transform="${q}">`+S(`M-6,-6H${pw}C${pw},${zy*.4} ${pw*.8},${zy*.7} ${pw*.72},${zy+8}H-6Z`,c,-6,0)+ln(`M${pw*.3},30Q${pw*.32},${zy*.6} ${pw*.2},${zy}M${pw*.65},30Q${pw*.68},${zy*.6} ${pw*.48},${zy}`,2.2,koy(c,.7))+'</g>'}).join('')+S(`M-6,-6H${w+6}V34`+[...Array(6)].map((_,i)=>`Q${w-(i+.5)*w/6},${66} ${w-(i+1)*w/6-(i==5?6:0)},34`).join('')+'Z',koy(c,.92));
// el kuklaları: 0,0 alt orta; yük. ~200
const kGov=(c)=>S('M-34,-96C-60,-94 -92,-78 -96,-62C-98,-46 -78,-42 -70,-50C-60,-58 -50,-62 -44,-60C-44,-40 -52,-14 -58,0Q0,14 58,0C52,-14 44,-40 44,-60C50,-62 60,-58 70,-50C78,-42 98,-46 96,-62C92,-78 60,-94 34,-96Z',c,-7,-4)+ln('M-56,-10Q0,4 56,-10',2,koy(c,.65));
const gz=(x,y,r=5)=>O(x,y,r,'#2a2220',0)+O(x+1.6,y-1.8,1.7,'#fff',0);
const KU={ayi:()=>kGov('#A06C3E')+[-1,1].map(q=>ES(q*36,-176,17,17,'#A06C3E')+O(q*36,-176,8,'#D9A77A',1.8)).join('')+ES(0,-138,50,46,'#A06C3E',-6,-5)+E(0,-122,22,17,'#E8C49A',2)+E(0,-130,8,6,'#2a2220',0)+ln('M0,-124v6M-9,-116Q0,-108 9,-116')+gz(-19,-146)+gz(19,-146),
 tavsan:()=>kGov('#E9E4DC')+[-1,1].map(q=>rot(q*9,S('M-12,0C-20,-40 -12,-78 0,-80C12,-78 20,-40 12,0Z','#E9E4DC',-3,-2)+D('M-5,-8C-9,-36 -6,-62 0,-64C6,-62 9,-36 5,-8Z','#F2B5B5',1.6),q*20,-168)).join('')+ES(0,-138,46,42,'#F4F0EA',-5,-5)+E(0,-128,6,4.5,'#E58F8F',2)+ln('M0,-124v6M-9,-116Q0,-108 9,-116M-14,-122l-26,-5M-14,-118l-26,4M14,-122l26,-5M14,-118l26,4',2)+R(-6,-113,12,9,'#fff',1,1.8)+gz(-17,-145)+gz(17,-145),
 balik:()=>S('M-34,-60C-46,-40 -52,-14 -58,0Q0,14 58,0C52,-14 46,-40 34,-60Z','#3F78B5',-7,-4)+ln('M-56,-10Q0,4 56,-10',2,'#234a75')+S('M-62,-112C-96,-150 -108,-150 -112,-140C-104,-124 -104,-102 -112,-86C-108,-76 -92,-78 -62,-106Z','#3F78B5',-3,-3)+S('M-20,-150C-6,-186 30,-184 34,-154Z','#3F78B5',-3,-3)+S('M-72,-108C-50,-156 30,-172 74,-116C78,-110 78,-104 74,-98C34,-46 -48,-58 -72,-108Z','#5BA3DC',-6,-7)+ln('M26,-146Q12,-112 28,-74M-8,-124q-12,10 0,20M-28,-122q-12,10 0,20M8,-124q-12,10 0,20M-18,-96q-12,8 0,16',2.2,'#2F6394')+O(48,-122,10,'#fff',2)+gz(50,-121)+ln('M72,-100Q60,-92 52,-96'),
 ari:()=>[-1,1].map(q=>rot(q*50,S('M0,0C-26,-24 -26,-66 0,-78C26,-66 26,-24 0,0Z','#DCEFF8',-3,-3),q*30,-70)).join('')+clip('M-46,-86C-60,-50 -56,-20 -56,0Q0,14 56,0C56,-20 60,-50 46,-86Z',R(-70,-100,140,120,'#F5C842',0,0)+R(-70,-74,140,18,'#3b3431',0,0)+R(-70,-38,140,18,'#3b3431',0,0))+D('M-46,-86C-60,-50 -56,-20 -56,0Q0,14 56,0C56,-20 60,-50 46,-86Z')+ln('M-16,-172Q-22,-198 -36,-200M16,-172Q22,-198 36,-200',3)+O(-38,-200,6,'#3b3431',0)+O(38,-200,6,'#3b3431',0)+ES(0,-130,48,44,'#F5C842',-6,-5)+gz(-18,-138,6)+gz(18,-138,6)+E(-29,-120,7,5,'#F2A07A',0)+E(29,-120,7,5,'#F2A07A',0)+ln('M-12,-118Q0,-106 12,-118')};
const uKs=(x,y,q,ad)=>G(x,y,q,KU[ad]());
const tvc=(x,y,w,h,ic,ayak=1)=>(ayak?RS(x+w/2-40,y+h+8,80,12,'#4b535b',3):'')+RS(x-10,y-10,w+20,h+20,'#3b434b',6)+clip(rr(x,y,w,h,2),`<g transform="translate(${x},${y})">${ic}</g>`)+D(rr(x,y,w,h,2));
const elS=(x,y,q=1)=>O(x,y,16*q,'#F8D3AE');
const kagit=(x,y,w,h,ic,a=0)=>rot(a,RS(-w/2,-h/2,w,h,'#fff',2,-3,-3)+ic,x,y);
const fidan=(x,y,q=1)=>G(x,y,q,ln('M0,0C2,-40 -2,-80 0,-116',6)+ln('M0,0C2,-40 -2,-80 0,-116',3,'#8E5F3E')+[[-1,-46],[1,-62],[-1,-80],[1,-94]].map(([d,b])=>S(`M0,${b}C${d*14},${b-24} ${d*38},${b-24} ${d*48},${b-14}C${d*38},${b+6} ${d*14},${b+8} 0,${b}Z`,'#6DB35A',-2,-3,2.2)).join('')+S('M0,-108C-14,-126 -10,-146 0,-154C10,-146 14,-126 0,-108Z','#7DC267',-3,-2,2.2));
const supurge=(x,y,q=1,yon=1)=>G(x,y,q,`<g transform="scale(${yon},1)">`+M.supurge()+'</g>');
// kart: kollardan sonra çizilir, kenarda parmaklar
const kartTut=(o,cx,cy,w,ic,f='#fff')=>kisi({...o,dirsek:'asagi',sol:{hedef:[cx-w/2+6,cy+w*.2],el:'tut'},sag:{hedef:[cx+w/2-6,cy+w*.2],el:'tut'}})+RS(cx-w/2,cy-w/2,w,w,f,4,-2,-2,3.2)+`<g transform="translate(${cx},${cy})">${ic}</g>`+[-1,1].map(q=>[0,1,2].map(i=>RS(cx+q*(w/2-2)-13+q*3,cy+w*.2-14+i*10,26,10,'#F8D3AE',5,-2,-1,2)).join('')).join('');
const temas=async(ad,ks)=>{const fs=require('fs');const{chromium}=require('/opt/node-tools/node_modules/playwright');const b=await chromium.launch();const p=await b.newPage({viewport:{width:1560,height:600}});for(let i=0;i<ks.length;i+=12){await p.setContent(`<style>*{margin:0}body{display:grid;grid-template-columns:repeat(3,514px);gap:8px;font:15px sans-serif;align-content:start}img{width:514px}</style>`+ks.slice(i,i+12).map(q=>`<div>${q}<br><img src="data:image/png;base64,${fs.readFileSync(`/tmp/w/ciz/b1/png/${q}.png`).toString('base64')}"></div>`).join(''));await p.waitForTimeout(150);await p.screenshot({path:`/tmp/w/ciz/b1/t/${ad}_${i/12}.png`,fullPage:true})}await b.close()};
const kos=async(L,ad)=>{const s=process.argv.slice(2);const Mm={},ks=Object.keys(L).filter(q=>!s.length||s.some(z=>q.endsWith(z)));for(const q of ks)Mm[q+'_y']=L[q];await X.baski(Mm,'/tmp/w/ciz/b1/png');await temas(ad,Object.keys(Mm))};
module.exports={kartTut,...X,X,e1,H,N6,N16,N18,N19,U2,J,k,kk,kal,pk,oturt,sirada,kitapArka,kitapK,panB,perde,KU,uKs,gz,tvc,elS,kagit,fidan,supurge,kos,balon:x1.balon,uz};

const D0='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const K=require(D0+'kisi.js');
const libs={...JSON.parse(process.argv[2]||'{}')};const L={};let it=[];
for(const[k,f]of Object.entries(libs)){let m;const sx=process.exit;try{m=require(D0+f)}catch(e){console.log(f,e.message);continue}
 for(const n in m)if(typeof m[n]=='function'&&!/uret|kos|basla|calis|hazir/.test(n)){let s;try{s=m[n]()}catch(e){continue}if(typeof s=='string')s=s.replace(/id="([^"]+)"/g,(_,a)=>'id="'+k+n+a+'"').replace(/url\(#([^)]+)\)/g,(_,a)=>'url(#'+k+n+a+')');if(typeof s=='string'&&s.includes('<')&&!/NaN|undefined/.test(s))it.push([k+'.'+n,s])}}
const C=10,c=150;for(let p=0;p*70<it.length;p++){const a=it.slice(p*70,p*70+70);L['kat'+p]=()=>[C*c,Math.ceil(a.length/C)*c,'<rect width="1500" height="1050" fill="#eee"/>'+a.map(([n,s],i)=>`<g transform="translate(${i%C*c+c/2},${(i/C|0)*c+80}) scale(.5)">${s}</g>`+K.T(i%C*c+c/2,(i/C|0)*c+146,n,13)+`<rect x="${i%C*c}" y="${(i/C|0)*c}" width="${c}" height="${c}" fill="none" stroke="#999"/>`).join('')]}
K.baski(L,'/tmp/w/ciz/k07/kat/obj');

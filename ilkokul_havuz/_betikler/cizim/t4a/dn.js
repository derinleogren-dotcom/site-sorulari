const P=require('./p.js'),NS=require('./nes.js'),Z=require('./sek.js');const L=P;
const all={};for(const[k,o]of[['M',P.M],['N',P.N],['oN',P.H.N],['B',P.H.B],['S',P.S],['A',NS.A],['N2',NS.N2],['fN',NS.N],['fB',NS.B],['Z',Z.Z||Z],['ns',NS.M]])for(const n in o){let v=o[n];try{if(typeof v=='function')v=v();if(typeof v=='string'&&v.startsWith('<'))all[k+'.'+n]=v}catch(e){}}
const ks=Object.keys(all),c=11;let s='';ks.forEach((k,i)=>{const x=80+(i%c)*150,y=90+(i/c|0)*165;s+=P.G(x,y,.6,all[k])+P.T(x,y+88,k,17)});
P.basla(async()=>{await P.uret('t4a_d',{hep:[1700,Math.ceil(ks.length/c)*165+20,s]})}).then(()=>console.log(ks.length));

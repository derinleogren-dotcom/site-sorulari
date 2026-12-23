const n=require('./nes.js'),{G,T,M,A,N,N2,B,O}=n;const o=require('./obj.js');let l;
n.basla(async()=>{const S=[['M',M],['A',A],['N',N],['N2',N2],['B',B],['W',o.W||{}],['LV',n.LV||{}],['P',n.P||{}]];
for(const[nm,q]of S){let s='',i=0;for(const k of Object.keys(q)){let v='';try{v=typeof q[k]=='function'?q[k]():q[k]}catch(e){continue}if(typeof v!='string'||/NaN|undefined/.test(v))continue;const sc=nm=='B'||nm=='W'?.6:1;s+=G(75+(i%10)*145,90+(i/10|0)*165,nm=='LV'||nm=='P'?.6:sc,v)+T(75+(i%10)*145,165+(i/10|0)*165,k,16);i++}
if(i)await n.uret('s25/gal',{[nm]:[1460,165*Math.ceil(i/10)+20,s]});console.log(nm,i)}})

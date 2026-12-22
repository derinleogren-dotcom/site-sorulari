const e=require('./e.js');const{basla,uret,Y,HV,G,T,kusb,M,I,N,K}=e;
basla(async()=>{const l=[...Object.entries(Y).map(([k,v])=>[k,k=='muze'?v():k=='apt'?v():v,60]),...Object.entries(HV),['kusb',kusb(0,0,0)],...Object.entries(I).map(([k,v])=>['I'+k,typeof v=='function'?v(60):v]),...['koltuk','sirt','koli','bulut','fidan'].map(k=>['M'+k,M[k]()])];
await uret('s4b/sp',{x:[1600,1300,l.map(([k,v,d],i)=>{const x=80+(i%10)*160,y=90+Math.floor(i/10)*200;return G(x,y+(d||0),.9,v)+T(x,y+90,k,26)}).join('')]})});

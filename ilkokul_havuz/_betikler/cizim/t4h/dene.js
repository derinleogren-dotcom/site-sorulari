const b=require('./b.js');const h=require('./hay.js');
b.W('t4h/den',()=>{const L=[...Object.keys(b.Y).map(k=>[k,b.Y[k]()||'']),['fil',h.fil],['zur',h.zurafa],['peng',b.EK.I.penguen],['keks',b.X.robotk]];return{a:[1000,1100,L.map((q,i)=>b.G(120+(i%4)*250,140+Math.floor(i/4)*210,.95,q[1])+b.T(120+(i%4)*250,30+Math.floor(i/4)*210,q[0],20)).join('')]}});

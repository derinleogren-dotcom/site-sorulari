const g=require('./og.js');const{N,P,LV,B,lev,G,T,uret,basla,F,yuz}=g;let s='',i=0;const put=(n,c,k=1,dy=0)=>{const x=65+(i%10)*125,y=70+Math.floor(i/10)*150;s+=G(x,y+dy,k,c)+T(x,y+85,n,15);i++};
basla(async()=>{for(const k in N){let v=N[k];if(typeof v=='function')v=v();if(v)put(k,v)}
i=Math.ceil(i/10)*10;for(const k in B)put(k,typeof B[k]=='function'?B[k]():B[k],.65,45);['menekse','kaktus','sardunya','cic1'].forEach(k=>put(k,g[k](),.7,55));for(const k in F)put(k,yuz(0,0,55,F[k]));
i=Math.ceil(i/10)*10;[LV.uyari(P.cocuk2()),LV.uyari(P.tren()),LV.uyari(P.inek()),LV.uyari(P.isci()),LV.uyari(P.isik()),LV.uyari(P.yaya()),LV.yasak(P.bis()),LV.yasak(P.yaya()),LV.mecbur(P.bis('#fff')),LV.mecbur(P.yetcoc()),LV.panel(P.arti()),LV.panel(P.catal()),LV.panel(P.pompa()),LV.yayag(),LV.girme(),LV.park(),LV.P(),LV.toplan(),LV.kare(P.otobus(),1.25),LV.kare(P.yatak(),1.25),LV.kare(P.kale(),1.25,'#7A4B2A')].forEach((v,j)=>put('l'+j,v,.58));
await uret('_h2/d',{x:[1270,150*(Math.floor(i/10)+1),s]})});

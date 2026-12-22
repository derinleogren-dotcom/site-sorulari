const h=require('./h.js');const{X,G,T,basla,uret}=h;let s='',i=0;for(const k in X){const x=70+(i%9)*125,y=75+Math.floor(i/9)*150;s+=G(x,y,1,X[k])+T(x,y+80,k,15);i++}
s+=G(1050,700,1,h.LV.yasak(h.kamyonP()));basla(()=>uret('h3x',{x:[1160,830,s]}));

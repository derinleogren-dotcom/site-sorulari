const o=require('./o.js');const{X,T,R}=o;const L={t_el:()=>[900,300,R(0,0,900,300,'#dde',0,0)+Object.keys(X.EL).map((k,i)=>X.el(k,60+i*110,140,0,2.2,{kol:'#4F8FCB'})+T(60+i*110,290,k,20)).join('')]};
o.baski(L,__dirname+'/t');

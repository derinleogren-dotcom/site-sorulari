const g=require('./base.js');const{G,T,R}=g;
const cal=(n,f)=>{try{const r=typeof f=='function'?f():f;return typeof r=='string'?r.replace(/undefined/g,'0'):''}catch(e){return ''}};
const X={};const sh=(ad,ob,dy=0,k=.75)=>{const e=Object.keys(ob);let s='';e.forEach((n,i)=>{const x=i%14*100+50,y=Math.floor(i/14)*105+50;s+=G(x,y+dy,k,cal(n,ob[n]))+T(x,y+50,n,13)});X[ad]=[1400,Math.ceil(e.length/14)*105+10,s]};
sh('N',g.N);sh('A',g.A);sh('M',g.M);sh('N2',g.N2);sh('B',g.B,30,.45);sh('S',g.S);
const e=g.ek;let s='';Object.keys(g.F).forEach((n,i)=>s+=g.yuz(60+i*110,60,45,g.F[n])+T(60+i*110,125,n,14));
['tavuk','inek','hortum','tren','vapur','capa','pati','ayak','mikro','gezegen','ay','bulut'].forEach((n,i)=>{try{s+=G(80+i%7*180,230+Math.floor(i/7)*170,.8,e[n](0,0,1))+T(80+i%7*180,300+Math.floor(i/7)*170,n,14)}catch(q){}});X.Z=[1300,520,s];
g.yaz('_ikon',X);

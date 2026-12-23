const y=require('./y.js'),q=require('./p.js'),z=require('./sek.js');const{K,C,st,pat,R,O,E,D,G,T,ln,poly,gen,sar,pin,rot}=y;const PM=q.M,Z=z.Z,par=z.par;
const nv='#1d2b53';
// kağıt biçimleri (x,y,w,h,çizgi y'leri)
const SK={
duz:(f='#fff',r=8)=>(x,y,w,h)=>R(x,y,w,h,f,r,3.5),
cerceve:(f,c,r=16)=>(x,y,w,h)=>R(x,y,w,h,c,r,3.5)+R(x+13,y+13,w-26,h-26,f,r*.5,2.5),
kup:(f='#F3EFE4')=>(x,y,w,h)=>{let d=`M${x+6},${y}L${x+w-4},${y+7}L${x+w},${y+h-12}`;const n=Math.round(w/34);for(let i=n-1;i>=0;i--)d+=`L${x+i*w/n+(i%3)*3},${y+h-(i%2?2:13)}`;return D(d+'Z',f,3.5)},
cizgili:(f='#FFFEF6',sp,mar=1)=>(x,y,w,h,L)=>R(x,y,w,h,f,8,3.5)+L.map(v=>ln(`M${x+3},${v}H${x+w-3}`,2,'#B5D2EA')).join('')+(mar?ln(`M${x+30},${y+3}V${y+h-3}`,2.5,'#E08A86'):'')+(sp?y0sp(x+16,y,w-32,Math.round(w/52)):''),
};
const y0sp=(...a)=>y.spiral(...a);
function kart(x,yy0,w,o){const s=o.s||32,pd=o.pd||42,lh=(o.lh||1.42)*s,iw=o.icw||0,tw=w-2*pd-iw;let yy=yy0+(o.ust||34),S='',L=[];
 if(o.bas){const bs=o.bs||s+6,l=sar(o.bas,bs,w-2*pd);l.forEach((t,i)=>S+=T(x+w/2,yy+bs*.95+i*bs*1.25,t,bs,'middle',o.bc||'#222'));yy+=l.length*bs*1.25+(o.ba??16)}
 if(o.bos){yy+=46;S+=ln(`M${x+w*.2},${yy}H${x+w*.8}`,3.5,'#555');yy+=26}
 const y1=yy;(o.p||[]).forEach((p,k)=>{const t=typeof p=='string'?{t:p}:p,ind=t.n?gen(t.n+' ',s,700):0,l=sar(t.t,s,tw-ind,t.b||400);if(t.n)S+=T(x+pd,yy+s*.95,t.n,s,'start','#222',700);l.forEach((a,i)=>{const by=yy+s*.95+i*lh;if(!t.yok)S+=T(t.a=='middle'?x+pd+tw/2:t.a=='end'?x+w-pd:x+pd+ind,by,a,s,t.a||'start',t.c||o.c||'#222',t.b||400);L.push(by+s*.32)});if(t.ek)S+=t.ek(x+pd+ind,yy+s*.6,tw-ind,l.length*lh);yy+=l.length*lh+(o.ara??0)});
 if(o.imza){S+=T(x+w-pd,yy+s*.95+(o.ia||0),o.imza,s+1,'end',o.c||'#222',700);L.push(yy+s*1.27);yy+=lh+(o.ia||0)}
 const y2=Math.max(yy-(o.ara??0),y1+(o.ich||0)),h=o.h||y2-yy0+(o.alt||30);
 if(o.ic)S+=G(x+w-pd-iw/2+12,o.icy?yy0+o.icy:(y1+y2)/2,o.ick||1,o.ic);
 return{S:(o.sek||SK.duz())(x,yy0,w,h,L)+S,h,y1,y2}}
// tek kart sayfası
const tek=(o,W=900,m=20)=>{const k=kart(m,m+(o.top||0),W-2*m,o);return[W,Math.ceil(k.h+2*m+(o.top||0)+(o.bot||0)),k.S+(o.ustu?o.ustu(k):'')]};
const mantar=(o,W=900)=>{const k=kart(64,64,W-128,o);return[W,k.h+128,y.mantar(W,k.h+128)+k.S+pin(100,88)+pin(W-100,88,C.mav)]};
const nl=(l)=>l.map((t,i)=>({n:`${i+1}.`,t}));
const oval=(x,yy,t,s=30,f='#fff')=>y.etk(x,yy,t,s,f);
const ok2=(x1,y1,x2,y2,w=7,c=K)=>y.ok(x1,y1,x2,y2,w,c);
module.exports={...y,PM,Z,par,SK,kart,tek,mantar,nl,nv,ok2,kart0:y.kart};

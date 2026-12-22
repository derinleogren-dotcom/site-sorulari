const{Y,l,dz}=require('./y.js');const M={};const W=280,h=390;
const ps=fs=>()=>Y.pn(fs,null);
M._a=ps([(w,h)=>Y.selale(w,h),(w,h)=>Y.magara(w,h),(w,h)=>Y.gol(w,h)]);
M._b=ps([(w,h)=>Y.nehir(w,h),(w,h)=>Y.gok(w,h)+Y.kopru(w/2,300,.7),(w,h)=>Y.gok(w,h)+Y.kule(w/2,370,1)]);
M._c=ps([(w,h)=>Y.gok(w,h)+Y.hamam(w/2,300,.8),(w,h)=>Y.gok(w,h)+Y.hamam(w/2,300,.8,{kirik:1}),(w,h)=>Y.gok(w,h)+Y.cesme(w/2,370,1.05)]);
M._d=ps([(w,h)=>Y.gok(w,h)+Y.konak(w/2,300,.9),(w,h)=>Y.gok(w,h)+Y.kale(w/2,300,1.1),(w,h)=>Y.gok(w,h)+Y.cesme(w/2,370,1.05,{kitabe:1})]);
Y.bas(M,'b0');

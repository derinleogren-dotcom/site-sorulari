const l=require('./lib.js');const {K,c,R,C,E,L,P,Q,T,G,N,eye}=l;
// sade banknot
const BN={10:['#E0655A','#F9D5CF'],50:['#EE9A3E','#FBE3C4'],100:['#4F93CF','#D5E7F6'],200:['#A06FB8','#EBDBF2']};
const note=(x,y,v,w=180,h=92)=>{const [f,b]=BN[v];return R(x,y,w,h,f,6)+R(x+8,y+8,w-16,h-16,b,3)+Q(`M${x+18} ${y+20}l9 ${h/2-20}l-9 ${h/2-20}M${x+w-18} ${y+20}l-9 ${h/2-20}l9 ${h/2-20}`,2.5,f)+E(x+w/2,y+h/2,Math.min(w*.29,46),h*.33,'#fff')+T(x+w/2,y+h/2,v,Math.min(40,w*.22))};
const noteV=(v,w=104,h=220)=>{const [f,b]=BN[v];return R(-w/2,-h,w,h,f,6)+R(-w/2+8,-h+8,w-16,h-16,b,3)+E(0,-h+42,w/2-14,26,'#fff')+T(0,-h+42,v,34)+C(0,-h*.42,26,'none')+Q(`M${-w/2+18} -22q8 -14 17 0t17 0t17 0`,2.5,f)};
const scr=(x,y,w,h,s,o={})=>R(x,y,w,h,o.cer||'#C9CFD4',10)+R(x+9,y+9,w-18,h-18,'#23323B',5)+(s===''?'':(()=>{s=String(s);const dw=o.dw||26,tw=s.length*dw*1.4-dw*.4,X=o.dx!==undefined?x+o.dx:x+(w-tw)/2,dh=dw*1.75;return [...s].map((d,i)=>l.seg(X+i*dw*1.4-(d=='1'?dw*.42:0),y+(h-dh)/2,dw,dh,d,o.col||'#8CF08A',dw*.24)).join('')})());
const bos=(x,y,w,h,r=6)=>R(x,y,w,h,'#fff',r,'stroke-dasharray="9 7"');
const cloud=(x,y,s,f='#fff')=>G(x,y,s,P('M-50 20Q-72 18 -66 0Q-62 -16 -44 -14Q-36 -40 -8 -34Q10 -52 30 -32Q56 -34 54 -10Q72 -4 62 12Q58 20 46 20Z',f));
const tree=(x,y,s=1,f='#6FB06A')=>G(x,y,s,R(-6,-24,12,24,'#8A5A34')+P('M0 -110L32 -60H18L40 -20H-40L-18 -60H-32Z',f));
const grass=(y,w,h,f='#CFE8B8')=>R(-5,y,w+10,h,f);
const kare=(x,y,s,f='#fff')=>R(x,y,s,s,f);
const brush=(x,y,rot,col)=>G(x,y,1,R(-6,-120,12,90,'#D9A867',5)+R(-9,-34,18,18,c.gr,2)+P('M-9 -16H9Q12 6 0 22Q-12 6 -9 -16Z',col),rot);
const paper=(x,y,w,h,f='#fff',ro=0,b='')=>G(x+w/2,y+h/2,1,R(-w/2,-h/2,w,h,f,8)+b,ro);
const cik=(x,y,s,col)=>G(x,y,s,l.flower(col,14));
module.exports={...l,BN,note,noteV,scr,bos,cloud,tree,grass,kare,brush,paper,cik};

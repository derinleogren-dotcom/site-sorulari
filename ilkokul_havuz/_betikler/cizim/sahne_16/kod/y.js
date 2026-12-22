const b=require('./b.js');const{C,R,O,E,D,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,P,kos,s,N,M,A,N2,n3,limb}=b;const y={};
const el1=(x,Y,a,bb)=>E(x,Y,a,bb||a*.16,'#6b5a45',0,'opacity=".25"');
y.golge=el1;
// yığın: path içini altıgen dizi ile doldur
y.yig=(d,x0,y0,x1,y1,r,fn,arka='#fff',sw=2.6,j=.18,t=3)=>{const rn=s.rast(t);let q='',i=0;for(let yy=y0;yy<=y1+r;yy+=r*1.62,i++)for(let x=x0+(i%2?r:0);x<=x1+r;x+=r*2)q+=fn(x+(rn()-.5)*r*j,yy+(rn()-.5)*r*j,rn());return clip(d,D(d,arka,0)+q)+D(d,'none',sw)};
y.nohut=(r)=>(x,yy,u)=>rot(u*360,O(0,0,r,'#E9CF9A',1.6)+ln(`M${-r*.5},${r*.3}q${r*.5},${-r*.5} ${r},0`,1.4,'#B08F55'),x,yy);
y.ceviz=(k,x,yy,a=0)=>rot(a,n3.ceviz(),x,yy,k);
// tezgâh önden
y.tezgah=(w,yy,h,f='#D19A5E',o={})=>{let q=R(-5,yy,w+10,h-yy+10,koy(f,.84),0,2.6);const n=o.n||9;for(let i=1;i<n;i++)q+=ln(`M${w*i/n},${yy}V${h}`,1.8,koy(f,.66));return q+D(`M-5,${yy-(o.d??26)}H${w+5}V${yy}H-5Z`,f)+ln(`M40,${yy-(o.d??26)*.6}q120,-4 240,0t200,1M560,${yy-(o.d??26)*.35}q100,-4 180,0t120,0`,1.7,koy(f,.82))+R(-5,yy,w+10,13,koy(f,.92),0,2.4)};
y.kart=(x,yy,w,h,t,sz=30,o={})=>RS(x-w/2,yy-h/2,w,h,o.f||'#fff',o.r??5,-3,-3)+(t?T(x,yy+sz*.36,t,sz):'');
y.karo=(w,yz,f='#E8F1F2',a=60)=>{let q=R(0,0,w,yz,f,0,0);for(let x=a;x<w;x+=a)q+=ln(`M${x},0V${yz}`,1.6,koy(f,.86));for(let z=a;z<yz;z+=a)q+=ln(`M0,${z}H${w}`,1.6,koy(f,.86));return q};
y.ladin=0;
y.kasa=(x,yy,w,h,f='#D9A265',o={})=>{let q='';const n=o.n||3,b=h/n;q+=R(x-w/2,yy-h,w,h,koy(f,.6),0,2.4);for(let i=0;i<n;i++)q+=RS(x-w/2,yy-h+i*b+2,w,b-6,f,2,-5,-3,2.4);return q+RS(x-w/2-3,yy-h-4,15,h+4,koy(f,.92),2,-3,0,2.4)+RS(x+w/2-12,yy-h-4,15,h+4,koy(f,.92),2,-3,0,2.4)};
y.lale=(x,yy,k,f,L=0,a=0,o={})=>rot(a,(L?ln(`M0,12V${L}`,6.5,'#2f5e2b')+ln(`M0,12V${L}`,3.4,'#6DB35A'):'')+(o.yap?S(`M0,${L*.95}C-26,${L*.7} -24,${L*.45} -16,${L*.3}C-6,${L*.5} -2,${L*.7} 0,${L*.95}Z`,'#6DB35A',-2,-2,2)+S(`M0,${L*.95}C24,${L*.75} 26,${L*.55} 20,${L*.4}C8,${L*.55} 3,${L*.75} 0,${L*.95}Z`,'#5FA552',-2,-2,2):'')+S('M-17,-18C-22,6 -10,15 0,15C10,15 22,6 17,-18L8,-6L0,-22L-8,-6Z',f,-4,-3,2.2)+ln('M-8,-6Q-6,6 0,14M8,-6Q6,6 0,14',1.6,koy(f,.65)),x,yy,k);
y.elma=(x,yy,k,f='#D94B45',a=0)=>rot(a,n3.elma(f,koy(f,.8)),x,yy,k);
y.port=(x,yy,r,o={})=>ES(x,yy,r,r*.97,'#F5982F',-r*.16,-r*.16,2.3)+[[-.4,-.1],[.1,.3],[.35,-.25],[-.15,.55],[-.05,-.4]].map(q=>O(x+q[0]*r,yy+q[1]*r,1.2,'#B5621C',0)).join('')+(o.sap===0?'':D(`M${x-4},${yy-r+5}l4,-4l4,4l-4,3Z`,'#4C8A35',1.4));
y.limon=(x,yy,k,a=0)=>rot(a,b.W.limon(),x,yy,k);
y.levhaT=(x,yy,w,h,t,sz,bacak)=>(bacak?RS(x-6,yy+h/2-4,12,bacak,'#A8733F',1,-3,0):'')+RS(x-w/2,yy-h/2,w,h,'#fff',6,-4,-4)+(t?T(x,yy+sz*.36,t,sz):'');
y.tepe=(yy,f='#A9D18E',f2='#8FC477')=>D(`M-5,${yy+8}V${yy-40}Q140,${yy-100} 300,${yy-46}T640,${yy-52}T905,${yy-44}V${yy+8}Z`,f,2.2);
y.sarkac=0;
y.cevre=(w,h,u,o={})=>s.gok(w,h,o.g||'#CDEBFA')+(o.tepe===0?'':y.tepe(u))+R(-5,u,w+10,h-u+10,o.c||'#9ACB73',0,2.4)+s.cim(w,u,h,o.n||22,o.c||'#9ACB73',o.t||7);
y.ustSahne=(w,h,f,n,t)=>s.ahsap(w,h,f,n,t);
// kâse/bardak
y.bardak=(x,yy,w,h,dolu,o={})=>{const a=w/2,bb=w*.38,m=dolu==null?0:dolu;const X=t=>bb+(a-bb)*t;let q=E(x,yy+1,bb+8,5,'#6b5a45',0,'opacity=".25"')+D(`M${x-a},${yy-h}L${x-bb},${yy-3}Q${x},${yy+5} ${x+bb},${yy-3}L${x+a},${yy-h}Z`,'#F4FBFE',0,'none',o.ic||m?'':'opacity=".5"');if(o.ic)q+=o.ic;if(m)q+=D(`M${x-X(m)+4},${yy-h*m}L${x-bb+4},${yy-9}Q${x},${yy-2} ${x+bb-4},${yy-9}L${x+X(m)-4},${yy-h*m}Z`,o.sf||'#F7DE5E',0)+E(x,yy-h*m,X(m)-4,5,koy(o.sf||'#F7DE5E',.93),1.8);return q+D(`M${x-a},${yy-h}L${x-bb},${yy-3}Q${x},${yy+5} ${x+bb},${yy-3}L${x+a},${yy-h}`)+E(x,yy-h,a,o.ry??6,'none',2.4)+ln(`M${x-a+10},${yy-h+20}L${x-bb+8},${yy-22}`,3,'#fff')};
s.ahir=(x,Y,k=1)=>G(x,Y,k,RS(-120,-130,240,130,'#C5483F',0,-30,0)+[-90,-60,-30,30,60,90].map(a=>ln(`M${a},-130V0`,1.6,'#96322B')).join('')+S('M-140,-126L-100,-196L0,-232L100,-196L140,-126Z','#8B5A3C',-6,-4)+RS(-38,-92,76,92,'#9A3A30',0)+ln('M-38,-92L38,0M38,-92L-38,0M0,-92V0',4,'#fff')+R(-38,-92,76,92,'none',0,3.4)+R(-22,-178,44,34,'#6B3A2A',2,2.6)+ln('M-22,-178L22,-144M22,-178L-22,-144',2.6,'#fff'));
// üç panel
y.uc=(l,et,h=286,o={})=>{const w=286,g=17;let q='';l.forEach((f,i)=>{const x=5+i*(w+g);q+=s.panel(x,6,w,h,f(w,h))+T(x+w/2,h+48,et[i],30)});return[900,h+66,q]};
y.iki=(f1,f2,h=440)=>{const w=436;return[900,h+12,s.panel(6,6,w,h,f1(w,h))+s.panel(458,6,w,h,f2(w,h))]};
// oturan köpek, taban y=0, boy ~230
s.kopek=(f,g,o={})=>{const c=koy(f,.72),yv=o.yavru;const B=yv?-66:-118;return ln(`M34,-14C74,-10 84,-40 74,-66`,15)+ln(`M34,-14C74,-10 84,-40 74,-66`,10,f)+S(`M-46,0C-62,-50 ${yv?-40:-46},${B-14} -26,${B-28}H26C${yv?40:46},${B-14} 62,-50 46,0Z`,f,-6,-3)+D(`M-20,${B+44}C-24,${B} -14,${B-22} 0,${B-24}C14,${B-22} 24,${B} 20,${B+44}Q0,${B+58} -20,${B+44}Z`,g,0)+S('M-58,-2C-64,-34 -44,-50 -30,-36L-26,0Z',f,-3,-2)+S('M58,-2C64,-34 44,-50 30,-36L26,0Z',f,-3,-2)+[-15,15].map(a=>S(`M${a-11},${B+34}L${a-10},-10Q${a-14},2 ${a},3Q${a+14},2 ${a+10},-10L${a+11},${B+34}`,g,-3,0)+ln(`M${a-4},2v-7M${a+4},2v-7`,1.8)).join('')
+(o.tasma?S(`M-28,${B-22}Q0,${B-8} 28,${B-22}V${B-10}Q0,${B+4} -28,${B-10}Z`,o.tasma,-2,-2):'')+G(0,B-(yv?62:66),yv?1:1,S('M-46,0C-48,-40 -26,-54 0,-54C26,-54 48,-40 46,0C44,28 26,42 0,42C-26,42 -44,28 -46,0Z',f,-6,-6)+D('M-9,-52C-8,-30 -8,-18 -20,0C-32,20 -20,40 0,41C20,40 32,20 20,0C8,-18 8,-30 9,-52Z',g,0)+S('M-34,-46C-60,-54 -74,-20 -66,22C-52,34 -42,10 -40,-14Z',c,-3,-3)+S('M34,-46C60,-54 74,-20 66,22C52,34 42,10 40,-14Z',c,-3,-3)+[-20,20].map(a=>E(a,-10,yv?6.5:5.4,yv?8.5:7,'#2a2220',0)+O(a+2,-13,2,'#fff',0)).join('')+S('M-11,4C-11,-4 11,-4 11,4C11,12 4,16 0,16C-4,16 -11,12 -11,4Z','#3a2c26',-2,-3,2.2,'#1f1612')+(o.agiz==0?ln('M0,16v6M0,22q-8,8 -16,1M0,22q8,8 16,1',2.4):D('M-13,22Q0,30 13,22Q10,38 0,38Q-10,38 -13,22Z','#8E3B34',2.2)+D('M-6,30Q0,26 6,30Q6,42 0,42Q-6,42 -6,30Z','#EE8F96',2)+ln('M0,16v8M0,24q-8,6 -16,-1M0,24q8,6 16,-1',2.4)))};
module.exports={...b,y};

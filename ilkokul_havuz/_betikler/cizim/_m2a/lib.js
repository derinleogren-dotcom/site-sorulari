const m=require('./base.js');const{K,c,e,r,p,l,g,rep,st,NS}=m;
const b1=require('../_b1/lib.js');
const D='stroke-dasharray="9 7"';
const tx=(x,y,s,z=30,o={})=>`<text x="${x}" y="${y+z*.36}" font-size="${z}" font-weight="${o.w||'bold'}" text-anchor="${o.a||'middle'}" fill="${o.f||'#2b2f36'}" stroke="none">${s}</text>`;
const f1=n=>(+n).toFixed(1);
const poly=(pts,f,z='')=>p('M'+pts.map(q=>f1(q[0])+' '+f1(q[1])).join('L')+'Z',f,z);
const mix=(h,k)=>{if(h.length==4)h='#'+[...h.slice(1)].map(q=>q+q).join('');const n=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const to=k>0?255:0,a=Math.abs(k);return '#'+n.map(v=>Math.round(v+(to-v)*a).toString(16).padStart(2,'0')).join('')};
const head=(x,y,a,s,col)=>`<path d="M${f1(x)} ${f1(y)}L${f1(x-s*Math.cos(a-.45))} ${f1(y-s*Math.sin(a-.45))}L${f1(x-s*Math.cos(a+.45))} ${f1(y-s*Math.sin(a+.45))}Z" fill="${col}" stroke="none"/>`;
const ar=(x1,y1,x2,y2,col=K,w=4,hs)=>{const a=Math.atan2(y2-y1,x2-x1),s=hs||w*3.8;return l(x1,y1,x2-s*.8*Math.cos(a),y2-s*.8*Math.sin(a),st(col,w))+head(x2,y2,a,s,col)};
const qarc=(x1,y1,x2,y2,h,col,w=4)=>{const mx=(x1+x2)/2,cy=(y1+y2)/2-h*2,a=Math.atan2(y2-cy,x2-mx),s=w*3.8;return p(`M${x1} ${y1}Q${mx} ${cy} ${f1(x2-s*.8*Math.cos(a))} ${f1(y2-s*.8*Math.sin(a))}`,'none',st(col,w))+head(x2,y2,a,s,col)};
const bos=(x,y,w,h,rx=8,f='#fff')=>r(x,y,w,h,f,rx,D);
// ---- 3B: x sağ, y derin, z yukarı
const cam=(yaw,pitch,s,ox,oy)=>{const a=yaw*Math.PI/180,b=pitch*Math.PI/180;
 const rot=([x,y,z])=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a),z];
 const P=v=>{const[x,y,z]=rot(v);return[ox+s*x,oy-s*(z*Math.cos(b)+y*Math.sin(b))]};
 P.vis=n=>{const[x,y,z]=rot(n);return -y*Math.cos(b)+z*Math.sin(b)};P.rot=rot;P.s=s;return P};
const sub=(a,b)=>a.map((v,i)=>v-b[i]),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm=a=>{const n=Math.hypot(...a);return a.map(v=>v/n)},mean=v=>[0,1,2].map(i=>v.reduce((s,q)=>s+q[i],0)/v.length);
const solid=(P,V,F,col)=>{const C=mean(V);return F.map(f=>{const q=f.map(i=>V[i]);let n=nrm(cr(sub(q[1],q[0]),sub(q[2],q[0])));if(dot(n,sub(mean(q),C))<0)n=n.map(v=>-v);if(P.vis(n)<=.001)return'';const x=P.rot(n)[0];return poly(q.map(P),mix(col,n[2]>.9?.42:x<-.05?(x<-.6?-.2:.16):(x>.6?-.2:.05)))}).join('')};
const box=(P,[x,y,z],[a,b,h],col)=>{const V=[];for(const k of[0,h])V.push([x,y,z+k],[x+a,y,z+k],[x+a,y+b,z+k],[x,y+b,z+k]);return solid(P,V,[[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],col)};
const pyr=(P,[x,y,z],a,h,col)=>solid(P,[[x,y,z],[x+a,y,z],[x+a,y+a,z],[x,y+a,z],[x+a/2,y+a/2,z+h]],[[0,1,2,3],[0,1,4],[1,2,4],[2,3,4],[3,0,4]],col);
// üçgen prizma: taban eni a (x), uzunluk L (y), yükseklik h
const tri=(P,[x,y,z],a,L,h,col)=>solid(P,[[x,y,z],[x+a,y,z],[x+a/2,y,z+h],[x,y+L,z],[x+a,y+L,z],[x+a/2,y+L,z+h]],[[0,1,2],[3,4,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]],col);
const hull=q=>{q=q.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const h=(s)=>{const o=[];for(const v of s){while(o.length>1&&(o.at(-1)[0]-o.at(-2)[0])*(v[1]-o.at(-2)[1])-(o.at(-1)[1]-o.at(-2)[1])*(v[0]-o.at(-2)[0])<=0)o.pop();o.push(v)}o.pop();return o};return h(q).concat(h(q.slice().reverse()))};
const ring=(A,ax,R,n=90)=>{const u=nrm(cr(ax,Math.abs(ax[2])>.9?[1,0,0]:[0,0,1])),v=cr(ax,u);return Array.from({length:n},(_,i)=>{const t=i*2*Math.PI/n;return A.map((q,j)=>q+R*(u[j]*Math.cos(t)+v[j]*Math.sin(t)))})};
const cyl=(P,A,B,R,col,cap)=>{const ax=nrm(sub(B,A)),q=[ring(A,ax,R).map(P),ring(B,ax,R).map(P)];const k=P.vis(ax)>0?1:0;return poly(hull(q[0].concat(q[1])),col)+poly(q[k],cap||mix(col,.42))};
const cone=(P,A,B,R,col)=>{const ax=nrm(sub(B,A)),q=ring(A,ax,R).map(P);return poly(hull(q.concat([P(B)])),col)+(P.vis(ax)<-.001?poly(q,mix(col,.42)):'')};
const sph=(P,A,R,col)=>{const[x,y]=P(A),q=R*P.s;return ball(x,y,q,col)};
const ball=(x,y,q,col)=>c(x,y,q,col)+p(`M${x+q*.5} ${y-q*.866}A${q} ${q} 0 0 1 ${x-q*.5} ${y+q*.866}A${q*1.45} ${q*1.45} 0 0 0 ${x+q*.5} ${y-q*.866}Z`,mix(col,-.13),NS)+e(x-q*.38,y-q*.42,q*.2,q*.13,mix(col,.6),NS+` transform="rotate(-40 ${x-q*.38} ${y-q*.42})"`)+c(x,y,q);
// yüzeye daire: merkez, normal, yarıçap
const dot3=(P,A,n,R,col=K)=>poly(ring(A,n,R,40).map(P),col,NS);
const zar=(P,[x,y,z],a,col='#FFFFFF',dc=K)=>{const d=a*.26,R=a*.085,m=a/2;const f={1:[[0,0]],2:[[-1,-1],[1,1]],3:[[-1,-1],[0,0],[1,1]],4:[[-1,-1],[1,-1],[-1,1],[1,1]],5:[[-1,-1],[1,-1],[-1,1],[1,1],[0,0]]};
 const right=P.vis([1,0,0])>0;let b=solid2(P,[x,y,z],a,col);
 b+=f[5].map(([i,j])=>dot3(P,[x+m+i*d,y+m+j*d,z+a],[0,0,1],R,dc)).join('');
 b+=f[3].map(([i,j])=>dot3(P,[x+m+i*d,y,z+m+j*d],[0,-1,0],R,dc)).join('');
 b+=f[1].map(([i,j])=>dot3(P,[right?x+a:x,y+m+i*d,z+m+j*d],[1,0,0],R*1.3,dc)).join('');return b};
const solid2=(P,o,a,col)=>box(P,o,[a,a,a],col=='#FFFFFF'?'#F1F1EE':col);
// tablo: x,y, sütun genişlikleri, satır yüksekliği, satırlar; baslik:ilk satır renkli
const tablo=(x,y,cw,rh,rows,o={})=>{const z=o.z||28;let b='';const W=cw.reduce((a,v)=>a+v,0);rows.forEach((R,i)=>{let X=x;R.forEach((s,j)=>{const h=o.bas&&i==0||o.ilk&&j==0;const Y=y+i*rh;
 b+=r(X,Y,cw[j],rh,h?(o.renk||m.LB):'#fff');
 if(s==='')b+='';else if(s===null)b+=bos(X+cw[j]*.14,Y+rh*.16,cw[j]*.72,rh*.68);
 else if(typeof s=='object')b+=g(X+cw[j]/2,Y+rh/2,s.b); else b+=tx(o.sol&&j==0?X+16:X+cw[j]/2,Y+rh/2,s,z,{w:h||j>0?'bold':'normal',a:o.sol&&j==0?'start':'middle'});X+=cw[j]})});
 return b+r(x,y,W,rh*rows.length,'none',0,st(K,4))};
const ahsap=(x,y,w,h,f='#EBCFA0')=>r(x,y,w,h,f,6)+rep(Math.floor(h/46),i=>p(`M${x+20} ${y+34+i*46}q${w*.2} -10 ${w*.42} 0t${w*.5-40} 0`,'none',st(mix(f,-.12),2)));
const ucg=(x,y,a,h,f,z)=>poly([[x-a/2,y],[x+a/2,y],[x,y-h]],f,z); // taban orta (x,y)
const kare=(x,y,a,f,z)=>r(x-a/2,y-a,a,a,f,0,z);
const mandal=(x,y,f=m.Tan)=>r(x-7,y-16,14,38,f,3)+l(x-7,y+2,x+7,y+2);
module.exports={...m,b1,D,tx,poly,mix,head,ar,qarc,bos,cam,solid,box,pyr,tri,cyl,cone,sph,ball,dot3,zar,ring,hull,tablo,ahsap,ucg,kare,mandal};

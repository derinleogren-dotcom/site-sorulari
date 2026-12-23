const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(B+'kisi.js'),A=require(B+'arkaplan.js');
const N=require(B+'sahne_k06/o.js').N,M=require(B+'sahne_k18/o.js').N,X=require(B+'sahne_k15/o.js').X,H=require(B+'sahne_k03/h.js').H,V=require(B+'sahne_k07/o7.js'),U=require(B+'sahne_k20/kod/o.js'),Z=(()=>{try{return require(B+'sahne_24/kod/o.js').o}catch(e){return{}}})();
const{K,D,R,E,O,G,T,ln,rot,mir,koy,clip,S,rr,el,RS,ES,limb,ik,kisi,parcalar,nokta}=Q;
const J=JSON.parse(require('fs').readFileSync(__dirname+'/parca.json'));let c=0;
const go=(x,y,a,b=a*.14)=>E(x,y,a,b,'#000',0,'opacity=".14"');
// hazır parça: x orta, y taban, h boy
const P=(ad,x,y,h,o={})=>{const p=J[ad];if(!p)throw ad;const[a,b,w,z]=p.b,k=h/z,i='v'+(++c)+'_';const s=p.s.replace(/id="([^"]+)"/g,`id="${i}$1"`).replace(/url\(#([^)]+)\)/g,`url(#${i}$1)`);return`<g transform="translate(${x},${y})${o.r?` rotate(${o.r})`:''} scale(${o.m?-k:k},${k}) translate(${-(a+w/2)},${-(b+z)})">${s}</g>`};
// paneller: ps=(w,h)=>svg
const pan=(ps,et,h=430,o={})=>{const n=ps.length,g=o.g||12,w=o.w||(888-(n-1)*g)/n;const HH=h+(et?58:12);return[900,HH,R(0,0,900,HH,'#fff',0,0)+ps.map((p,i)=>A.panel(6+i*(w+g),6,w,h,p(w,h))+(et?T(6+i*(w+g)+w/2,h+44,et[i],o.f||28):'')).join('')]};
const n3=(a='resim')=>['1. '+a,'2. '+a,'3. '+a],s3=['1','2','3'];
// kişi + önüne giren eşya, kollar en üstte
const ara=(o,ic,ek='')=>{const p=parcalar(o);return p.arka+p.govde+p.bas+ic+p.kol+ek};
const ses=(x,y,a=0,k=1,c='#D94B45')=>rot(a,ln('M0,-14L22,-22M4,0H30M0,14L22,22',5,c),x,y,k);
const balon=(x,y,w,h,tx,ty,f='#fff')=>D(`M${x-w/2},${y}C${x-w/2},${y-h*.66} ${x+w/2},${y-h*.66} ${x+w/2},${y}C${x+w/2},${y+h*.5} ${x+w*.12},${y+h*.52} ${x+w*.06},${y+h*.5}L${tx},${ty}L${x-w*.12},${y+h*.49}C${x-w*.4},${y+h*.44} ${x-w/2},${y+h*.3} ${x-w/2},${y}Z`,f,3);
const dede={yas:'yasli',sac:'#C9CDD1',kas:'#aaa'},nine={yas:'yasli',sac:'#D5D8DB',kas:'#aaa',stil:'topuz'},Y={yas:'yetiskin'};
// kitap kapağı bize dönük tutan; el hedefleri kitabın kenarı
const okur=(o,bx,by,k=1,renk='#D94B45',a=0,ic='')=>{const s=o.s||1;return kisi({goz:'asagi',yuz:'normal',dirsek:'asagi',...o,onunde:N.kitapT(bx,by,k,renk,a,ic),sol:{hedef:[bx-50*k,by+20*k],el:'kavra',aci:-60,...o.solE},sag:{hedef:[bx+50*k,by+20*k],el:'kavra',aci:60,...o.sagE}})};
const kediKork=(x,y,k=1,c)=>N.yavru(x,y,k,c,'uzgun')+G(x,y,k,E(0,-43,5,5.5,'#8E3B34',1.8)+E(0,-41,2.6,2,'#E0857C',0)+[-1,1].map(i=>E(i*11,-59,6.4,7.4,'#fff',1.8)+O(i*11,-58,3.4,'#222',0)+ln(`M${i*5},-71L${i*17},-67`,2.2)).join(''));
module.exports={kediKork,B,Q,A,N,M,X,H,V,U,Z,J,P,go,pan,n3,s3,ara,ses,balon,dede,nine,Y,okur,...Q};

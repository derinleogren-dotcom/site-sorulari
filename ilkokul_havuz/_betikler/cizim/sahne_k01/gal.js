const B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';const Q=require(B+'kisi.js'),A=require(B+'arkaplan.js');
const it=[];const ad=(m,ks,sc=1)=>ks.forEach(k=>{let s;try{s=m[k]()}catch(e){s=''}if(typeof s=='string')it.push([k,Q.G(0,0,sc,s)])});
const h=require(B+'sahne_02/h.js'),o=require(B+'sahne_02/o.js'),y=require(B+'sahne_05/hay.js'),l=require(B+'sahne_13/l.js');
ad(h,Object.keys(h));ad(y,['ceviz','kopekUyur','tasKaplum','kopekDil','sincap']);ad(l.A,['mantar','kabuk','miknatis','elek','huni','cop','kase','balik']);ad(l.N2,['kopek','kuzu','kaplum','tavuk']);ad(o,['simit','kabuk','yumurta','bardak']);
let q='';it.forEach(([k,s],i)=>{q+=Q.G(110+i%8*200,110+(i/8|0)*200,1,s)+Q.T(110+i%8*200,195+(i/8|0)*200,k,16)});
console.log(h.kaplum.toString().slice(0,200));
Q.baski({gal:()=>[1650,Math.ceil(it.length/8)*200+20,q]},'/tmp/w/ciz/k01/t');

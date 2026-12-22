// kitap dışı parçaları kaynak dosyadan al: cek('sahne_x/y.js',['ad'])
const M=require('module'),fs=require('fs'),B='/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/';
const orj=M._load;module.exports=(f,ad)=>{const m=new M(B+f);m.filename=B+f;m.paths=M._nodeModulePaths(require('path').dirname(B+f));let src=fs.readFileSync(B+f,'utf8').replace(/^#!.*/,'');
 M._load=function(r,...a){if(/playwright/.test(r))return{chromium:{launch:()=>new Promise(()=>{})}};return orj.call(this,r,...a)};
 const ex=process.exit;process.exit=()=>{};let hata;const cl=console.log;console.log=()=>{};
 try{m._compile(src+'\n;module.exports={'+ad.map(a=>/^\w+$/.test(a)?`${a}:typeof ${a}!=='undefined'?${a}:undefined`:a).join(',')+'};',B+f)}catch(e){hata=e}finally{M._load=orj;process.exit=ex;console.log=cl}
 if(hata)throw new Error(f+': '+hata.message);return m.exports};

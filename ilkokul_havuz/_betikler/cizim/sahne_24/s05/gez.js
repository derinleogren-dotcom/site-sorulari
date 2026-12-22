// hazir parcalari gorsellestir
const L=require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/_betik_t2/lib.js');
const mods=process.argv.slice(3).map(p=>require('/home/user/site-sorulari/ilkokul_havuz/_betikler/cizim/'+p));
const fs=require('fs');
(async()=>{await L.basla(async()=>{let s='',i=0;for(const m of mods)for(const[g,o]of Object.entries(m)){if(typeof o!='object'||!o||Array.isArray(o)||g=='C'||g=='fs')continue;for(const[k,f]of Object.entries(o)){if(typeof f!='function')continue;let r;try{r=f()}catch(e){continue}if(typeof r!='string'||/undefined|NaN/.test(r))continue;const x=70+(i%12)*125,y=70+Math.floor(i/12)*150;s+=L.G(x,y,.62,r)+L.T(x,y+80,g+'.'+k,13);i++}}
const h=Math.ceil(i/12)*150+20;await global.pg.setViewportSize({width:1520,height:h});await global.pg.setContent(`<svg xmlns="http://www.w3.org/2000/svg" width="1520" height="${h}" font-family="DejaVu Sans"><defs>${''}</defs>${s}</svg>`);await global.pg.screenshot({path:process.argv[2]});console.log(i,h)})})();

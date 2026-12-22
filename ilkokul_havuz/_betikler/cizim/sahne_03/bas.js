const L=require('./lib.js'),fs=require('fs');const tum={...require('./s1.js'),...(fs.existsSync('./s2.js')?require('./s2.js'):{}),...(fs.existsSync('./s3.js')?require('./s3.js'):{})};
(async()=>{const b=await L.chromium.launch(),pg=await b.newPage({viewport:{width:900,height:700},deviceScaleFactor:2}),sec=process.argv.slice(2);
for(const[k,[w,h,s]]of Object.entries(tum)){if(sec.length&&!sec.some(q=>k.includes(q)))continue;if(/NaN|undefined/.test(s))console.log('NaN',k);
await pg.setContent(`<style>*{margin:0}svg{display:block;font-family:'DejaVu Sans'}</style><svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${Object.values(L.defs).join('')}</defs><rect width="${w}" height="${h}" fill="#fff"/>${s}</svg>`);
await(await pg.$('svg')).screenshot({path:`png/MAT.${k}_y.png`})}await b.close();console.log(Object.keys(tum).length)})();

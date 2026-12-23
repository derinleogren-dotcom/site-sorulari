const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});
for(const k of process.argv.slice(2)){await p.setContent('<body style="margin:0">'+fs.readFileSync(`/tmp/cizim/${k}.svg`,'utf8'));await p.screenshot({path:`/tmp/cizim/${k}.png`})}await b.close()})()

const L=require('./lib.js'),O=require('./og.js');
console.log(Object.keys(L).join(' '));console.log(Object.keys(O).join(' '));for(const k of ['S','N','B','P','F','LV'])for(const o of [L,O])if(o[k]&&typeof o[k]=='object')console.log(k,Object.keys(o[k]).join(' '))

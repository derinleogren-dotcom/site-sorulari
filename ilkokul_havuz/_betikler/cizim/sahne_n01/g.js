const L={};for(const f of['s1','s2','s3','s4','s5'])Object.assign(L,require('./'+f+'.js'));
require('./x.js').kos(L,process.env.AD||'g');

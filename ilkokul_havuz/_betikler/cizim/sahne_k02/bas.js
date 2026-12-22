const L=Object.assign({},...process.argv[2].split(',').map(f=>require('./'+f).L));require('./p.js').Q.baski(L,'/tmp/w/ciz/k02/png',process.argv[3]);

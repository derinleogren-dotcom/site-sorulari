import json,sys,collections,glob
for p in sorted(glob.glob(sys.argv[1]+'/*/sorular.json')):
    d=json.load(open(p)); qs=d['sorular']; c=collections.Counter(q.get('mantik') for q in qs); n=len(qs)
    asim={k:v for k,v in c.items() if v/n>0.20}
    print(p.split('/')[-2], n, 'mantık', len(c), dict(c), 'ASIM' if asim else 'ok', asim or '')

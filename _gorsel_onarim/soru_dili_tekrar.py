import json,glob,re,collections,sys,os
for root,kre in [('ortaokul_sosyal',r'(SB\.\d\.\d\.\d)'),('ortaokul_havuz/inkilap',r'(ITA\d+)')]:
    by=collections.defaultdict(list)
    for sj in glob.glob(root+'/**/sorular.json',recursive=True):
        if 'eski' in sj or 'pilot' in sj: continue
        m=re.findall(kre,sj); kz=m[-1] if m else '?'
        for q in json.load(open(sj))['sorular']:
            if not q.get('secenekler'): continue
            k=re.sub(r'<[^>]+>|\*','',q.get('kok','')).strip()
            last=re.split(r'(?<=[.?!:])\s+',k)[-1]
            by[kz].append((last,k,sj))
    tot=0; dup=0; rows=[]
    for kz,L in sorted(by.items()):
        c=collections.Counter(x[0] for x in L)
        d=sum(v for v in c.values() if v>1); tot+=len(L); dup+=d
        top=c.most_common(1)[0]
        rows.append((kz,len(L),d,top[1],top[0][:80]))
    print(root,'soru',tot,'soru cümlesi kazanım içinde birebir tekrar eden',dup,f'%{100*dup/tot:.0f}')
    for r in sorted(rows,key=lambda r:-r[2]/r[1])[:6]: print('  ',r)

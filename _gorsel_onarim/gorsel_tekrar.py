import json,glob,re,os,collections
def setler(root):
    for sj in glob.glob(root+'/**/sorular.json',recursive=True):
        if 'eski' in sj or '_eski' in sj or 'pilot' in sj: continue
        yield sj
def taban(sj,g):
    fp=os.path.join(os.path.dirname(sj),g)
    if not os.path.exists(fp): return None
    if fp.endswith('.svg'):
        hs=re.findall(r'href="([^"#][^"]*\.(?:png|jpe?g))"',open(fp,errors='ignore').read())
        if hs: return os.path.realpath(os.path.join(os.path.dirname(fp),hs[0]))
        return None  # vektör
    return os.path.realpath(fp)
for ders,root,kzre in [('sosyal','ortaokul_sosyal',r'(SB\.\d\.\d\.\d)'),('inkilap','ortaokul_havuz/inkilap',r'(ITA\.?8\d\d|ITA8\d\d)')]:
    use=collections.defaultdict(list); nq=0; nimg=0; sets=0
    for sj in setler(root):
        d=json.load(open(sj)); sets+=1
        for q in d['sorular']+d.get('acik_uclu',[]):
            nq+=1; g=q.get('gorsel')
            if g:
                nimg+=1; t=taban(sj,g)
                if t: use[t].append(sj)
    dist=collections.Counter(len(v) for v in use.values())
    multi=sum(1 for v in use.values() if len(v)>1)
    qs_on_shared=sum(len(v) for v in use.values() if len(v)>1)
    same_set=sum(1 for v in use.values() for s,c in collections.Counter(v).items() if c>1)
    print(ders,'set',sets,'soru',nq,'gorselli',nimg,'taban gorsel',len(use),'dagilim',sorted(dist.items()),'paylasilan taban',multi,'paylasilan tabanli soru',qs_on_shared,'ayni sette tekrar',same_set)
print('---')
use=collections.defaultdict(list)
for sj in setler('ortaokul_havuz/inkilap'):
    d=json.load(open(sj))
    for q in d['sorular']+d.get('acik_uclu',[]):
        g=q.get('gorsel')
        if g:
            t=taban(sj,g)
            if t: use[t].append(sj.split('/')[2])
for k,v in sorted(use.items(),key=lambda x:-len(x[1]))[:16]: print(len(v),k,collections.Counter(v).most_common(3))

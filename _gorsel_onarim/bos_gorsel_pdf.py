import json,glob,re,os,subprocess,collections,sys
roots=sys.argv[1:]
pdfs=[p for r in roots for p in glob.glob(r+'/**/*.pdf',recursive=True)]
pat=re.compile(r'"([^"]*\.(?:png|svg|jpe?g))"')
res=[]
for p in pdfs:
    d=os.path.dirname(p)
    sj=os.path.join(d,'sorular.json')
    exp=None
    if os.path.exists(sj):
        exp=0
        for g in set(pat.findall(open(sj).read())):
            fp=os.path.join(d,g)
            if fp.endswith('.svg') and os.path.exists(fp):
                if re.search(r'href="(?!data:|#)[^"]+\.(png|jpe?g)"',open(fp,errors='ignore').read()): exp+=1
            elif not fp.endswith('.svg'): exp+=1
    out=subprocess.run(['pdfimages','-list',p],capture_output=True,text=True).stdout.splitlines()[2:]
    n=len(out)
    res.append((p,n,exp))
bad=[r for r in res if r[2] and r[1]==0]
low=[r for r in res if r[2] and 0<r[1]<r[2]*0.5]
print('pdf',len(res),'nojson',sum(1 for r in res if r[2] is None),'bad0',len(bad),'low',len(low))
for r in bad+low: print(*r)

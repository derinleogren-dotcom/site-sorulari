"""Bir kazanımın düzeltme iş kâğıdını yazar: python3 is_listesi.py <ders>/<n>_sinif/<kod>
Her soru kısa biçimde, başında kusur kodlarıyla. Dosya değiştirmez."""
import json,os,re,sys,glob,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import denet as D
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
def yukle(f):
    o=json.load(open(f,encoding='utf-8')); return o,(o['sorular'] if isinstance(o,dict) else o)
def gyol(f,q):
    g=q.get('gorsel'); g=g.get('dosya') if isinstance(g,dict) else g
    return os.path.normpath(os.path.join(os.path.dirname(f),g)) if isinstance(g,str) and g else None
def kullanim():
    """görsel -> o görseli tutabilecek en çok 2 soru. Görselin kendi kazanımı ve kusursuz soru önceliklidir."""
    U=collections.defaultdict(list)
    for f in sorted(glob.glob(B+'/*/*_sinif/*/*/sorular.json')):
        k,t=f.split('/')[-3:-1]
        for i,q in enumerate(yukle(f)[1]):
            g=gyol(f,q)
            if g: U[g].append((('/%s/'%k) not in g, len(D.soru(q,int(f.split('/')[-4][0]))), t=='OYSS', f, i))
    return {g:{(x[3],x[4]) for x in sorted(L)[:2]} for g,L in U.items()},{g:len(L) for g,L in U.items()}
def main(kz):
    tut,say=kullanim(); sinif=int(kz.split('/')[1][0]); hepsi=[]
    for t in ('test','OYSS'):
        f=f'{B}/{kz}/{t}/sorular.json'; o,L=yukle(f); hepsi+=[(t,i,q,f) for i,q in enumerate(L)]
    print('#',o.get('ogrenme_ciktisi') or o.get('baslik')); t1=D.tekrar([q for _,_,q,_ in hepsi])
    for n,(t,i,q,f) in enumerate(hepsi):
        k=D.soru(q,sinif); g=gyol(f,q)
        if g and (f,i) not in tut[g]: k.append('GORSEL_COK(%d)'%say[g])
        if n in t1: k.append('T1~%s%s'%t1[n])
        s=re.sub(r'<br\s*/?>',' ⏎ ',q['kok']); s=re.sub(r'<(?!/?u\b)[^>]+>','',s)
        print(f"\n[{t} {q['no']}] {q.get('zorluk')} | {q.get('kalip') or q.get('gorev') or ''} | görsel: {os.path.basename(g) if g else 'BEKLEYEN' if q.get('gorsel_bekleyen') else 'ÇİZİLECEK' if q.get('gorsel_cizilecek') else 'görselsiz'} | KUSUR: {' '.join(k) or 'yok'}\n{s}")
        if q.get('secenekler'):
            print('  '+' · '.join(('*' if 'ABCD'[j]==q['cevap'] else '')+'ABCD'[j]+') '+x for j,x in enumerate(q['secenekler'])))
            print('  çözüm:',q.get('ilke') or q.get('cozum'),'| gerekçe:',json.dumps(q.get('celdiriciler'),ensure_ascii=False))
        for p in q.get('parts') or []: print('  -',re.sub('<[^>]+>','',p['kok']),'=>',re.sub(r'\s*<i>.*?</i>','',str(p.get('cevap') or p.get('beklenen'))),f"({p.get('puan')}p)",'| kısmi:',re.sub('KISMİ PUAN · ','',str((p.get('puanlama') or {}).get('kismi'))))
if __name__=='__main__': main(sys.argv[1].strip('/'))

"""Üst bilgileri plana ve ortak dile göre düzeltir: python3 ust_bilgi.py
Kazanım adını 2026-27 planından birebir yazar, OYSS görev cümlesini ve soru kökü tipini düzeltir."""
import collections,glob,json,os,re
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
K=json.load(open('/mnt/project-files/ilkokul_havuz/kazanimlar/ilkokul_kazanimlar_2026-27.json',encoding='utf-8'))
TIRE={'nes nelerin':'nesnelerin','bi çimsel':'biçimsel'}
def sade(s): return re.sub(r'\s+',' ',s).strip(' .')
P=collections.defaultdict(set)
for v in K.values():
    for h in v['haftalar']:
        for c in h['ciktilar']:
            m=sade(c['metin'])
            for a,b in TIRE.items(): m=m.replace(a,b)
            P[c['kod'].strip('. ')].add(m)
GOREV={'cevapla;':'cevaplayınız;','açıklamalarını göster.':'açıklamalarınızı gösteriniz.','işlemlerini ve':'işlemlerinizi ve'}
n=collections.Counter()
for f in sorted(glob.glob(B+'/*/[1-4]_sinif/*/*/sorular.json')):
    kod=f.split('/')[-3];ham=open(f,encoding='utf-8').read();o=json.loads(ham)
    eski=o.get('ogrenme_ciktisi') or o['sorular'][0].get('ogrenme_ciktisi') or ''
    if len(P[kod])==1:
        m=next(iter(P[kod]));e=eski[len(kod):].strip(' .') if eski.startswith(kod) else eski.strip(' .')
        if e and sade(e)!=m:
            ham=ham.replace(json.dumps(e,ensure_ascii=False)[1:-1],json.dumps(m,ensure_ascii=False)[1:-1]);n['kazanım adı']+=1;o=json.loads(ham)
    elif len(P[kod])>1: print('planda iki ad:',kod,P[kod])
    d=False
    for x in [o]+o['sorular']:
        g=x.get('gorev_cumlesi')
        if g:
            y=g
            for a,b in GOREV.items(): y=y.replace(a,b)
            if y!=g: x['gorev_cumlesi']=y;d=True;n['görev cümlesi']+=1
        if x.get('kok_tipi')=='olumsuz':
            k=re.sub('<[^>]+>','',x['kok']).lower()
            if not re.search(r'değil|m[ae]z|yanlış|m[ae]mi|yoktur|hata|m[ae]yan|m[ae]yen|m[ae]mel|uymu|eksik|m[ıiuü]yor',k): x['kok_tipi']='olumlu';d=True;n['kök tipi']+=1
    y=json.dumps(o,ensure_ascii=False,indent=1) if d else ham
    if y!=open(f,encoding='utf-8').read(): open(f,'w',encoding='utf-8').write(y)
print(dict(n))

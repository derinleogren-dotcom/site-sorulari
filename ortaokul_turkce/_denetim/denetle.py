"""Kullanım: python3 denetle.py <set_klasoru> ...  Tekrar eden açılış/kök ve sızan tarifleri listeler."""
import sys,json,re,collections,os
for k in sys.argv[1:]:
    d=json.load(open(os.path.join(k,'sorular.json'))); S=d['sorular']
    tem=lambda s:re.sub('<[^>]+>','',s).strip()
    acilis=collections.Counter(tem(q['kok']).split('\n')[0].strip()[:60] for q in S)
    kok=collections.Counter(re.findall(r'<b>(.*?)</b>',q['kok'],re.S)[-1].strip() if '<b>' in q['kok'] else '' for q in S)
    sorun=[]
    for a,n in acilis.items():
        if n>1: sorun.append(f'açılış x{n}: {a}')
    for a,n in kok.items():
        if n>1 and a: sorun.append(f'kök x{n}: {a[:70]}')
    for q in S:
        t=tem(q['kok'])
        if re.search(r'^Görsel:',t,re.M): sorun.append(f"S{q['no']}: sızan 'Görsel:' tarifi")
        if re.search(r'(Görseli|Resmi|Resimleri|Görselleri) inceleyiniz',t): sorun.append(f"S{q['no']}: 'inceleyiniz' kalıbı")
    print(k, 'TEMİZ' if not sorun else '\n  '+'\n  '.join(sorun))

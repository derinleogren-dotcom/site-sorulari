"""Henüz gönderilmemiş görsel istemlerini 100'lük parti dosyası yapar: python3 istem_partisi.py <sınıf> <çıktı klasörü>
Gönderilen kodlar _gorsel_istem/_gonderilen.json'da tutulur."""
import json,glob,os,sys
B=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'));sn,O=sys.argv[1:3]
stil=open('/mnt/project-files/gemini_kuyruk/_relay/00_STIL_EKI_VEKTOR.txt',encoding='utf-8').read().strip()
gp=B+'/_gorsel_istem/_gonderilen.json';G=json.load(open(gp)) if os.path.exists(gp) else {}
aktif={q['gorsel_bekleyen'] for f in glob.glob(f'{B}/*/{sn}_sinif/*/*/sorular.json') for q in json.load(open(f))['sorular'] if q.get('gorsel_bekleyen')}
I=[x for f in sorted(glob.glob(B+'/_gorsel_istem/*.json')) if '/_g' not in f.split('_gorsel_istem')[1] for x in json.load(open(f)) if x['kod'] in aktif and x['kod'] not in G]
os.makedirs(O,exist_ok=True);n0=max([v for v in G.values()]+[0]) if G else 0
for i in range(0,len(I),100):
    n=n0+i//100+1;p=f'{O}/ilkokul_parti_{n:02d}.txt'
    with open(p,'w',encoding='utf-8') as f:
        f.write(f'İlkokul görsel partisi {n:02d}. Her istemin sonuna aşağıdaki stil eklenir. Görsellerde yazı, harf, rakam olmayacak. Nesne sayıları istemdekiyle birebir tutmalı; tutmayanı yeniden üret.\nTeslim: hepsi tek zip, /mnt/project-files/havuz_guncelleme/gorsel_zip/ilkokul_parti_{n:02d}.zip, içinde <kod>.png\n\nSTİL:\n{stil}\n\n')
        for x in I[i:i+100]: f.write(f"### {x['kod']}.png\nFlat 2D vector textbook illustration. {x['istem']}\n\n");G[x['kod']]=n
    print(p,len(I[i:i+100]))
json.dump(G,open(gp,'w'),indent=0)

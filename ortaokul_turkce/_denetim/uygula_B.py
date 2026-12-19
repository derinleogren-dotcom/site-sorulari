"""Adım B revizyonlarını uygular. Kullanım: python3 uygula_B.py [kök=ortaokul_turkce] [--basma]
Her <set>/revizyon_B.json için görseli hazır olan soruları sorular.json'a yazar:
 - kod/kart: PNG set/gorseller içinde hazırdır.
 - gemini: /mnt/project-files/gemini_kuyruk/turkce/<kod>.png (ya da .jpeg/.jpg) varsa set/gorseller/<kod>.png olarak kopyalanır.
 - gemini+kart: sahne aynı yerden alınır, revizyon_B/<kod>.kart.json ile kompoze edilir.
Uygulanan girdiler revizyon_B.json içinde "uygulandi": true olur; değişen setlerin PDF'leri yeniden basılır."""
import json,glob,os,sys,subprocess,shutil
from PIL import Image
KOK=next((a for a in sys.argv[1:] if not a.startswith('--')),'ortaokul_turkce')
Q='/mnt/project-files/gemini_kuyruk/turkce'
D=os.path.dirname(os.path.abspath(__file__))
def sahne(kod):
    for e in ('png','jpeg','jpg','webp'):
        p=f'{Q}/{kod}.{e}'
        if os.path.exists(p): return p
degisen=[]; say={'uygulandi':0,'bekliyor':0}
for f in sorted(glob.glob(f'{KOK}/*_sinif/**/revizyon_B.json',recursive=True)):
    b=os.path.dirname(f); R=json.load(open(f)); S=json.load(open(f'{b}/sorular.json')); deg=False
    byno={q['no']:i for i,q in enumerate(S['sorular'])}
    for r in R['sorular']:
        if r.get('uygulandi'): continue
        kod=r['soru']['kod']; hedef=os.path.join(b,r['gorsel']); k=r['kaynak']
        if k in ('gemini','gemini+kart') and not os.path.exists(hedef):
            s=sahne(kod)
            if not s: say['bekliyor']+=1; continue
            if k=='gemini': Image.open(s).convert('RGB').save(hedef,optimize=True)
            else: subprocess.run([sys.executable,f'{D}/kompoze.py',s,f'{b}/revizyon_B/{kod}.kart.json',hedef],check=True)
        if not os.path.exists(hedef): say['bekliyor']+=1; continue
        i=byno[r['no']]; assert S['sorular'][i]['kod']==kod,(f,kod)
        yeni=r['soru']
        if isinstance(yeni.get('cizim'),dict) and yeni['cizim'].get('durum')=='bekliyor': yeni['cizim']['durum']='cizildi'
        S['sorular'][i]=yeni; r['uygulandi']=True; deg=True; say['uygulandi']+=1
    if deg:
        json.dump(S,open(f'{b}/sorular.json','w'),ensure_ascii=False,indent=1)
        json.dump(R,open(f,'w'),ensure_ascii=False,indent=1); degisen.append(b)
print(say,'değişen set:',len(degisen))
if '--basma' not in sys.argv and degisen:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex:
        for o in ex.map(lambda k: subprocess.run([sys.executable,f'{D}/bas.py',k],capture_output=True,text=True).stdout,degisen):
            if 'HATA' in o or 'UYARI' in o: print(o)

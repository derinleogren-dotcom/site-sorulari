# Eski ilkokul OYSS'lerine görev cümlesi, emir kipi ve kısmi puan ölçütü ekler; çıktıyı /home/user/oyss_fix altına yazar (kaynağa dokunmaz).
import json,glob,re,sys,os
KISMI=re.compile(r'(\b1 ?p\b|1 puan|kısmen|eksik|yarım|kısmi|her doğru|her biri|yarısı|\+1)',re.I)
fs=[f for f in glob.glob('/mnt/project-files/ilkokul_havuz/*/*_sinif/*/OYSS/sorular.json') if not re.search(r'/(turkce|sosyal_bilgiler)/|fen_bilimleri/4_|matematik/4_',f)]
st=dict(dosya=0,madde=0,gorev=0,emir=0,kismi=0)
for f in fs:
  d=json.load(open(f)); s1='/1_sinif/' in f
  for q in d['sorular']:
    st['madde']+=1
    if not q.get('gorev_cumlesi'):
      q['gorev_cumlesi']='Aşağıdaki soruları dinle ve cevaplarını söyle.' if s1 else 'Aşağıdaki soruları cevapla; açıklamalarını göster.'; st['gorev']+=1
    for p in q.get('parts',[]):
      for k in ('kok','soru'):
        v=(p.get(k) or '').rstrip()
        if v.endswith('?'):
          p[k]=v+(' Cevabını söyle.' if s1 else ' Cevabını yaz.')
          if k=='kok': st['emir']+=1
      pu=p.get('puan') or 1; o=(p.get('olcut') or '').strip()
      if not KISMI.search(o):
        ek=(f'Kısmen doğru ya da eksik cevap {max(1,pu//2)} p; boş ya da yanlış cevap 0 p.' if pu>=2 else 'Boş ya da yanlış cevap 0 p.')
        o=(o.rstrip('.')+'. ' if o else f'Tam ve doğru cevap {pu} p. ')+ek; p['olcut']=o; st['kismi']+=1
        c=p.get('cevap') or re.sub(r'\s*<i>\(Ölçüt:.*?\)</i>|\s*\(Ölçüt:.*?\)$','',p.get('beklenen') or '')
        p['beklenen']=f'{c} <i>(Ölçüt: {o})</i>'
      pl=p.get('puanlama') or {}; p['puanlama']=pl
      pl['kismi']='KISMİ PUAN · '+p.get('olcut','')
      pl.setdefault('sifir','Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır.')
  o2=f.replace('/mnt/project-files/','/home/user/oyss_fix/'); os.makedirs(os.path.dirname(o2),exist_ok=True)
  json.dump(d,open(o2,'w'),ensure_ascii=False,indent=1); st['dosya']+=1; print(o2)
print(st,file=sys.stderr)

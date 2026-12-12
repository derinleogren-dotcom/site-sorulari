import json,re,sys
P='/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Sosyal_%d.json'
oc={o['kod']:o for o in json.load(open(sys.argv[1]))}
L=['# Ortaokul Sosyal Bilgiler 5–7 · Haftalık öğrenme çıktısı listesi (2026-27, resmî plana göre)','',
'Haftalar ve kodlar: MEB 2026-27 Sosyal Bilgiler (4–7) Taslak Çerçeve Yıllık Planı (`meb_belgeleri/yillik_planlar/Sosyal_Bilgiler_4-7_Taslak_Cerceve_Yillik_Plan_2026-27.xlsx`), birebir. Öğrenme çıktısı ve süreç bileşeni metinleri: Sosyal Bilgiler Dersi Öğretim Programı (TYMM, 2026).','']
notes=[]
for g in (5,6,7):
    W=[w for w in json.load(open(P%g))['weeks'] if w['n']<=36]
    hafta={}
    L+=[f'## {g}. sınıf','','| Hafta | Tarih | Saat | Konu | Kod |','|---|---|---|---|---|']
    for w in W:
        codes=[]
        for c in w['codes']:
            n=re.sub(r'^SB\.?(\d)',r'SB.\1',c)
            if n!=c: notes.append(f"{g}. sınıf {w['n']}. hafta: Excel'de kod '{c}' yazılmış; {n} olarak okundu.")
            codes.append(n)
        if not codes:
            m=[re.search(r'\.(%d\.\d+\.\d+)\.'%g,o) for o in w['outcome']]
            codes=['SB.'+x.group(1) for x in m if x]
            if codes: notes.append(f"{g}. sınıf {w['n']}. hafta: Excel'de kod hücresi bozuk ('{w['outcome'][0][:12]}…'); çıktı metninden {', '.join(codes)} olarak okundu.")
        for c in codes: hafta.setdefault(c,[]).append(w['n'])
        t=w['week'].split(':',1)[1].strip() if ':' in w['week'] else w['week']
        L.append(f"| {w['n']} | {t} | {w['hours']} | {' / '.join(w['topic'])} | {', '.join(codes) or '–'} |")
    L+=['',f'### {g}. sınıf öğrenme çıktıları ve süreç bileşenleri','','| Kod | Öğrenme çıktısı | Haftalar | Süreç bileşenleri |','|---|---|---|---|']
    for k,o in oc.items():
        if o['sinif']!=g: continue
        hw=hafta.get(k,[])
        if not hw: notes.append(f"{k} resmî planda hiçbir haftada geçmiyor.")
        L.append(f"| {k} | {o['ad']} | {', '.join(map(str,hw)) or '–'} | {'<br>'.join(o['bilesen'])} |")
    extra=set(hafta)-{k for k,o in oc.items() if o['sinif']==g}
    for e in extra: notes.append(f"{g}. sınıf planında programda olmayan kod: {e}")
    L.append('')
L+=['## Notlar','']+[f'- {n}' for n in notes]+['- 1. dönem ara tatili 16–20 Kasım 2026, yarıyıl tatili 25 Ocak–5 Şubat 2027, 2. dönem ara tatili 8–12 Mart 2027 (planın kendi satırlarından).','- "Okul temelli planlama" saatleri planda 2+1* biçiminde gösterilmiştir.']
open(sys.argv[2],'w').write('\n'.join(L)+'\n')
print('\n'.join(notes))

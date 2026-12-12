import json,sys,math
d=json.load(open(sys.argv[1]))
fix={'SB.6.6.1':'Ulaşım ve iletişim teknolojilerindeki gelişmelerin kültürel etkileşimdeki rolünü yorumlayabilme'}
for o in d:
    if o['kod'] in fix: o['ad']=fix[o['kod']]
L=['# Ortaokul Sosyal Bilgiler 5–7 · Haftalık öğrenme çıktısı listesi (TASLAK)','',
'Kaynak: MEB Sosyal Bilgiler Dersi Öğretim Programı (TYMM, 2026), `meb_belgeleri/Ogretim_Programlari/Sosyal_Bilgiler_Ogretim_Programi_2026.pdf`. Haftalık ders saati 3, yılda 36 hafta (108 saat; 5 saati okul temelli planlama).','',
'**Hafta sütunu hesaplamadır:** öğrenme alanı saatleri programdaki tablodan alındı, alanın içindeki saat çıktılara süreç bileşeni sayısına göre bölündü ve 3 saatlik haftalara yerleştirildi. Okul temelli planlamanın 5 saati yılın sonuna kondu. MEB\'in resmî çerçeve yıllık planı (tymm.meb.gov.tr, ZIP) bu ortamdan indirilemedi; gelirse haftalar ona göre düzeltilecek.','']
tot={}
for g in (5,6,7):
    G=[o for o in d if o['sinif']==g]
    L+=[f'## {g}. sınıf ({len(G)} öğrenme çıktısı, {sum(len(o["bilesen"]) for o in G)} süreç bileşeni)','','| Hafta | Öğrenme alanı | Kod | Öğrenme çıktısı | Süreç bileşenleri |','|---|---|---|---|---|']
    h=0
    areas=[]
    for o in G:
        if o['alan'] not in areas: areas.append(o['alan'])
    for a in areas:
        A=[o for o in G if o['alan']==a]; ah=A[0]['alan_saat']; nb=sum(len(o['bilesen']) for o in A)
        rem=ah
        for k,o in enumerate(A):
            oh=rem if k==len(A)-1 else round(ah*len(o['bilesen'])/nb); rem-=oh
            w1=h//3+1; h+=oh; w2=(h-1)//3+1
            hw=f'{w1}' if w1==w2 else f'{w1}–{w2}'
            b='<br>'.join(o['bilesen'])
            L.append(f"| {hw} | {a.split('. ',1)[1].title()} | {o['kod']} | {o['ad']} ({oh} saat) | {b} |")
    L+=[f'| {h//3+1}–36 | Okul temelli planlama | – | Tekrar, proje, telafi (5 saat) | – |','']
open(sys.argv[2],'w').write('\n'.join(L))

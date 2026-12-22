# Matematik havuzu yeniden yazım: çalışma notu

Kural kaynağı: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-8 ve §10; önce oku) ve Mert'in kararı: "sorular ve görseller tekrara düşmesin".
Örnek ve kalite çıtası: `kazanim/M.8.1.3.1.py` (baştan sona incele).

## Akış (kazanım başına)
1. Setin tamamını oku: `python3 _araclar/oku.py <KOD> test 1 60`, `… 61 120`, `… OYSS 1 40`; görsellerin kolajına bir kez bak.
2. Her soru için karar: `birak` / `onar` / `yenile`. Soru sayısı, `no` ve öğrenme çıktısı değişmez.
   - Her görsel test + OYSS toplamında **yalnız bir** soruda kalır (en iyi soruda); ötekiler `yeni`/`oyeni`.
   - Süs bağlam, ezber, tek adımlı çıplak işlem → `yenile`. Korunan soruda "Görselde…" açılışı ve "Buna göre" kalıbı kaldırılır; çözüm ya da gerekçe zayıfsa `ilke`, `sonuc`, `celdiriciler` de onarılır.
3. `kazanim/<KOD>.py` dosyasını yaz (parça parça ekleyebilirsin), `python3 uret.py <KOD>` temiz geçene kadar düzelt, sonra `python3 uret.py <KOD> --yaz`.
4. `python3 bas.py <KOD> --taslak` ve sayfalara bak (`pdftoppm -r 62`, 8 sayfalık kolajlar): görsel, metin ve şıklar tutuyor mu? Düzeltip yeniden yaz.

## Fonksiyonlar
- `onar(no, kok=…, s=[…], c=[…], ilke=…, sonuc=…, g=…)`
- `yeni(no, kurgu, zorluk(kol/ort/zor), mantık, kok, [doğru, ç1, ç2, ç3], [ç1 gerekçesi, ç2, ç3], ilke, sonuc, görsel, "doğrulama ifadesi", bağlam alanı, islev=…)`
  Doğru şık hep ilk yazılır; araç sayıları ve öncülleri sıralar, ötekilerde harfi dengeler. `v` gerçek hesap olsun; "True" yalnız sözel soruda.
- `oyeni(no, kalıp ailesi, zorluk, kok, [(görev, beklenen, puan, "2: bu soruya özel kısmi ölçüt" ya da None), …], ilke, görsel, bağlam, v, kurgu)`; `oonar(no, kok, parts)`.
- Görsel: `G("tablo", başlıklar, satırlar)`, `G("sutun"|"cizgi", kategoriler, değerler ya da {seri: değerler}, "y adı", "x adı", deger=…)`, `G("daire", {ad: değer}, {ad: "dilim yazısı"})`, `G("nokta", [(ad, x, y)], "x adı", "y adı")`, `G("belge", başlık, [satır ya da (sol, sağ)], no=True)`.
- Geometri ve modeller de kodla çizilir (Mert, 22 Aralık: "senin yapabileceğin çizimleri sen kendin yap"; ayrıntı `cizim.py` açıklamalarında): `G("sayidogru", a, b, bol, {"A": 0.75})`, `G("izgara", satır, sütun, {(1, 2): renk no}, yazi=…)`, `G("kesir", [("ad", parça, boyalı)], "serit"|"daire")`, `G("yatay", kategoriler, değerler, "eksen adı")`, `G("kartlar", [("I", "3/4"), …])`, `G("sekil", en, boy, [komutlar])` (çokgen, açı, dik açı, ölçü, çember, dilim, nokta, ok, yazı), `G("prizma", en, derinlik, yükseklik, "4 cm", …, birim=True)`.
- `AI("İngilizce istem")` yalnız insanlı ya da ayrıntılı sahne için: az ve sayılabilir nesne; yazı, sayı ve harf yok; cevabı sızdırmaz. Kazanım başına en çok 4.
- Çizimler birbirine benzemesin: aynı türü art arda kullanma, veri, biçim ve kuruluş farklı olsun. Her çizimi sorusuyla karşılaştır; ölçüler yazılanla orantılı olsun, cevap çizimden okunmasın (temsilîyse kökte söyle).

## Ayrı çözücünün en çok bulduğu kusurlar (yazarken önle)
- Sıralama, seçim ve "hangisi uygun" sorularında koşul tek cevaba indirmiyor (sınırda eşitlik, iki uygun aday, tekil soru–iki cevap). Koşulu kökte açık yaz.
- Metin görselde olmayan bir şeyi söylüyor (üç ipucu denip iki satır; "doğruda verilmiştir" denip tablo; dört satır varken "iki pist").
- Yaklaşık değer "yaklaşık" sözcüğü olmadan yazılıyor. Karşılaştırılan büyüklüklerin başlangıç noktası belirtilmiyor.
- Çeldirici, doğru cevabın başka yazılışı oluyor ya da aynı hatayı iki şık da anlatıyor.

## Aracın görmediği, senin bakman gerekenler
- Gerekçe gerçekten o şıkka götürüyor mu? Hatayı hesapla; uydurma gerekçe yazma.
- İkinci savunulabilir şık, eksik koşul, program dışına taşma, gerçek dışı ölçü.
- Başka kazanımlarda kullanılan bağlam ve sayıların kopyası (aynı olayı yalnız sayı değiştirerek yazma).
- 8. sınıf 2018 programı, 5-7 Maarif programıdır.
- Git komutu çalıştırma, başka klasöre yazma; commit'i ana iş yapar.

## 19 Aralık'ta yazılan setler (7. sınıf ve M.8.1.1.x, M.8.1.2.x)
Bu setlerde görseller zaten tekil ve dil onaylı; baştan yazma, kusuru onar:
- `python3 -I /mnt/project-files/fewrite_motorlar/soru-yazim-motoru/scripts/soru_denetle.py ../7_sinif/<KOD> --liste` ile listeyi al, ama bütün soruları kendin oku.
- Kısa çözüm (SY3), genel ya da aynı gerekçe (SY2), genel kısmi puan (SY6), emir kipi olmayan görev (SY7), zayıf şık (SY8) → `onar(no, ilke=…, sonuc=…, celdiriciler={…})` / `oonar(no, parts=[…])`.
- Aynı düşünme işi + aynı uyaran türü tekrar ediyorsa, soru ezber ya da bağlam süs ise → `yeni` / `oyeni` (görseli işe yarıyorsa yeni soruyu o görselin verisine kur: `eski = Q["test"][no]["gorsel"]` al, `yeni(...)` sonrası `Q["test"][no]["gorsel"] = eski` yaz ve `uyaran` alanını düzelt).
- Sorunsuz olanlar `birak(…)`.
- SY1 bağlamı görselden gelen kısa kökte yanlış alarm olabilir.

## Maarif etkinlikleri
`python3 etkinlik_bas.py [KOD …]`: `etkinlik/<KOD>.py` içindeki `E` sözlüğünden öğrenci kâğıdını ve öğretmen sürümünü (cevaplı kâğıt + öğretmen sayfası) `<sınıf>/<KOD>/etkinlik/` altına basar. Etkinliğe çoktan seçmeli soru konmaz.

# Matematik (5–8) · durum · 11.12.2026 gece

## Kapsam (Mert kararı)
- Yalnız 1. dönem: 66 kazanım (5: 13, 6: 11, 7: 14, 8: 28). Liste: `00_HAFTALIK_KAZANIMLAR.md` (resmî 2026-27 plandan).
- **Kazanım başına ~115 test + 35 OYSS** (Mert, 11.12 23:27; matematik toplam ~10 000, özgün, tekrarsız; bir görsel en çok 2–3 soruda). Önceki 50 + 15 kararı bunun yerine geçti. Zorluk dengeli. Görsel oranı ders kararı: matematik testlerinde en az %65, OYSS'de en az %60.
- Kalıcı kurallar: `/mnt/project-files/MERT_KARARLARI.md`; çeşitlilik: hiçbir soru mantığı bir setin %20'sini geçmez.

## Biten
**MAT.5.3.1 (Temel geometrik çizimler)** · `5_sinif/MAT.5.3.1/`
- `test/sorular.json`: 100 soru. Harf 24/24/24/24, zorluk 33 kolay / 36 orta / 31 zor, görsel %63 (tablo dahil %71).
  - 14 farklı mantık: K2 21, K4 14, K1 11, K3 9, K10 8, K5 6, K9 6, K7 5, K13 5, K6 4, açık uçlu 4, K8 3, M1 (ölçü okuma) 2, K12 2. Her maddede `mantik` alanı var.
  - Kör çözüm: 88/100 mühürlü (`denetim/muhurler.json`).
- `OYSS/sorular.json`: 30 açık uçlu madde (3 eski + 27 yeni). OYSS kalıpları K1–K16 dönüşümlü (`oyss_kalip` alanı). Zorluk 9/9/9 (eski 3 madde etiketsiz).
- Betikler: `betikler/` (sorular.py ana derleyici; b013_032, b033_052, b053_072, b073_100 test partileri; oyss_004_030; cesit.py çeşitlilik düzeltmeleri; muhur.py, esitle.sh).
- Görseller vektör SVG (ölçü kritik). Gemini'ye yalnız araç resmi gitti (`gorseller/02.svg` içindeki resim).

## 50 + 15 seçimi (MAT.5.3.1)
- 100 test sorusundan 50'si, 30 OYSS maddesinden 15'i seçildi; kalanlar silinmedi, `"yedek": true` alanıyla işaretli.
- Seçim `betikler/secim.json` dosyasında; `sorular.py` her derlemede uygular. Seçim betiği: `betikler/sec50.py <set> <adet>`.
- Seçilen 50 test sorusu: 14 farklı mantık (en çok K2 ve K4, 9'ar = %18), zorluk 17/17/16, harf 11/12/13/13 + 1 açık uçlu, görsel %72, hepsi kör çözümle mühürlü.
- Seçilen 15 OYSS: 15 farklı kalıp, zorluk 5/5/5, görsel %60. 12'si henüz kör çözümden geçmedi: 7, 10, 13, 16, 17, 18, 19, 22, 24, 25, 26, 29.

## 5. sınıf yeni hat (havuz.py) · 11.12 gece
- Araç: `5_sinif/_araclar/havuz.py` → `derle|durum <K>`, `paket <K> test|OYSS a b`, `paketl <K> test|OYSS 7,9,…`, `muhur <K> test|OYSS <kor.json>`.
  - Sorular `<K>/betikler/b0N.py` (test, `Q` listesi) ve `o0N.py` (OYSS, `O` listesi). Düzeltilen maddenin sürümü dosya sonundaki `SURUM = {no: n}` ile artırılır; mühür sürüme bağlı.
  - Görseller `gorseller/matematik/5/<K>/M5xy_Gnn.png` (kazanım başına ≥40) ya da madde içi `svg=`.
- **MAT.5.3.2 bitti:** test 115 (16 mantık, en çok K4 %13; harf 29/29/27/27 + 3 AU; zorluk 45/47/23; görsel %82), OYSS 35 (12 kalıp, zorluk 11/15/9, görsel %77). Kör çözüm: 115/115 + 35/35 mühürlü.
- **MAT.5.3.3 bitti:** test 115 (17 mantık, en çok K2 %11; harf 28/27/27/27 + 6 AU; zorluk 30/64/21; görsel %82), OYSS 35 (12 kalıp, zorluk 10/15/10, görsel %74). Kör çözüm 115/115 + 35/35. Madde içi görsel yardımcıları `MAT.5.3.3/betikler/ortak533.py`. A düzeni çözümlü PDF: `MAT.5.3.3/test/test_A-cozumlu.pdf`.
- **MAT.5.3.4 bitti:** test 115 (17 mantık, en çok K2/K4 %10; 6 AU; zorluk 27/65/23; görsel %84), OYSS 35 (12 kalıp, zorluk 11/14/10, görsel %85). Kör çözüm 115/115 + 35/35. Yardımcılar `MAT.5.3.4/betikler/ortak534.py` (iki, paralel, uclu, kareli, panolar, uc_nokta). Not: kör ajana paket gönderdikten sonra derle yapılırsa şık sırası kayabilir; düzeltme sonrası hep paketl ile yeniden çözdür.
- **MAT.5.3.5 bitti:** test 115 (16 mantık, en çok %7; harf 27/27/27/28 + 6 AU; zorluk 25/70/20; görsel %85), OYSS 35 (12 kalıp, zorluk 9/16/10, görsel %80). Kör çözüm 115/115 + 35/35. Yardımcılar `MAT.5.3.5/betikler/ortak535.py` (cokgen, dogrular, panolar+P/DZ/PD, kareli, noktali, yanyana, dz, yildiz).
- **MAT.5.3.6 bitti:** test 115 (16 mantık, en çok %9; harf 27/27/28/27 + 6 AU; zorluk 18/74/23; görsel %94), OYSS 35 (12 kalıp, zorluk 9/16/10, görsel %77). Kör çözüm 115/115 + 35/35. Yardımcılar `MAT.5.3.6/betikler/ortak536.py` (sekil: kenar/açı/çentik/dik işaretli çokgen; coklu; ucg; esaci). Galeri görsellerinin hepsi 2–3 kullanımda.
- **MAT.5.3.7 bitti:** test 115 (17 mantık, en çok %7; harf 26/28/26/27 + 8 AU; zorluk 14/73/28; görsel %96), OYSS 35 (12 kalıp, zorluk 9/16/10, görsel %77). Kör çözüm 115/115 + 35/35. Yardımcılar `MAT.5.3.7/betikler/ortak537.py` (cift, pano, ayri, kare_cift, seg). Not: G38 ipleri eş değil (sol ≈ 6, sağ ≈ 5, kazıklar 8 birim); G12 yarıçap ≈ 7/8 × merkez uzaklığı.
- **MAT.5.1.1 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 10/115) ve o01–o02 (35 OYSS, 12 kalıp, zorluk 7/18/10, görsel 24/35). Galeri görselleri en çok 2 test + 1 OYSS. Yer açılınca: derle → görsel kontrol → paket → kör çözüm → mühür. Yardımcılar `ortak511.py` (oku, btablo, kartlar, ekran, npano, kpano).
- **MAT.5.1.2 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 8/115, görsel 105/115, zorluk 12/77/26) ve o01–o02 (35 OYSS, 12 kalıp, zorluk 8/17/10, görsel 24/35). Yardımcılar `ortak512.py` (modeller, tablo_svg, fis, ekran). Galeri görselleri en çok 2 test + 1 OYSS. Yer açılınca: derle → görsel kontrol → paket → kör çözüm → mühür.
- **MAT.5.4.1 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 8/115, görsel 99/115, zorluk 15/69/31) ve o01–o02 (35 OYSS, 12 kalıp, zorluk 9/18/8, görsel 23/35). Yardımcılar `ortak541.py` (dik, dpano, kareli, tablo_svg, ekran_y). Yer açılınca: derle → görsel kontrol → paket → kör çözüm → mühür.
- **MAT.5.4.2 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 8/115, görsel 103/115, zorluk 18/63/34; her galeri görseli testte en çok 2 kez) ve o01–o02 (35 OYSS, 12 kalıp, en çok 4, zorluk 8/18/9, görsel 33/35). Yardımcılar `ortak542.py` (bk, kpano, isaretli, kismi, dyazi; ortak541'i içe alır). Yer açılınca: derle → görsel kontrol → paket → kör çözüm → mühür.
- **MAT.5.4.3 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 8/115, görsel 106/115, zorluk 17/65/33; her galeri görseli testte 2 kez) ve o01–o02 (35 OYSS, 12 kalıp, en çok 4, zorluk 8/18/9, görsel 33/35). Yardımcılar `ortak543.py` (rozet, rdik, rpano; ortak542'yi içe alır).
- **MAT.5.4.4 betikleri hazır (yalnız metin):** b01–b05 (115 test, 16 mantık, en çok 8/115, görsel 104/115, zorluk 18/63/34; G01–G40 testte 2'şer kez) ve o01–o02 (35 OYSS, 12 kalıp, en çok 4, zorluk 8/18/9, görsel 34/35; her galeri görseli OYSS'de en çok 1 kez). Yardımcı `ortak544.py` (icdis; ortak543'ü içe alır).
- Sıradaki (yer açılınca): 5.1.1, 5.1.2, 5.4.1, 5.4.2, 5.4.3 ve 5.4.4 derle → görsel kontrol → paket → kör çözüm → mühür; MAT.5.3.1'e +15 test, +5 OYSS ve 12 OYSS mühürü.

## Kaldığım yer (MAT.5.3.1 eski hat)
1. OYSS: seçilen 15 maddeden 12'si kör çözüme girecek, sonra mühür.
2. Yedek test maddelerinden değişenler (15, 18, 22, 28, 30, 34, 36, 45, 47, 74, 76, 94) ancak seçime alınırsa denetlenecek.
3. Sonraki kazanımlar baştan 50 + 15 yazılacak; her 50'lik sette en az 10 mantık, hiçbiri %20'yi geçmez.
4. A düzeniyle baskı (yalnız yedek olmayanlar): `python3 /mnt/project-files/sayfa_duzeni/kod/a_duzeni.py <set> --cozumlu`. Çok sütunlu seçenek ("a|b", `sutun` alanı) A düzeninde denenmedi.
5. Sonra MAT.5.3.2 → MAT.5.4.4 (5. sınıf 1. dönem kalan 12 kazanım).

## Çalışma ortamı notu
Derleme /tmp/fw (FeWrite kökü) ve /tmp/work/gen üzerinde yapılıyor; ikisi de geçici. Yarın yeni oturumda `betikler/`
içindeki .py dosyaları /tmp/work/gen'e, `betikler/kademe_yerel.json` /tmp/fw/standart/brans/ortaokul/kademe.json'a, `standart/` araçları ortaokul-motoru/scripts'ten /tmp/fw/standart/araclar'a kopyalanmalı.

# Fen v2 yeniden yazım briefi (Mert onaylı pilot standardı, 19.12.2026)

Onaylı örnekler (önce ikisini oku ve tarzı birebir izle):
- `ortaokul_fen/_pilot/F.8.3.1.1_Kati_Basinci/sorular.py` (+ `cozumlu.pdf`)
- `ortaokul_fen/_pilot/FB.6.3.5_Insanda_Ureme/sorular.py`
- Dil örneği (matematik, Mert "tüm soru dillerini böyle istiyorum" dedi): `/mnt/project-files/matematik_dil_ornegi/MAT.7.1.1_ornek_12_soru.md`
- Mert'in referans soru görüntüsü: `/mnt/user-data/uploads/a1a214ee-image.png`

## Çıktı
`sorular.py` (KOD, AD, `from ciz import *`, CIZ, GEM, T, O) → kurucu: `cd /home/user/site-sorulari/ortaokul_fen && python3 _arac/kur2.py <klasör>`.
Kurucu denetim hatası vermeden geçene kadar düzelt; `--zorla` YASAK. Sayı: 50 test + 15 OYSS.
Kazanım kapsamını program metninden doğrula: `/tmp/fen.txt` (yoksa `pdftotext -layout /mnt/project-files/meb_belgeleri/Ogretim_Programlari/Fen_Bilimleri_3-8_Ogretim_Programi_2026.pdf /tmp/fen.txt`); 8. sınıf için ayrıca `/mnt/project-files/meb_belgeleri/Ogretim_Programlari/8_sinif_2018_programlari/` ve `/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Fen_8.md`. Program dışına taşma; "kavram açıklanır" düzeyindeki konuyu hesap sorusuna çevirme.

## Dil
- Kök bir durumla açılır (kişi, yer, amaç): "Bir inşaat ustası…", "Okul biyoloji kulübü…". "Görselde / Görseldeki / Şekilde / Tabloda / Grafikte" ile AÇILMAZ.
- Soru cümlesi görselin türünü adlandırır: "Tablodaki ölçümlere göre…", "Kerem'in şemasındaki…", "Termometreye göre…". "Buna göre" sette en çok 3 kez.
- Kalın soru cümlesi aynı haliyle en çok 2 kez; kökün ilk 3 kelimesi en çok 2 kez (kurucu denetler) — bunu gerçekten farklı soru türleriyle sağla.
- En az 10 mantık (`tip`), hiçbiri %20'yi geçmez: deney tasarımı/değişkenler, deney-gözlem yorumlama, hipotez sınama, neden-sonuç, varsayım ("… olsaydı"), hata bulma, görüş değerlendirme (diyalog), model-benzetme, süreç sıralama, karşılaştırma, veri/grafik yorumlama, karar/en uygun tercih, olumsuz kök, öncüllü, D-Y dizisi, tanılayıcı dallanmış ağaç.
- Kalıplar (`kalip`): öncüllü, bağlam, grafikli, görselli, uzun şıklı mutlaka var. Zorluk ≈ 17/17/16.
- Bağlamlar çeşitli; aynı karakter adı en çok 2 soruda.
- Şıklar paralel ve yakın uzunlukta; çeldiriciler gerçek kavram yanılgılarına dayanır; `cel` gerekçeleri yazılır.
- `coz`: her soruya özgü 2-4 cümle (hangi veriye bakılır, neden doğru, en güçlü çeldirici neden yanlış). Ortak ilke metni kopyalanmaz.
- OYSS: 15 madde, 2-3 alt soru `(alt kök, beklenen, puan, kısmi ölçüt)`; kısmi ölçüt maddeye özgü ("her doğru öğe 2 puan" YASAK). En az 10'u görselli, en az 3'ü deney/çözüm tasarlatır. OYSS kökleri de aynı dil kurallarına uyar.

## Görsel
- Testin en az %60'ı görselli; HER GÖRSEL YALNIZ BİR SORUDA (etiketi değişmiş kopya da aynı sayılır).
- Görsel çözüm için gereken veriyi taşır; görsele bakmadan çözülen görselli soru olmaz. İçi "?" olan 2-3 satırlık tablo, tek sayılık kutu gibi bilgisiz görsel YASAK. Tablolar en az 3 satır gerçek veri.
- Veri grafikleri, ölçüm tabloları, akış/döngü şemaları, ölçekli basit düzenekler kodla → `CIZ` (ciz.py yardımcıları ya da sorular.py içinde kendi matplotlib fonksiyonların). Yazılar okunaklı olsun (en az 9 pt, figür genişliği ≤ 6 inç).
- Gerçek sahne, organ, canlı, insan, alet, deney düzeneği içeren görseller Gemini → `GEM["Pnn"]=("<İngilizce ayrıntılı istem>", ["alt etiket", ...])`: panel sayısı ve yerleşim, her nesne/konum/ölçü, cevabı belirleyen ayrıntı açıkça, bilerek gösterilmeyen şey. Görselde yazı/rakam YOK; etiketleri listeyle ver. Stil ekini kurucu ekler. Çıplak insan bedeni yok; organlar ders kitabı şeması gibi.
- Anahtarlar P01, P02… (test + OYSS ortak sayaç). Kabaca yarı kod, yarı Gemini.
- Kodla çizdiğin her görseli `gorseller/` içinde Read ile aç ve bak: taşma, üst üste binme, okunmayan yazı kalmasın.

## Kalite
Her test sorusunu cevaba bakmadan yeniden çöz; tek doğru yoksa ya da görselsiz çözülüyorsa düzelt. Bilimsel hata yok.
Git commit YAPMA; yalnız kendi klasörüne yaz.

## Rapor (yalnız bunu dön)
Kurucunun özet satırı, mantık dağılımı, Gemini istem sayısı, program kapsamıyla ilgili kararların (1-2 cümle).

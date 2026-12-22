# Fen 5-6 · yeniden yazım briefi (22.12.2026)

Oku (bu sırayla): `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-§10; çelişkide o geçerli) · `_arac/URETIM_BRIEFI.md` (v2 yazım standardı; Mert'in onayladığı dil) · `_arac/kur2.py` başındaki açıklama · onaylı örneklerden birinin ilk 15 sorusu: `python3 _arac/oku.py 8_sinif/F.8.3.1.1_Kati_Basinci T`.
Mert'in beğendiği son örnekler: `/mnt/project-files/asama5_skill_v2/ornekler/Ornek_1-3_ilk_taslak.pdf` (bir kez bak).
Çalışma yeri: `/home/user/site-sorulari/ortaokul_fen`.

## İş
Klasördeki `sorular.py` eski biçimdedir (kur.py); eski soruları `site.json` ve `oyss.json`'dan oku. Eski setlerin kusuru: "soru işaretli yere ne yazılmalıdır" gibi tekrar eden soru cümleleri, bağlamsız kökler, eksik çeldirici gerekçesi, kısa çözüm, birbirine benzeyen basit çizimler, uzun doğru şık.
`sorular.py`'yi v2/v3 biçiminde **yeniden yaz**: 50 test + 15 OYSS. Eski sorudaki iyi düşünme işini ve doğru veriyi koruyabilirsin (`onar`), zayıfını yeni kurgu ve bağlamla yaz (`yenile`).

1. Kapsam: `/tmp/fen.txt` (program 2026; kodu ara, süreç bileşenlerini ve açıklamayı oku) ve `/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Fen_5.md` / `Fen_6.md`. AD kazanım metniyle birebir. Program dışına çıkma; kavram düzeyindeki konuyu hesap sorusuna çevirme. Dil 5-6. sınıf düzeyinde: kısa cümle, tanıdık durum.
2. Plan: 65 soruluk tablo kur (kurgu, uyaran türü, bağlam alanı). Aynı kurgu + aynı uyaran + aynı bağlam bir kez. Hiçbir kurgu ya da `tip` %20'yi geçmez; en az 10 kurgu.
3. Her soruda: `tip, kalip, kurgu, z, k, s, cel, coz`, görselliyse `g` ve `islev`. Zorluk ≈17/17/16. Kalıplar: öncüllü, bağlam, grafikli, görselli, uzun şıklı mutlaka var. En çok 5 bağlamsız soru (`baglam=False`).
   Çözüm ve gerekçelerde şık sırasına gönderme yapma ("ikinci seçenek", "B seçeneği" YOK; kurucu şıkları karıştırır); şıkkın içeriğini söyle.
4. OYSS: her alt soru "-ınız/-iniz" görev cümlesi, en çok 2 görev, soruya özgü kısmi puan, en az 3 kök ailesi, uyaran türü art arda aynı değil, en az 10'u görselli, en az 3'ü deney/model/çözüm tasarlatır.
5. Görsel: testin ≥%60'ı görselli, her görsel tek soruda, görsel kapatılınca soru çözülemez. Veri grafiği, veri tablosu ve ölçü taşıyan yalın şema: `CIZ` (yazı ≥ 9 pt, figür ≤ 6 inç; sonra Read ile bak, taşma/çakışma/kesik yazı kalmasın, renk cevabı ele vermesin). Sahne, organ, canlı, alet, deney düzeneği: `GEM["Pnn"]=("İngilizce ayrıntılı istem", ["alt etiket", ...])`: panel sayısı ve yerleşim, nesne sayıları, oranlar, cevabı belirleyen ayrıntı, bilerek gösterilmeyen öge; görselde yazı, harf, rakam yok (gerekirse yıldız/üçgen/daire/kare işaretçi). Setteki istemler birbirinin benzeri olmasın (en çok 1 "malzemeler masada" sahnesi, aynı organ şeması en çok 2 kez ve farklı görünüşte). Yaklaşık yarı GEM, yarı CIZ.
6. Cevaba bakmadan her soruyu yeniden çöz; sayıları ve gerekçeleri izle. Bilim hatası bırakma.
7. `python3 _arac/kur2.py <klasör> --denetle` TEMİZ → `python3 _arac/kur2.py <klasör> --pdfsiz`. `--zorla` YASAK. Eskiden kalan `KOR_COZUM.txt` dosyasını sil (eski sorulara aittir).

Yazarken dosyayı parçalara böl (ör. yardımcı çizimler, T 1-25, T 26-50, O), sonra birleştir; taslakların `/tmp/w/<KOD>/` altında dursun. Yalnız sana verilen klasörlere yaz, `/mnt/project-files`'a YAZMA (dosya sınırı). Git komutu ve alt ajan yok.

## Dönüş (yalnız bu)
Kazanım başına: KOD · kurucunun özet satırı · korunan/yeniden yazılan soru sayısı · GEM sayısı · kapsam kararın (1 cümle) · yapmadığın kontrol.

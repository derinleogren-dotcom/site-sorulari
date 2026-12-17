# İlkokul havuzu · ilerleme (1. dönem önceliği)

Kapsam: 1. dönem (1-18. hafta) 293 kazanım. Kazanım başına **50 site sorusu** (`test/`) + **15 OYSS** (`OYSS/`) (Mert 11.12, 20:00: 100+30 iptal). Fazlası `sorular_yedek.json`'da, silinmedi.
Yer: `ilkokul_havuz/<ders>/<sınıf>_sinif/<kod>/{test,OYSS}/sorular.json` + öğrenci/çözümlü PDF (A düzeni, ilkokul sarısı).
Gemini istemleri: `gemini_kuyruk/ilkokul_<ders>/<kod>_Sxx.txt` (vektör ders kitabı stil eki ekli).
Üretim betikleri: `ilkokul_havuz/_betikler/`.

Kurallar: 1-3. sınıf 3 şık, 4. sınıf 4 şık; öncüllü yok (MEB); görsel ≥ %60 (1. sınıf ≥ %80); zorluk 33/34/33; cevap harfi dengeli; 1. sınıfta yönergeyi öğretmen okur, uzun şıklı kalıp yok.

| Ders | Sınıf | Kod | Test | OYSS | Kör çözüm | Gemini görseli | Not |
|---|---|---|---|---|---|---|---|
| Matematik | 1 | MAT.1.3.1 | 50 (14 kalıp) + 50 yedek | 15 (5 görev) + 15 yedek | 90/90 tutarlı (sahne resmi bekleyen 10 hariç) | 5 sahne | v2, çeşitlilik kuralına göre |
| Matematik | 1 | MAT.1.3.2 | 50 (13 kalıp) + 50 yedek | 15 (5 görev) + 15 yedek | 86/90 → 4 görüş sorusundaki anahtar hatası düzeltildi | 5 sahne | v2 |

## Kaldığım yer (11.12.2026, 20:00 TSİ)
- Mert: bugün yalnız görsel üretimi; soru yazımı yarın, dersler sınıf sınıf paralel işlere bölünecek.
- Bitti: MAT.1.3.1, MAT.1.3.2 (v2, çeşitlilik kuralıyla; test + OYSS + PDF). Gemini kuyruğunda 10 sahne istemi: `gemini_kuyruk/ilkokul_matematik/MAT.1.3.1_S01-05.txt`, `MAT.1.3.2_S01-05.txt`.
- Yarım: `_betikler/mat_1_1_1.py` (100+30 üretir; ardından `sec50.py MAT.1.1.1` ve `denge.py` ile 50+15'e indirilir ya da plan doğrudan 50+15'e çekilir) yazıldı, henüz çalıştırılmadı ve kör çözülmedi (13 kalıp + 5 OYSS görevi).
- Son kör çözümden sonra yapılan küçük düzeltmeler (MAT.1.3.2 görüş ve D/Y soruları, MAT.1.3.1 sayısal şıklar) yeniden kör çözülmedi.
- Sıra: Matematik 1 1. dönem: MAT.1.1.1 → 1.1.2 → 1.1.3 → 1.1.4 → 1.1.5 → 1.1.6 → … (kazanimlar/Matematik_1.md, 1-18. hafta).
- Altyapı: `_betikler/ortak.py` (Havuz sınıfı: dengeli cevap, zorluk, OYSS, Gemini istemi yazma), `ikon.py`, `yon.py`, `es.py`. Kurallar: `01_CESITLILIK_VE_GORSEL_ORANI.md`, `/mnt/project-files/MERT_KARARLARI.md`.
- Paralel işlere bölmek için: her iş `ortak.Havuz` ile kendi `<ders>_<sınıf>_<kod>.py` betiğini yazar; kazanım listesi `kazanimlar/<Ders>_<sınıf>.md`, 1. dönem = 1-18. hafta.

## Görsel üretimi (11.12.2026 akşam, vektör karma yol)
Bu thread: Hayat Bilgisi 1-3 + Türkçe 1. Diğer dersler 5 paralel thread'de (Matematik 1-4, Fen 3-4 + Sosyal 4, İngilizce 2-4, Din 4 + İHVD 4, Türkçe 2-4).
Mert kararı (11.12 23:22): görseller bitince yarını beklemeden soru yazımına geçilir (MERT_KARARLARI.md kuralları); HB 1-3 ve Türkçe 1 soruları bu thread’de.
Ortak yardımcı: `gorseller/_ilkokul/ilk.py` + `OKU_BENI.md`. İlerleme: `gorseller/hayat_bilgisi/ILERLEME.md`, `gorseller/turkce/ILERLEME.md`.
Bitti (HB): 1.1.1 (17), 1.1.2 (16), 1.1.3 (12), 1.1.4 (10), 1.2.1 (8), 1.2.2 (6), 1.2.3 (7), 1.2.4 (7), 1.3.1 (6), 1.3.2 (5), 1.3.3 (6), 1.4.1 (6), 2.1.1 (13), 2.1.2 (10), 2.1.3 (8), 2.1.4 (7), 2.2.1 (6), 2.2.2 (5), 2.2.3 (5), 2.2.4 (5), 2.3.1 (5), 2.3.2 (6), 2.3.3 (5), 2.4.1 (4), 3.1.1 (11), 3.1.2 (9), 3.1.3 (6), 3.2.1 (4), 3.2.2 (5), 3.2.3 (5), 3.3.1 (4), 3.3.2 (5), 3.3.3 (3). HB 1. dönem görselleri TAMAM.
Bitti (Türkçe 1): T.D.1.1 (4), T.D.1.2 (15), T.D.1.3 (14), T.D.1.4 (4), T.K.1.2 (4), T.K.1.3 (5), T.Y.1.1 (10), ses ızgaraları SES_v2 (70, 16 ses; cevap: SES_v2/CEVAPLAR.md).
Sıradaki: HB 1-3 ve Türkçe 1 görselleri 1. dönem için TAMAM; soru yazımına geçildi.
Türkçe 1 ses/harf (T.O.1.1, T.Y.1.2-1.3): SES_v2 16 ses kapsıyor; nesnesi yetmeyen sesler (n, ı, ü, ö, y, z, c, ş, v, ğ, f, j, o) parça kuyruğunda (gemini_kuyruk/parca/EKSIK_PARCALAR.md).

## Hayat Bilgisi / Türkçe 1 soruları (bu thread, 12.12 gece)
Derleyici: `_betikler/sozel3.py` (sınıf ve şık sayısı parametreli; sayısal şıklar artan; cevap harfi dengeli; aynı görsel art arda gelmez; çözüm = gerekçe + her yanlış şıkkın nedeni). Kör çözüm paketi: `_betikler/kor_paket.py`; sonuçlar `denetim/`.
| Kod | Test | OYSS | Kalıp | Görselli | Kör çözüm |
|---|---|---|---|---|---|
| HB.1.1.1 | 50 | 15 | 10 | 45/50 | 50/50; 1 belirsiz kök düzeltildi (beslenme kutusu) |
| HB.1.1.2 | 50 | 15 | 11 | 45/50 | 50/50; 1 kök netleştirildi (kapı) |
| HB.1.1.3 | 50 | 15 | 11 | 45/50 | 49/50 (46'da çözücü kayması); 2 kök netleştirildi (kütüphane balonu, tatbikat şıkkı) |
| HB.1.1.4 | 50 | 15 | 10 | 45/50 | 50/50; kart-giysi rengi ipucu köke eklendi, ayna kuyruğu ve tayt belirsizliği giderildi |

## İngilizce 2-4 soruları (İngilizce thread, 11.12 akşam)
Yazıcı: `_betikler/ing_ortak.py` (denetim: 50 test 16/18/16, OYSS 15 5/5/5, ≥8 kalıp, kalıp ≤10, görsel ≤3 kullanım, görsel oranı 2.sınıf %85 / 3. %80 / 4. %70, şık sayısı 3/3/4, US kelime aralığı, cevap harfi dengeli). Ünite betikleri: `_betikler/ing_<s>_<ü>.py`. PDF: `_betikler/ing_pdf.py <test|OYSS> <çıktı.pdf> [--cozumlu]`.
Gruplama: ünite başına 50+15 (2-3. sınıf TYMM kodları ünite içinde tek tema; 4. sınıf için Mert'e karar kartı soruldu, cevap bekleniyor).
| Ünite | Görselli | Kalıp |
|---|---|---|
| ENG.2.1 / 2.2 / 2.3 | 45 / 46 / 46 | 13 |
| ENG.3.1 / 3.2 / 3.3 | 42 / 42 / 42 | 13 |
| E4.1 / E4.2 / E4.3 / E4.4 / E4.5 | 37 / 37 / 36 / 36 / 36 | 14-15 |
Kör çözüm (ayrı ajan) yapılmadı; denetim görsellerle tek tek karşılaştırma.
İngilizce kör çözüm (11.12 gece): 550/550 anahtarla tuttu (8'i ikinci turda), 9 belirsiz kök düzeltildi, PDF'ler yenilendi. Rapor: `ingilizce/denetim/KOR_COZUM_RAPORU.md`. 4. sınıf ünite başına 50+15 (Mert onayı, karar kartı).
| HB.1.2.1 | 50 | 15 | 10 | 46/50 | 50/50; 2 sayma kökü netleştirildi |
| HB.1.2.2 | 50 | 15 | 10 | 45/50 | 50/50; kapı çalma ipucu köke eklendi |
| HB.1.2.3 | 50 | 15 | 9 | 47/50 | 50/50; HB.1.1.3_V12 düzeltildi (çocuklar yoldaydı, kaldırıma alındı; sahneler.py y değerleri) |

## Matematik 1-4 soruları (Matematik görsel thread'i, 11.12 gece)
Derleyici: `_betikler/sozel3.py` (görseller `gorseller/matematik_ilk/<sınıf>/<kod>/`, sayılar sahneler.py kodundan doğrulanır). Betik: `_betikler/mat_<s>_<x>_<y>_v2.py`. PDF: `bas_sozel.sh`.
| Kod | Test | OYSS | Kalıp | Görselli | Not |
|---|---|---|---|---|---|
| MAT.1.1.1 | 50 | 15 | 10 | 47/50 | v2 (vektör görsellerle); eski mat_1_1_1.py kullanılmadı · kör çözüm 50/50 (V08 muzlar düzenlendi, 1 kök netleşti) |
| MAT.1.1.2 | 50 | 15 | 10 | 45/50 | v2; V12 kabı düzeltildi (4 boncuk görünür) · kör çözüm 50/50 (serçe ve kap kökleri görselle uyumlandı) |
| MAT.1.1.3 | 50 | 15 | 10 | 45/50 | v2; sayma yönü her kökte · kör çözüm 50/50 (yarış/kantin köklerine renk-isim eklendi) |
| MAT.1.1.4 | 50 | 15 | 10 | 45/50 | v2; görünüş yanıltması (K17) çeldiricileri · kör çözüm 50/50 (bayrak yok) |
| MAT.1.1.5 | 50 | 15 | 9 | 45/50 | v2; birer/ikişer/beşer/onar ileri, 20'den geri · kör çözüm 50/50 (1 kök netleşti) |
| MAT.1.1.6 | 50 | 15 | 9 | 46/50 | v2; AB/AAB/ABC, artan ve azalan örüntüler · kör çözüm 50/50 (bayrak yok) |
| MAT.1.1.7 | 50 | 15 | 9 | 45/50 | v2; tahmin, referans öbekli · kör çözüm 50/50 (sepet kökü görselle uyumlandı) |
| MAT.1.1.8 | 50 | 15 | 9 | 46/50 | v2; karış/adım/ataç/silgi, eşit kollu terazi · kör çözüm 50/50 (2 kök netleşti) |
| MAT.2.1.1 | 50 | 15 | 8-9 | 42/50 | v2; onluk-birlik modelleri · kör çözüm 50/50 |
| MAT.2.1.2 | 50 | 15 | 8-9 | 39/50 | v2; çözümleme; V12 vazo çiçekleri ayrıldı · kör çözüm 50/50 (1 kök sadeleşti) |
| MAT.2.1.3 | 50 | 15 | 8-9 | 42/50 | v2; sıralama, < > = · kör çözüm 50/50 (işaretler kökte &amp;lt;/&amp;gt; ile) |
| MAT.2.1.4 | 50 | 15 | 8 | 42/50 | v2; ileri/geri ritmik sayma · kör çözüm 50/50 (geri atlama ok uçları düzeltildi, ortak mi.py) |
| MAT.2.1.5 | 50 | 15 | 8 | 41/50 | v2; şekil ve sayı örüntüleri · kör çözüm 50/50 (bayrak yok) |
| MAT.2.1.6 | 50 | 15 | 8 | 40/50 | v2; referansla tahmin · kör çözüm 50/50 (5 bayrak: V03 bilye 11→10, V06 ağaçta 32 elma, 2 seçenek dili) |
| MAT.2.2.1 | 50 | 15 | 10 | 40/50 | v2; toplama-çıkarma problemleri · kör çözüm 50/50 (bayrak yok) |
| MAT.2.2.2 | 50 | 15 | 8 | 39/50 | v2; tahmin ve zihinden işlem · kör çözüm 50/50 (bayrak yok) |
| MAT.2.3.1 | 50 | 15 | 8 | 41/50 | v2; geometrik cisimler · kör çözüm 50/50 (2 bayrak: V08 mavi blok prizma yapıldı, hediye kutusu prizma diye düzeltildi) |
| MAT.2.3.2 | 50 | 15 | 9 | 41/50 | v2; cisimlerle yapılar · kör çözüm 50/50 (bayrak yok; tekerlek kökü "görünen" diye netleşti) |
| MAT.2.3.3 | 50 | 15 | 9 | 42/50 | v2; şekillerle modeller · kör çözüm 50/50 (bayrak yok; V03 robot gövdesi dikdörtgen yapıldı, V02 tekerlek 9) |
| MAT.2.3.4 | 50 | 15 | 8 | 41/50 | v2; yön, konum, büyüklük · kör çözüm 50/50 (bayrak yok; V05 eğik küp kadraja alındı, "rafta" düzeltildi) |
| MAT.2.3.5 | 50 | 15 | 8 | 39/50 | v2; standart olmayan araçlarla sıvı ölçme/tahmin · kör çözüm 50/50 (10 bayrak giderildi: V11 "ağzına kadar dolu" ifadesi kaldırıldı, V03 boş balonlar silindi, V04 kova gövdesi nötr renge alındı) |
| MAT.3.1.1 | 50 | 15 | 9 | 42/50 | v2; 3. sınıf, 1000'e kadar sayıların temsilleri · kör çözüm 50/50 (1 bayrak: "pul" yerine "blok"; kavanoz seçeneği sayıyla netleşti) |
| MAT.3.1.2 | 50 | 15 | 9 | 39/50 | v2; 1000'e kadar sayıları çözümleme · kör çözüm 50/50 (1 bayrak: olumsuz kök "sonucu eşit değildir" diye netleşti; V12 boş balon silindi) |
| MAT.3.1.3 | 50 | 15 | 9 | 39/50 | v2; 1000'e kadar sayıları sıralama · kör çözüm 50/50 (1 bayrak: V03 yeşil nokta 389→385, çentikten uzaklaştı; V09 boş balon silindi) |
| MAT.3.1.4 | 50 | 15 | 9 | 39/50 | v2; ileri-geri ritmik sayma (1000'e kadar) · kör çözüm 50/50 (2 bayrak: "380 de dahil" netleşti, Yusuf hatası 310 yapıldı; adımlar kazanımdaki ritimlere çekildi) |
| MAT.3.1.5 | 50 | 15 | 9 | 38/50 | v2; tek-çift sınıflama · kör çözüm 50/50 (4 bayrak: tablo kökü "aynı kuralla sürdürülürse" netleşti; V11 koltuklar gri yapıldı, mavi daireler görünür) |
| MAT.3.1.6 | 50 | 15 | 9 | 36/50 | v2; tek-çift toplam kuralları (tümevarım) · kör çözüm 50/50 (bayrak yok; V11 boş balon silindi, 2 kök dili düzeltildi) |
| MAT.3.1.7 | 50 | 15 | 9 | 40/50 | v2; şekil ve sayı örüntüleri · kör çözüm 50/50 (bayrak yok; tekrarlayan örüntü sorusu tek doğrulu hâle getirildi) |
| MAT.3.1.8 | 50 | 15 | 9 | 39/50 | v2; referansla tahmin (100'e kadar) · kör çözüm 50/50 (6 bayrak: V01 küçük kavanoz büyütüldü, V05 halkadaki kuşlar içeri alındı; 1 sayı görselle eşleştirildi) |
| MAT.3.1.9 | 50 | 15 | 9 | 39/50 | v2; bütün, yarım, çeyrek (kesir gösterimi) · kör çözüm 50/50 (1 bayrak: 2/4 gösterimi kaldırıldı, "iki çeyrek" diye yazıldı; V12 boş balon silindi) |
| MAT.3.1.10 | 50 | 15 | 9 | 38/50 | v2; birim kesir olarak çözümleme · kör çözüm 50/50 (bayrak yok; 2 kök dili netleşti) |
| MAT.3.1.11 | 50 | 15 | 9 | 38/50 | v2; pay-payda ilişkisi · kör çözüm 50/50 (bayrak yok; V11 eş olmayan şerit belirginleştirildi, balon silindi; balon ifadesi düzeltildi) |
| MAT.3.1.12 | 50 | 15 | 9 | 42/50 | v2; analog-dijital saat · kör çözüm 50/50 (1 bayrak: 'bir buçuk' kökü düzeltildi; V05 4:20→2:40 kollar ayrışsın diye) |
| MAT.3.1.13 | 50 | 15 | 9 | 42/50 | v2; zaman ölçü birimleri · kör çözüm 50/50 (1 bayrak: V03 tur oku ters yöndeydi, saat yönüne çevrildi) |
| MAT.3.1.14 | 50 | 15 | 9 | 40/50 | v2; süre tahmini · kör çözüm 50/50 (1 bayrak: filiz gün sayısı kökü netleştirildi; V05/V03 metinleri görsele uyduruldu; V12 balon silindi) |
| MAT.3.1.15 | 50 | 15 | 9 | 43/50 | v2; uzunluk-kütle birimleri · kör çözüm 50/50 (bayrak yok; V07 ip düzleştirildi, V10 kırpılan silgi düzeltildi, V12 balon silindi) |
| MAT.3.1.16 | 50 | 15 | 9 | 45/50 | v2; madenî ve kâğıt paralar · kör çözüm 50/50 (bayrak yok) |
| MAT.3.2.1 | 50 | 15 | 9 | 42/50 | v2; tahmin ve zihinden toplama-çıkarma · kör çözüm 50/50 (8 soruda ajanın harfi kaydı, gerekçeleri anahtarla aynı; 3 bayrak: görselde olmayan kişilerin betimlemesi kökten çıkarıldı; V11 balon silindi) |
| MAT.3.2.2 | 50 | 15 | 9 | 41/50 | v2; toplama-çıkarma çözümleme · kör çözüm 50/50 (bayrak yok; V05 balon ve V08 üst üste kutu sahneler.py'de düzeltildi; PNG ve PDF yenilendi) |
| M.4.1.1.1 | 50 | 15 | 10 | 40/50 | v2; 4. sınıf, 4-6 basamaklı sayıları okuma-yazma · 4 seçenek · kör çözüm 50/50 (bayrak yok; 4 soruda ajanın harfi kaydı, gerekçeler anahtarla aynı; 1 seçenek dili netleşti) |

## Fen 3-4 / Sosyal 4 soruları (Fen-Sosyal görsel thread'i, 11.12 gece)
Betikler: _betikler/fen_<sınıf>_<x>_<y>.py, _betikler/sos_4_<x>_<y>.py (sozel3.derle). PDF: bas_sozel.sh.
- ✓ FB.3.1.1 (50+15, görselli 38/50, 11 kalıp) · kör çözüm 50/50 anahtar tuttu; 5 bayrak (görsel/dil) düzeltildi
- ✓ FB.3.1.2 (50+15, görselli 39/50, 11 kalıp) · kör çözüm 50/50 anahtar tuttu; 5 bayrak (görsel uyumu) kök düzeltmesiyle giderildi
- ✓ FB.3.2.1 (50+15, görselli 41/50, 12 kalıp) · kör çözüm 50/50 anahtar tuttu; 3 belirsiz kök netleştirildi
- ✓ FB.3.2.2 (50+15, görselli 40/50, 11 kalıp) · kör çözüm 48/50 (2 fark görsel-kök uyumsuzluğundan); 10 kök resimle uyumlandı
- ✓ FB.3.2.3 (50+15, görselli 38/50, 11 kalıp) · kör çözüm 50/50 anahtar tuttu; kurbağa ve fasulye aşama kırpması (ilk_ek.asama çokgen kırpma) düzeltildi, 2 kök netleştirildi
- ✓ FB.3.3.1 (50+15, görselli 38/50, 12 kalıp) · kör çözüm 50/50 anahtar tuttu; 3 kök resimle uyumlandı
- ✓ FB.3.3.2 (50+15, görselli 39/50, 12 kalıp) · kör çözüm 50/50 anahtar tuttu; V06 kabuk yeniden çizildi, kökler resimle uyumlandı
- ✓ FB.3.4.1 (50+15, görselli 41/50, 11 kalıp) · kör çözüm 50/50 anahtar tuttu; V12 halka ve uçurtma ipi düzeltildi, V06 kökleri resme uyumlandı
- ✓ FB.3.4.2 (50+15, görselli 39/50, 12 kalıp) · kör çözüm 50/50 anahtar tuttu; süzme sırası, çay (demlik), sayma kökleri netleştirildi
- ✓ FB.3.4.3 (50+15, görselli 39/50, 12 kalıp) · kör çözüm 49/50; sahildeki cam şişe köklere eklendi (sayma cevabı 3), V03 kökleri “Ece’nin attığı şişe” olarak düzeltildi · Fen 3 1. dönem tamam
- ✓ F.4.1.1.1 (50+15, 4 şık, görselli 37/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V13 el feneri çizildi, V15 büyüteç halkası karaya alındı
- ✓ F.4.1.1.2 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 2 tur: 1. turda 6 uyuşmazlık (çözücü harf kayması + 1 belirsiz sıra), kökler düzeltildi; 2. tur 50/50
- ✓ F.4.1.1.3 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V04 fırça, V15 göl/kara karşılaştırması ve kedi izi kökleri resme uyumlandı
- ✓ F.4.1.2.1 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V08 kare sırası düzeltildi
- ✓ F.4.1.2.2 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V03 gölge yönü, V06 yörünge okları, V13 Güneş yönü düzeltildi
- ✓ F.4.2.1.1 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; elma kökü ve sepet tarifi düzeltildi
- ✓ F.4.2.1.2 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; 'bütün besinler' kökü yumuşatıldı
- ✓ F.4.2.1.3 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V08/V09 kökleri resme uyduruldu, muz deneyi serin/sıcak yapıldı
- ✓ F.4.2.1.4 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; V06 matara ve muz banka taşındı
- ✓ F.4.2.1.5 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50 anahtar tuttu; %70 için V11 (grafik) ve V12 (iki oda) eklendi; V03 kökleri resme uyduruldu
- ✓ F.4.2.1.6 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; %70 için V11 (kampanya grafiği) ve V12 (sözleşme) eklendi; dede/telefon ve askı kökleri resme uyduruldu
- ✓ F.4.3.1.1 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; V02, V03, V07, V08, V11, V13 düzeltildi (çocuklar artık cisme dokunuyor; V07'de tuğla yerine kutu, V13'te top ayakla durduruluyor)
- ✓ F.4.3.2.1 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; %70 için V11 (ataç grafiği) ve V12 (üç mıknatıs çifti) eklendi; V01 disk mıknatıs yeniden çizildi
- ✓ F.4.3.2.2 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; %70 için V09 (iğne-düğme), V10 (kâğıt-ataç grafiği), V11 (metaller), V12 (tahta altı mıknatıs) eklendi; V04 ataç mıknatıs tarafına taşındı
- ✓ F.4.3.2.3 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; V02 yerdeki hurda kaldırıldı, V12 grafik başlığı eklendi, pusula kökleri resme uyduruldu
- ✓ F.4.3.2.4 (50+15, 4 şık, görselli 36/50, 13 kalıp) · kör çözüm 50/50; %70 için V11 (balık oyunu) ve V12 (iğne toplayıcı grafiği) eklendi; anahtarlar griye (demir) çevrildi, V01 çubuk ele uzatıldı, V09 başlık
- ⏸ Depo 9,7 GB: koordinatör PNG/PDF yazımını durdurdu (12.12 gece). Fen 4 madde ünitesi (F.4.4.x) yeni görsel istediği için bekliyor; Sosyal 4 yalnız sorular.json + kör çözüm olarak ilerliyor, PDF'ler yer açılınca bas_sozel.sh ile basılacak.
- ✓ SB.4.1.1 (50+15, 4 şık, görselli 33/50, 13 kalıp) · kör çözüm 50/50 · PDF YOK (bekliyor); kimlik bilgileri kökte verildi, V09 2020 doğum günü (4 mum), V14 kart masanın yanında
- ✓ SB.4.1.2 kronolojik sıra · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 · PDF YOK (bekliyor) · betik _betikler/sos_4_1_2.py
- ✓ SB.4.1.3 ilgi, ihtiyaç, yetenek · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 · PDF YOK (bekliyor) · betik _betikler/sos_4_1_3.py
- ✓ SB.4.1.4 empati · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 · PDF YOK (bekliyor) · V14 metni 'okuma gözlüğü' oldu (nine sprite'ı gözlüklü) · ⚠ yer açılınca V05'teki yürüyen Yusuf Kerem'le değiştirilmeli (setin başka sorularında Yusuf tekerlekli sandalyede), sonra V05 metinleri Kerem olur
- ✓ SB.4.1.5 farklılıklara saygı · 50 test + 15 OYSS · görselli 33 · kör çözüm 49/50 (27. soru: çözücü grafiği yanlış okudu; grafik net, armut 6 > dondurma 5, soru korundu) · PDF YOK (bekliyor) · ⚠ yer açılınca: V05 şövaleye Ayşe'nin resmi çizilmeli, V11'de Ayşe ve Yusuf masanın üstünde görünüyor (ölçek)
- ✓ SB.4.2.1 aile tarihi · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 (iki belirsiz kök netleştirildi: mesaj gönderme, adım sırası ipucu) · PDF YOK (bekliyor) · ⚠ yer açılınca V14'te telefon Ece'nin eline alınmalı
- ✓ SB.4.2.2 millî kültür · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 (kilim sırası, tezhip eşleştirmesi netleştirildi) · PDF YOK (bekliyor) · ⚠ yer açılınca: V02 4. karedeki hat çerçevesine yazı, V08 takvime gün numaraları eklenebilir
- ✓ SB.4.2.3 geleneksel oyunlar · 50 test + 15 OYSS · görselli 33 · kör çözüm 50/50 · PDF YOK (bekliyor) · ⚠ yer açılınca: V01/V07/V08/V14'te yürüyen sprite'lar sırt çantalı (oyun sahnesi için koşan/çantasız poz gerekli), V05 ip Kerem'in eline bağlanmalı
- ✓ SB.4.2.4 Millî Mücadele: 50 test + 15 OYSS, kör çözüm 50/50 (soru 18 kökü netleştirildi). PDF YOK (bekliyor). ⚠ V11 eldiven modern nitril görünüyor, dönemine uygun yün eldivenle yeniden çizilecek.
- ✓ SB.4.3.1 konum: 50 test + 15 OYSS, kör çözüm 50/50 (cami simgesi tarifi, Ece yol tarifi ve hastane şıkkı netleştirildi). PDF YOK (bekliyor). ⚠ V09 kırmızı yol caminin içinden geçiyor, cami kenarından dolaştırılacak; V01 cami simgesi daha belirgin kubbe-minare olabilir.
- ✓ SB.4.3.6 afet hazırlığı: 50 test + 15 OYSS, kör çözüm 50/50 (numaralandırma, sel, masa ve tabela tarifleri metinde netleştirildi). PDF YOK (bekliyor). ⚠ Görsel düzeltme: V02/V07 Kerem ve Ece masa altında tam çök-kapan-tutun pozunda olmalı; V04/V07 tabelaya toplanma alanı simgesi; V08 masa sağ pencereden uzağa alınmalı ve halkalar numaralanabilir; V09'a hafif afet izi; V11 Kerem tırabzana tutunsun.
| HB.1.2.4 | 50 | 15 | 9 | 47/50 | 50/50 |
| HB.1.3.1 | 50 | 15 | 9 | 45/50 | 50/50; 1 sayma kökü netleştirildi |
| HB.1.3.2 | 50 | 15 | 9 | 45/50 | 50/50; kitap okuma kökü netleştirildi |
| HB.1.3.3 | 50 | 15 | 10 | 45/50 | 50/50; 1 D/Y maddesi görselle uyumlandı |
| HB.1.4.1 | 50 | 15 | 10 | 45/50 | 50/50 |

**HB 1. sınıf 1. dönem tamam: 13 kazanım × (50 test + 15 OYSS) = 650 test + 195 OYSS. Kör çözüm 649/650 (1 çözücü kayması).**

### HB 2. sınıf

| Kod | Test | OYSS | Kalıp | Görselli | Kör çözüm |
|---|---|---|---|---|---|
| HB.2.1.1 | 50 | 15 | 13 | 39/50 | 50/50; V07 köküne hazırlık ipucu eklendi |
| HB.2.1.2 | 50 | 15 | 11 | 38/50 | 49/50 (1 çözücü kayması); V01 köküne Yusuf'un bakışı eklendi |
| HB.2.1.3 | 50 | 15 | 12 | 38/50 | 50/50; V02 süreç soruları görselle uyumlandı |
| HB.2.1.4 | 50 | 15 | 13 | 38/50 | 49/50 (1 çözücü kayması) |
| HB.2.2.1 | 50 | 15 | 12 | 38/50 | 50/50; 2 kök netleştirildi |
| HB.2.2.2 | 50 | 15 | 12 | 38/50 | 50/50; 3 kök netleştirildi |
| HB.2.2.3 | 50 | 15 | 12 | 38/50 | 50/50; 1 kök netleştirildi |
| HB.2.2.4 | 50 | 15 | 11 | 38/50 | 50/50 |
| HB.2.3.1 | 50 | 15 | 13 | 38/50 | 50/50 |
| HB.2.3.2 | 50 | 15 | 11 | 38/50 | 50/50 |
| HB.2.3.3 | 50 | 15 | 12 | 38/50 | 50/50; 1 kök netleştirildi |
| HB.2.4.1 | 50 | 15 | 12 | 38/50 | 50/50; 1 soru yenilendi (cami belirsizliği) |

**HB 2. sınıf 1. dönem tamam: 12 kazanım × (50 test + 15 OYSS) = 600 test + 180 OYSS. Görselli oran her kazanımda ≥%75. Kör çözüm 598/600 (2 çözücü kayması); belirsiz bulunan kökler netleştirildi.**

### HB 3. sınıf

| Kod | Test | OYSS | Kalıp | Görselli | Kör çözüm |
|---|---|---|---|---|---|
| HB.3.1.1 | 50 | 15 | 13 | 35/50 | 50/50 |
| HB.3.1.2 | 50 | 15 | 13 | 35/50 | 48/50; 2 çözücü kayması (grafikte 9 kareli sütunu 8 saydı) |
| HB.3.1.3 | 50 | 15 | 12 | 35/50 | 50/50 |
| HB.3.2.1 | 50 | 15 | 13 | 35/50 | 50/50; 1 kök netleştirildi |
| HB.3.2.2 | 50 | 15 | 12 | 35/50 | 50/50 |
| HB.3.2.3 | 50 | 15 | 12 | 35/50 | 50/50 |
| HB.3.3.1 | 50 | 15 | 11 | 35/50 | 50/50; 2 kök netleştirildi |
| HB.3.3.2 | 50 | 15 | 11 | 35/50 | 50/50 |
| HB.3.3.3 | 50 | 15 | 11 | 35/50 | 50/50; 1 kök netleştirildi |

**HB 3. sınıf 1. dönem tamam: 9 kazanım × (
### Türkçe 1. sınıf
| Kod | Test | OYSS | Kalıp | Görselli | Kör çözüm |
|---|---|---|---|---|---|
| T.D.1.1 | 50 | 15 | 10 | 40/50 | 50/50 |
| T.D.1.2 | 50 | 15 | 11 | 40/50 | 50/50 |
| T.D.1.3 | 50 | 15 | 10 | 40/50 | 50/50; 1 kök netleştirildi |
| T.Y.1.1 | 50 | 15 | 11 | 40/50 | 49/50; 1 çeldirici değiştirildi (balon/ağaç benzerliği) |
| T.K.1.2 | 50 | 15 | 10 | 40/50 | 49/50; 1 kök netleştirildi (resim sırası) |
| T.K.1.3 | 50 | 15 | 10 | 40/50 | 50/50 |
| T.D.1.4 | 50 | 15 | 12 | 40/50 | 50/50 |

**Türkçe 1. sınıf 1. dönem (görseli olan 7 kazanım) tamam: 350 test + 105 OYSS, görselli oran %80, kör çözüm 348/350; belirsiz kökler/çeldiriciler düzeltildi. Kalan: T.O.1.1, T.Y.1.2, T.Y.1.3 (ses/harf; karar bekliyor).**

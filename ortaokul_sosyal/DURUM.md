# Ortaokul Sosyal Bilgiler · Durum (11.12.2026, 17:01)

> YENİ HEDEF (Mert, 17:00): kazanım başına 50 site sorusu + 15 OYSS (100+30 iptal).
> SB.5.1.1'de 101 soru var: yarın 50'si seçilecek (öneri: kör çözümden geçmiş T02–T05 = 52 sorudan, mantık tekrarı en çok olan 2 soru çıkar; T01, T06–T08 yedek havuza). Hiçbir dosya silinmedi.
> Bundan sonra her kazanım: 4 set (13+13+12+12), set içinde her soru ayrı mantık; OYSS 15 = 2 set (8+7).

## Yazılanlar (yalnız 5. sınıf SB.5.1.1)
- Test: 101 soru, 8 set. T01 pilot (12, eski tek mantık + animasyon görselleri, yeniden ele alınmalı), T02–T06 13'er, T07 12, T08 12.
  - T02–T08'de her soru farklı alt tip (Tip katalog), görsel %60–66, zorluk dengeli, harf dağılımı dengeli.
  - Klasör: 5/SB.5.1.1/test_setleri/ (sorular.json + SVG). Pilot: 5/SB.5.1.1/test/
- OYSS: 4/30 (set A). Klasör: 5/SB.5.1.1/OYSS/
- Kör çözüm: T01 12/12, T02–T05 52/52. T06–T08 ve sürümü artan T03 S12, T04 S5, T05 S8 henüz kör çözülmedi.
- OYSS KB7 "uygun" işareti Mert'te (otomatik işaretleme engelli).

## Kalan / yarın
1. T08 baskı kontrolü (1 etiket taşması: "Okul basketbol takımı"), T06–T08 kör çözüm, kademe.py durum.
2. Yeni kalıcı kurallara uyum (MERT_KARARLARI.md, CESITLILIK_STANDARDI.md): sette ≥10 farklı mantık, hiçbir mantık %20'yi aşmaz. T02–T08 bunu sağlıyor (her soru ayrı alt tip).
3. SB.5.1.1 OYSS 11 soru daha (hedef 15).
4. 1. dönemin kalan 28 kazanımı: 5. sınıf 9, 6. sınıf 10, 7. sınıf 9 (liste 03_URETIM_DURUMU.md).
5. Görseller: kodla çizilen vektör SVG'ler; sahne gereken sorular için Gemini kuyruğu henüz açılmadı.

## Araçlar
- betikler/havuz_lib.py (çizim + Q + set_yaz + ozet), blok.py, kor_pdf.py, s5_1_1_T0n.py
- Baskı: python3 /mnt/project-files/sayfa_duzeni/kod/a_duzeni.py <set> [--cozumlu] -o out.pdf
- a_duzeni.py'ye eklenenler: set_no, secenek_sutun (geriye uyumlu).

## Güncelleme (11.12, 20:28, Mert): Sosyal hedefi 3.000 soru
- 29 kazanım (5. sınıf 10, 6. sınıf 10, 7. sınıf 9, 1. dönem) → kazanım başına ~80 test + ~23 OYSS (≈103).
- Görsel oranı ≥ %60 → kazanım başına ~62 görselli soru; bir görsel en fazla 2-3 soruda → kazanım başına en az ~22-25 özgün görsel.
- Mevcut: 12-16 görsel/kazanım. Plan: 7. sınıfın ilk turunu (12) bitir, sonra tüm kazanımlara 2. tur ~10 görsel ekle (V13-V24), ardından soru yazımı.
- Önceki 50+15 hedefi geçersiz. SB.5.1.1'in T01-T08 havuzu (101 soru) bu hedefe sayılır, eksik tamamlanır.

## Güncelleme (11.12, 21:20): yeni üretim düzeni ve SB.5.1.2 bitti
- Altyapı (betikler/): uretim.py (Q, OQ, vg, yaz_set, kor_md, baski), vgorsel.py (vektör görsele soruya özel yazı bindirme; çıktı, taban PNG'ye bağlantılı küçük SVG), gorseller/sosyal/bant_cikar.py (her görselin etiket bantları ve boş işaretleri → <KOD>_Vxx.bant.json).
- Set yeri: <sınıf>/<KOD>/test_setleri/<sınıf>_<KOD>_T0n/ ve <sınıf>/<KOD>/OYSS/<sınıf>_<KOD>_On/. Betik: betikler/s<sınıf>_<kod>_T0n.py / _On.py.
- Görsel kullanım kaydı: <sınıf>/<KOD>/gorsel_kullanim.json (bir görsel en çok 3 soruda; yaz_set uyarır).
- Baskı: uretim.baski(set, pdf, cozumlu=...) (SVG'leri geçici PNG'ye çevirip a_duzeni ile basar).
- Kör çözüm: kor_md → /tmp/onizle/<set>/kor.md; ayrı ajan çözer; sonuç <KOD>/denetim/.
- SB.5.1.2: 6 test (80 soru, her sette 13–14 farklı mantık, görselli %61–78) + 3 OYSS (23 madde, her set 100 puan, görselli %62–100). Kör çözüm 80/80 tuttu; işaret edilen 3 test sorusu ve 5 OYSS maddesi düzeltildi. 2. tur görseller V15–V21 eklendi. Örnek PDF'ler: 5/SB.5.1.2/ornek_pdf/.

## Güncelleme (11.12, 21:45): SB.5.1.3 bitti
- 6 test (81 soru: 14+14+14+14+13+13; her sette 13–14 farklı tip, görselli %69–71, harf ve zorluk dengeli) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan, görselli %75–87).
- 2. tur görseller V15–V22 eklendi (8). Görsel kullanımı: hiçbir görsel 3'ten fazla soruda değil (gorsel_kullanim.json).
- Kör çözüm 81/81 tuttu. Düzeltilenler: iftar sofrası etiketleri komşu adlarına çevrildi (tek aile gibi görünüyordu), T05 S3 tek cevaplı hâle getirildi, koli simgeli V06 yerine fidan/mama grafikleri kodla çizildi, hayvan kampanyası afişi kodla yeniden yapıldı, V18'de ekmek tezgâha kondu ve metinler "bakkal" oldu, V22'deki oyuncak top (silah) kaldırıldı, "kış" ifadeleri çıkarıldı, OYSS'deki tekrar eden alt maddeler değiştirildi. Raporlar: 5/SB.5.1.3/denetim/.
- Örnek PDF'ler: 5/SB.5.1.3/ornek_pdf/ (Test03, Test03 çözümlü, OYSS2).

## Güncelleme (11.12, 22:20): SB.5.2.1 bitti
- 6 test (83 soru: 14+14+14+14+14+13; her sette 13–14 farklı tip, görselli %78–100) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan, görselli %85–100).
- 2. tur görseller V15–V31 eklendi (17 harita). Hiçbir görsel 3'ten fazla soruda değil (gorsel_kullanim.json).
- Kör çözüm 83/83 tuttu. Düzeltilenler: T04 S10'da iki savunulabilir şık giderildi, kroki binalarına etiket kondu ve K harfi pusulanın üstüne alındı, "Dağlar/Kızılırmak" yazılarının üstünden geçen oklar için beyaz zemin, T02 S11 "üç seçenek" ifadesi, T01 S4 ve S10 kök ifadeleri, Van haritasına Van Gölü eklendi, OYSS'de Trabzon hata maddesi, yön kodlarında yakın kodlar kabul edildi. Raporlar: 5/SB.5.2.1/denetim/.
- Örnek PDF'ler: 5/SB.5.2.1/ornek_pdf/ (Test04, Test04 çözümlü, OYSS1).

## Güncelleme (11.12, 22:45): SB.5.2.2 bitti
- 6 test (83 soru: 14+14+14+14+14+13; her sette 13–14 farklı tip, görselli %78–100) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- 2. tur görseller V15–V23 eklendi (9 görsel). Hiçbir görsel 3'ten fazla soruda değil.
- Kör çözüm 83/83 tuttu. Düzeltilenler: "ile gelen" → "şehre gelen" (4 yer), T06 S6'da doğru şıkkı ele veren ek farkı, V07 duman bulutu koyulaştırıldı, V15 gemisi denize alındı. OYSS denetiminde: O2 grafik ekseni hizalandı, O1 M4 konuşmaları görsele uyduruldu, O2 M6 kökü netleştirildi, O3 M2/M4/M6 belirsizlikleri giderildi. Raporlar: 5/SB.5.2.2/denetim/.
- Örnek PDF'ler: 5/SB.5.2.2/ornek_pdf/ (Test02, Test02 çözümlü, OYSS1).

## Güncelleme (11.12, 23:40): SB.5.2.3 bitti
- 6 test (84 soru, her set 14; her sette 14 farklı tip, görselli %71–78) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- 2. tur görseller V15–V23 eklendi (9 görsel). Hiçbir görsel 3'ten fazla soruda değil.
- Kör çözüm 84/84 tuttu. Düzeltilenler: fener ve düdük yeniden çizildi, broşür sahnesi yaya geçidinden markete alındı, veli sunumunda veliler sahne önüne alındı, tahliye krokisine K harfi eklendi, tatbikat ve fidan sahnelerinin kökleri görsele uyduruldu. OYSS denetiminden sonra puanlama ölçütleri genişletildi (hazırlık aşaması, 110/112, koridorun iki yanı). Raporlar: 5/SB.5.2.3/denetim/.
- Örnek PDF'ler: 5/SB.5.2.3/ornek_pdf/ (Test03, Test03 çözümlü, OYSS1).

## Güncelleme (11.12, 23:30): SB.5.2.4 bitti
- 6 test (84 soru, her set 14; her sette 14 farklı tip, görselli %64–71) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- 2. tur görseller V15–V20 eklendi (6 görsel). 20 görselin her biri tam 3 soruda.
- Kör çözüm 84/84 tuttu. Düzeltilenler: V06 nüfus çubukları gerçek sıraya uyduruldu (lejant İran, Irak, Yunanistan), "tır" yerine "kamyon", İran "güney ve doğu" komşusu olarak anıldı, uzunluktan tahmin edilen iki şık dengelendi, bir dil hatası düzeltildi. OYSS denetiminde: birbirine cevap sızdıran iki madde değiştirildi, O1 M4 kökü görsele uyduruldu, puanlama ölçütleri genişletildi (İyon Denizi, kart 5, tüm komşular için K18 tablosu). Raporlar: 5/SB.5.2.4/denetim/.
- Örnek PDF'ler: 5/SB.5.2.4/ornek_pdf/ (Test04, Test04 çözümlü, OYSS2 çözümlü).

## Güncelleme (11.12, 23:50): SB.5.3.1 bitti
- 6 test (84 soru, her set 14; her sette 14 farklı tip) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- 2. tur görseller V15–V20 eklendi (6 görsel). 20 görselin her biri tam 3 soruda.
- Kör çözüm 84/84 tuttu. Düzeltilenler: V03 kart başlıkları boşaltıldı, T02 S7/S8 şıkları yeniden düzenlendi, uzunluktan tahmin edilen şıklar dengelendi (T01, T04, T05, T06), V18 kamerası yere indirildi. OYSS denetiminde: O1 M4 kodlama kuralı netleştirildi, O2 M5 davranışlar köke yazıldı, puanlama ölçütleri genişletildi (kilim, tezhip kısmi puan, teknolojik araç). Raporlar: 5/SB.5.3.1/denetim/.
- Örnek PDF'ler: 5/SB.5.3.1/ornek_pdf/ (Test05, Test05 çözümlü, OYSS3 çözümlü).

## Güncelleme (12.12, 00:40): SB.5.3.2 bitti
- 6 test (84 soru, her set 14; her sette 14 farklı tip, görselli %64–71) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- 2. tur görseller V15–V20 eklendi (6 görsel). 20 görselin her biri tam 3 soruda.
- Kör çözüm: iki bağımsız çözücü 84/84 tuttu. Düzeltilenler: T04 S7 tek doğru cevaplı hâle getirildi (barınma), heykelcik "inanç" yorumu kesin bilgi gibi sunulmadı, katman sorularında 5. katmanın boş olduğu yazıldı, mermi ve bardak adları görsele uyduruldu, uzunluktan tahmin edilen şıklar dengelendi. OYSS'de: O1 tablosu başka maddelere cevap sızdırmayacak biçimde değiştirildi, O1 M6c ve O3 M3a haritadan cevaplanabilir yapıldı, O2 grafiğine değer etiketleri, ölçek ve boy tahmini aralıkları genişletildi. Raporlar: 5/SB.5.3.2/denetim/.
- Depolama 9,7 GB'a ulaştığı için bu kazanımda örnek PDF üretilmedi. Yer açılınca: V15 ineği, V11 mermisi, V03 malası düzeltilecek ve örnek PDF basılacak.

## Güncelleme (12.12, 01:40): SB.5.3.3 bitti
- 6 test (84 soru, her set 14; her sette 14 farklı tip, görselli %64) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan).
- Depolama dolu olduğu için yeni görsel çizilmedi; mevcut 16 görselin her biri tam 3 soruda, eksik görsel oranı kodla çizilen tablo, grafik, kart ve şemalarla tamamlandı.
- Kör çözüm: iki bağımsız çözücü 84/84 ve 83/84 tuttu (T05 S3'teki Venn sorusu iki yorumlu bulundu, kök netleştirildi). Düzeltilenler: olumsuz soruların cevabı her sette D olmasın diye üç sette yer değiştirildi, İyon sorularında modern küre/pergel görselinin "simge" olduğu belirtildi, zaman okundaki eserlerin kronolojik olmadığı yazıldı, Aslanlı Kapı görselinin canlandırma olduğu belirtildi, kökte cevap veren iki ipucu kaldırıldı. OYSS'de: O1 kartlarındaki ve O2 mektubundaki cevap sızıntıları giderildi, O2 mektubunun yönü düzeltildi, O3 kodlama kuralı netleştirildi, puanlama ölçütleri genişletildi. Raporlar: 5/SB.5.3.3/denetim/.
- Yer açılınca yapılacak görsel düzeltmeleri: V04 Aslanlı Kapı'ya belirgin aslan heykelleri, V12 kanalın dağdan tarlaya bağlanması, V13 modern küre/pergel yerine antik araçlar, V06'ya Van Gölü.

## Güncelleme (12.12, 02:30): SB.5.1.1 tamamlandı
- Testler: eski biçimdeki 8 set (test + T02–T08) toplam 101 soru. T06–T08 ilk kez kör çözümden geçti: iki bağımsız çözücü 37/37 tuttu. Düzeltilenler: T06 S10 kökteki sıralama sızıntısı kaldırıldı (sıra artık kuraldan çıkarılıyor), T06 S13 bölme işlemi yerine rol dağılımı problem durumu oldu, T07 S02 kartta torunların adı yazıldı, T07 S10 Bora satırı netleştirildi, T07 S12 kökteki cevap kaldırıldı ve antrenör etiketi düzeltildi, T08 S07 görsel ve doğru şık "gün içinde" yerine gruplara göre uyumlu hâle getirildi.
- OYSS: yeni biçimde 3 set yazıldı (5/SB.5.1.1/OYSS/5_SB.5.1.1_O1–O3; 8+8+7 = 23 madde, her set 100 puan, görselli %75–100). Kütüphanedeki V01–V16'dan 15'i kullanıldı (V14 iki kez), eksikler kodla çizilen tablo, grafik ve duyurularla tamamlandı. Eski 4 maddelik OYSS dosyaları silinmedi.
- OYSS denetiminde düzeltilenler: O1 M2 ve M4'te başka maddelerden cevap sızıntıları kaldırıldı, O2 ve O3'te cevabı veren ipuçları zayıflatıldı, O3 M3'te belirsiz görsel nesneleri köke yazıldı, O3 M5 rol kavramına bağlandı, puanlama ölçütleri genişletildi. Raporlar: 5/SB.5.1.1/denetim/.
- Yeni PNG ve PDF üretilmedi (depolama durdurması).

## Güncelleme (12.12): SB.6.1.1 bitti (6. sınıfın ilk kazanımı)
- 6 test (84 soru, her set 14; her sette 14 farklı tip, görselli %64–71) + 3 OYSS (8+8+7 = 23 madde, her set 100 puan, görselli %62–85). Klasör: 6/SB.6.1.1/.
- Depolama durdurması nedeniyle yeni PNG çizilmedi; kütüphanedeki 12 görselin her biri tam 3 kez kullanıldı, kalanı kodla çizilen tablo, grafik, akış, kart ve konuşma balonlarıyla tamamlandı.
- Kör çözüm: iki bağımsız çözücü 84/84 tuttu. Düzeltilenler: T01 S07 iki cevaplı olmaktan çıkarıldı, konuşma balonlarındaki küçük ve bölünen yazılar iki kısa satıra indirildi, "öğrencilik" evresi "okul çağı" oldu, T03 S03 eleme ile bulunan öğretmen yerine görselde belirgin çiftçi soruldu, "evlatlık" yerine "evlat olmak" yazıldı, kökte cevabı veren iki ipucu kaldırıldı. OYSS denetiminde: O2 M2'deki kavram hatası (torun rolü) giderildi, maddeler arası üç sızıntı kapatıldı, puanlama ölçütleri netleştirildi. Raporlar: 6/SB.6.1.1/denetim/.
- Yer açılınca yapılacak görsel düzeltmeleri: V12 futbol panosuna takım ögesi, V03 kaptan bandının belirginleştirilmesi.

## SB.6.1.2 — TAMAM
- T01–T06 (84 soru) + O1–O3 (8+8+7 madde, her set 100 puan). 12 kütüphane görselinin her biri tam 3 kez kullanıldı.
- Kör çözüm: iki çözücü 84/84. Bulgulara göre düzeltildi: T01 ve T06 anahtarı karıştırıldı (yeni: T01 CADBDACBDBCADB, T02 BACDBCBACBADCA, T06 DBACADCBBDACCA); V07/V12/V05 kök-görsel uyumsuzlukları kökte düzeltildi; sızıntılar (T01 S12 imece, T03 S05, T04 S06, T05 S10) giderildi; "olmasaydı" maddelerinde çeldiriciler güçlendirildi; V08 anahtarına "yarım simge = 5" eklendi.
- OYSS denetimi bulguları uygulandı (puan dağılımları, O1 M4 "Neden?" → "Ne zaman?", O2 M1 belirsiz örnekler, O2 M3 haber afişe uyarlandı, O3 M2 sızıntı).
- Raporlar: 6/SB.6.1.2/denetim/ (kor_612_a/b.txt, kor_612_oyss.txt).
- Yer açılınca yeniden çizilecek: V05 (aile koltukta oturarak, ekranda TÜRKİYE/bayrak, forma-atkı), V04 (herkes tek sofranın çevresinde oturur, ikinci meslek ipucu), V07 (öğrenciler el ele oynarken, dede çalarken), V12 panel 2 düğün kalabalığı / panel 3 asker.

## SB.6.1.3 — TAMAM
- T01–T06 (84 soru) + O1–O3 (8+8+7 madde, her set 100 puan). 12 kütüphane görselinin her biri tam 3 kez kullanıldı.
- Kör çözüm: iki çözücü 84/84 (anahtarlar: T01 BDACBACADCBACD, T02 CADBCDBADCBDAC, T03 DBCABDDACBADCA, T04 CBDABCBABDCADA, T05 ADBCDACBCADBDA, T06 BDCADABCADBACD).
- Düzeltmeler: V06 çubuklarına değer ve eksen sayıları kodla eklendi (v06()); T01 S1 seçenekleri betimlemeye çevrildi; Q11'lerde kısmen doğru çeldiriciler; uzun doğru şıklar dengelendi; "münazara" → "müzakere"; V07 simgeleri kökte açıklandı; kroki soruları yön/komşuluk netleştirildi.
- OYSS denetim bulguları uygulandı (O1 M5 sızıntı, O2 M2 kroki açıklaması, O3 M4 öneri adı, puan dağılımları).
- Raporlar: 6/SB.6.1.3/denetim/ (kor_613_a/b.txt, kor_613_oyss.txt).
- Yer açılınca yeniden çizilecek: V01 2 numaralı işaret kamyonun üstüne; V06 park eksikliği simgesi (orman yerine oyun parkı); V05 baş kısmındaki çöp torbası simgesi kaldırılsın, yazılabilir kutu; V02 gürültü çizgileri araçların yanına; V03 "Önce" panelinde tanınır çöp torbaları; V04 balon kuyrukları kişilere; V11 yapı etiketleri.

## SB.6.2.1 Konum özellikleri — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan). Anahtarlar: T01 BCADCBCADBDACA · T02 DACBADCBACDBCA · T03 CDABCABDBCADAC · T04 ADCBDABACBDCAB · T05 BCDACDCADBACBD · T06 CABDACBADBCDAB.
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: kıta ve sınır grafikleri yatay çubuk grafiğe çevrildi (s6_2_1_ortak.yatay_grafik), V10 adları beyaz etiketle başların üstüne alındı (v10_adlar), V11 boş halkalar numaralandı + lejant, boğaz cümleleri Marmara/Ege ile düzeltildi, zayıf çeldiriciler güçlendirildi, sınır değerleri güncellendi (Suriye 910, Gürcistan 275, Bulgaristan 270, Azerbaycan 18).
- OYSS denetimi (47 not) uygulandı: puan dağılımları, sızıntılar, Arktik satırı, 44°–45° kabulü, ölçütler.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V02 en batı işareti Gökçeada'ya taşınmalı ve 45° D meridyeni eklenmeli; V07 Asya kartında Trakya Avrupa kartına alınmalı; V03 üst ok meridyenin ortasını göstermeli; V10 ad bantları (0–3) görsel dışında; V08 eksen birimi.
- Raporlar: 6/SB.6.2.1/denetim/ (kor_621_a, kor_621_b, kor_621_oyss).

## SB.6.2.2 Doğal ve beşerî çevre ilişkisi — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan). Anahtarlar: T01 CADDCCBADBBAAB · T02 DDBDABCCBCCAAD · T03 DBCADBDACACDBC · T04 CCDACCBADDBBDA · T05 DBDBACADACCBDC · T06 CBADBACCBDADCD (s6_2_2_ortak.oto_anahtar ile üretildi).
- Kör çözüm: iki çözücü de 84/84 (B'nin T04 S5'teki farkı dikkat hatası; soru tek cevaplı). Düzeltmeler: altı setin S11 çeldiricileri kısmen doğru seçeneklerle güçlendirildi, V06 sütunlarına mm değerleri, V11 lejantına Şehir/Köy yazıları eklendi, T04 S4 kökü görsele uyduruldu, T06 S5 yeniden yazıldı, T03 S14 boş dalı değiştirildi.
- OYSS denetimi (28 not) uygulandı: O1 M8 puan dağılımı, sızıntılar, kabul edilecek alternatifler, O3 M1b yeni ortam (sıcak su), O3 M3 tek-neden yanılgısı.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V04 kıyı panelinde gemi kumsalda duruyor (limana/denize alınmalı); V07 3. satır kayalık falez yerine koy/liman; V10 göl akarsu yatağında, barajın arkasında oluşmalı ve "önce" görselinde su altında kalacak tarla/ağaç olmalı; V12 yayla yüksek otlak, karlı zirveler, geleneksel çadır/yayla evi olmalı; V02 il bazlı boyama güneydoğuyu alçak, Doğu Karadeniz kıyısını orta gösteriyor.
- Raporlar: 6/SB.6.2.2/denetim/ (kor_622_a, kor_622_b, kor_622_oyss).

## SB.6.2.3 Türk dünyasıyla kültürel iş birlikleri — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan). Anahtarlar: T01 AACBCDBBABDCDA · T02 CCDDACDABABBCD · T03 CDDABABAACDBCB · T04 BDDBDBCCACAADC · T05 ABDDCBDACAABBC · T06 ABDABACBDDCBCA (s6_2_3_ortak.anahtar_s: sayısal seçenekler küçükten büyüğe dizilir, harfi sabitlenir, sonra oto_anahtar).
- Kör çözüm: iki çözücü de 84/84 (düzeltmelerden önceki anahtarla). Düzeltmeler: S10 (varsayım) ve S11 (uzun şıklı) çeldiricileri yarı doğru/kavram yanılgısı seçenekleriyle yeniden yazıldı; sayısal şıklar sıralandı; V01/V08 haritalarında sınırda duran Özbekistan ve Kırgızistan işaretlerine ülke içine gösterge çizgisi eklendi (vgorsel.vg isaret_ok parametresi); Nahçıvan kökte belirtildi; V06 notu "Her simge 10, yarım simge 5" olarak tek yerde; otağ "hükümdar çadırı" olarak düzeltildi; keçe "yapılır"; UNESCO listesi adı "İnsanlığın Somut Olmayan Kültürel Mirası Temsilî Listesi"; T05 S6 alan adları ayrıştırıldı; T06 S13 değer etiketleri.
- OYSS denetimi (30 not) uygulandı: aynı setteki sızıntılar (TRT Avaz yılı, TÜRKSOY tanımı) kaldırıldı, O1 M7 kodlama satırları tek cevaplı yapıldı, Büyük Öğrenci Projesi geçmiş zamanla/Türkiye Bursları olarak yazıldı, alternatif cevaplar (Nur-Sultan, TRT Avrasya, modele uygun akış) kabul edildi, puan dağılımları basamaklandırıldı, O2 M8 model cümle düzeltildi.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V05 toplantı oturma odasında, bir kişi laboratuvar önlüğüyle, 6 bayrağa 5 kişi (toplantı salonu, oturan temsilciler, bayrak sayısı kadar kişi olmalı); V01/V08/V02 Orta Asya ülkeleri renkli ve işaretler ülke ortasında olmalı (V02'de ülkeler renksiz), Nahçıvan belirgin; V07 son simge radyo, TV ya da radyo-TV olmalı; V11 otağ sirk çadırına benziyor (keçe dokulu geleneksel otağ); V09 kütüphanede not kâğıdı/kaynak sayfası eklenebilir.
- Raporlar: 6/SB.6.2.3/denetim/ (kor_623_a, kor_623_b, kor_623_oyss).

## SB.6.3.1 Türkistan'da kurulan ilk Türk devletlerinin katkıları — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan). Anahtarlar: T01 ABCADDCDBABCDC · T02 ABADCBDACBDDCC · T03 CBDAADBDBCBACA · T04 DDAADCACBABBCB · T05 DBADCDDBCABACC · T06 DACBCDCDDBACBA (anahtar_s).
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: V12/V02 köklerinden "bozkır" kaldırıldı (görsel buğday tarlası); çeldiriciler yumuşatıldı/güçlendirildi; T02 S4 kuruluş sırası numaralandı; T03 S2 bir sonraki koyun yılı 2027; T03 S14 hata Kuruluş 552; T05 S12 alfabe seçenekleri; T06 S8 "tarımla"; T06 S14 Avar/Hazar/Karahanlı çeldiricileri.
- OYSS denetimi (22 not) uygulandı: O1 M3 hatalı tablo sızıntısız yapıldı (Asya Hun MS 220, Uygur–Orhun Yazıtları), O1 M6 2. seçenek onlu ordu sistemi, O1 M7 "ilk kez kurulması"; O2 M1b kaynağa dayalı soruya çevrildi, O2 M2 kaynak sırası karıştırıldı ve "yazıt" ipucu kaldırıldı, O2 M6 kaynak türü sorusu ve geniş anahtar, O2 M8 ikinci hata Uygur yerleşik hayatı; O3 M3b/M4b aritmetik yerine kaynak güvenilirliği, O3 M5 puanı yeniden dağıtıldı, O3 M6 a (12) + b (6) olarak bölündü, MÖ 209 Kara Kuvvetleri eklendi; O3_02 boş akış kutuları noktalı satırlarla yükseltildi.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V03 ve V09/V12 otağı sirk çadırı gibi ve tepesinde hilal var (İslam öncesine uymaz; keçe kaplı kubbeli otağ olmalı); V03 kişiler modern kıyafetli ve sırada (kaftan/börk, daire düzeni, ortada hükümdar); V12 modern kamp çadırı ve V02/V12 buğday tarlası arka planı (bozkır olmalı); Uygur evi boş kutu gibi; V02 yazıtta insan figürleri ve tekrar eden işaretler; V04 alttaki boş kutu kullanılmıyor; V07 kalıp ile baskı aynı (kalıpta yazı ters olmalı); V09 sütun simgelerinin altına alan adları yazılmalı.
- Raporlar: 6/SB.6.3.1/denetim/ (kor_631_a, kor_631_b, kor_631_oyss).

## SB.6.3.2 İslam medeniyetinin ortak mirasa katkıları — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan). Anahtarlar: T01 CACADDCDABBCDB · T02 ABCBABDDADCBCA · T03 CDDBCABDBADCAC · T04 CCBBADACDABBAD · T05 ACBCDADABADCBB · T06 DADABBCDCCDBCA (anahtar_s).
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: Toledo çevirileri "Endülüs'te" yerine "İspanya'da (Tuleytula)"; kâğıdın Çin kökeni eklendi; tezhip tanımı; T02 S7 I. öncül aktarım gösterecek biçimde; aynı test içindeki sızıntılar giderildi (T01 S5 Harezmi → Ömer Hayyam, T02 S3/S8, T03 S14, T04 S6/S9/S14, T05 S12 → minyatür, S14 → kitap hazırlama, T06 S12 → hat, S14 → ilaç hazırlama); S11 uzun şıklı sorularda çeldiricilerden biri ölçülü/yarı doğru yapıldı; S10 aşırı genellemeler azaltıldı; usturlap ve raf görsellerinde boş işaretler numaralandı; V08 grafiğine başlık ve eksen adı eklendi (v08()); V04 ad etiketleri görsel içine alındı; V11 kutularına yazı yerleştiren v11() yardımcısı.
- OYSS denetimi (31 not) uygulandı: O1 M8 sergi listesi sızıntısız ve üçüncü kural işlevli (Kurtuba Ulu Camii, Zehravi, Harezmi), O1 M4 model rasathaneye çevrildi, O1 M1 simgenin kendisi puan almaz, O1 M2 kadı sorusuna çevrildi; O2 M2 kart adları eklendi ve puanlar tam sayı, O2 M4 numara listesi kaldırıldı, O2 M6 alan sütunu öğrenciye bırakıldı, O2 M8 farklı vakıf kurumları; O3 M2 alan + eser örneği, O3 M3 dönem dışı kartlar (ebru, kum saati, parşömen) devre dışı, O3 M5 geniş anahtar, O3 M6 a/b bölündü, O3 M7b bileşene bağlandı.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): alan simgesi ve V05 kart 1 klasik Osmanlı selatin camisi (Kubbetü's-Sahra, Kurtuba Ulu Camii ya da Selçuklu tek minareli cami olmalı); V03/V07 çini tabak İznik lale-karanfil üslubu (Selçuklu/Abbasi lüster olmalı); V03 ebru (XV-XVI. yy), kum saati ve parşömen kartları dönem dışı (hat levhası, usturlap, mühürlü kadı belgesi olmalı); V05 şadırvan Osmanlı tipi; V05 kart 3 medrese çok sade (avlulu, revaklı medrese); "hat çerçevesi" simgesinde yazı yok (Kûfi/sülüs yazı eklenmeli); V01 Şam işareti kıyıda, Kahire Nil üzerinde değil, Buhara–Semerkant işaretleri üst üste; V12 Palermo işareti Sicilya'ya tam oturmuyor, Arap Denizi'ndeki parşömen simgesi işlevsiz; V10 şifalı otlar yeşil oval (yapraklı demet olmalı); V09 belgede mühür görünmüyor; V07 kitap kapalı (açık el yazması, hat ve tezhip görünmeli), ortam ev odası gibi; V06 kervansaray önünde kervan/yol yok.
- Raporlar: 6/SB.6.3.2/denetim/ (kor_632_a, kor_632_b, kor_632_oyss).

## SB.6.3.3 İslamiyet'in kabulüyle Türklerde sosyal ve kültürel değişim — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan; görselli %75/%75/%85). Anahtarlar: T01 AACDDBCCDBABBA · T02 ABBAADDCCABCBD · T03 CABDDAADBCBCBA · T04 CCADDBBCAADBBA · T05 BABDCACDADCBCD · T06 DCCADADBCBDACB (anahtar_s, Tip1 harfleri C/D/A/B/C/D).
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: Divanü Lügati't-Türk artık hiçbir yerde "Türkçe eser" denmiyor ("Türk dili ve kültürüyle ilgili eser"; T06 S5 tablosunda "Türkçe-Arapça (sözlük)"); T02 S6 sızıntısı (S10/S11 köklerinden yazar adı çıkarıldı); T04 S5 tablosunda mezar satırı takvim satırıyla değişti, S4 kökü sızdırmıyor, S3 kartlarına "Kök Türk harfli / Arap harfli" eklendi; T01 S1 kökü S14'ü sızdırmıyor, S12 "(hikmetlerinin)" silindi; T03 S6 şehirler Nişabur/Merv/Rey/İsfahan, S10 dil düzeltmesi; T05 S3 zaman şeridi simgelerle uyumlu (751 Talas, 1069 Kutadgu Bilig, 1088 İsfahan Ulu Camii kubbesi, 1114 Ribat-ı Şerif) ve DLT'yi yerleştirme sorusu; T06 S1 seçenekleri Kervansaray/Cami/Medrese/Kümbet, S4 "müzede" yerine "sınıfta, kopyası"; S14 akış çeldiricileri güçlendirildi (T01, T02, T04).
- OYSS denetimi uygulandı: O1 M1b Gazne ipucu verildi, M2 yorumların tam metni kökte, M3 yıl hatası yorumu da kabul, M4 resim adları; O2 M5 satır puanı tam sayı; O3 M1a yazarlar yerine eser dili (M5 tablosuyla sızıntı giderildi, M5'te DLT satırı yerine Siyasetname), M2 görseldeki iki kutuya göre (6+8), M4 Selin'in yorumu sivri çatıya dayandı, M7 modeli darüşşifa (M3b ile sızıntı giderildi).
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V05 "sonra" panelinde modern apartmanlar ve Osmanlı camisi, "önce" panelinde buğday tarlası (bozkır olmalı); V02/V05/V10 otağı sirk çadırı görünümlü ve tepesinde hilal (İslam öncesi otağda hilal olmamalı); V02 çadırı modern kamp çadırı; V10/V06 kümbet dikdörtgen ahşap kulübe gibi (sekizgen taş gövdeli, konik külahlı olmalı); cami simgesi her yerde klasik Osmanlı selatin camisi; V06 çini İznik üslubu; V06/V12 sikkelerde Arap harfi yok; V08 "hat" çerçevesinde yazı yok; V04 Talas kalesinde günümüz Türk bayrağına benzeyen bayrak; V09 kervansaray simgesi 2 numaralı işaretin üstüne biniyor; V03 kitap kapaklarında boş beyaz daireler.
- Raporlar: 6/SB.6.3.3/denetim/ (kor_633_a, kor_633_b, kor_633_oyss).

## SB.6.3.4 Anadolu'nun Türkleşmesi ve İslamlaşması (XI-XIII. yy) — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan; görselli %75/%75/%85). Anahtarlar: T01 ADBDCABACDDCBC · T02 CADCACDADBCBBD · T03 ADCDCBABBABDCA · T04 BDADCACCDDCBBA · T05 DBACAABDBCDBCA · T06 BDBCAADBACDBCA (anahtar_s, Tip1 harfleri B/D/A/C/B/D).
- Ortak: s6_3_4_ortak.py (v05_bos, v12 tablo hücreleri, v03 zaman şeridi). Harita adları için isaret yerine etiketle kullanıldı (isaret içindeki yazı okunmuyor); V01'de 1-3 numaraları kılıçların altına etiket olarak kondu.
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: T01 S5 tablosunda Kösedağ satırı Dandanakan (sızıntı), S10 kökü S7'yi doğrulamıyor; T02 S5 başlıkları "Alparslan / II. Kılıç Arslan / I. Alaaddin Keykubat", S10'dan Alparslan adı çıkarıldı; T04 S4 seçenekleri sayı (sıralı); T05 S3 tarihler kökten çıkarıldı, S5 Malazgirt maddesi "Bizans ordusu yenildi", S13 eksen "Ziyaret sayısı"; T06 S9 yanılgı "Malazgirt'te Haçlılarla savaşıldı" olarak değişti (S1 sızıntısı), S12 "Horasan'dan" yerine "Türkistan ve İran'dan"; Kösedağ etiketleri işarete yaklaştırıldı.
- OYSS denetimi uygulandı: O1 M7 kartlarından ve M5 metninden yıllar çıkarıldı (M2 sızıntısı), M6 anahtarı "XI. yy başından akınlar, 1071'den sonra kalıcı yerleşme" olarak düzeltildi, M8 tür puanı netleşti; O2 M4 "?" etiketi işarete taşındı, M8c kökü düzeltildi; O3 M1 kökünden şehir adları çıkarıldı (İznik 1 puan), M4 simge cümlesi ve "Moğol egemenliğine girdi" çıkarıldı, M7 "kim tarafından" olarak düzeltildi.
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V01/V03/V10/V12 kale simgesinde günümüz Türk bayrağına benzeyen bayrak; V05 cami Osmanlı selatin tipi; V06 limanlarda modern konteyner gemileri (kadırga olmalı); V07 ve V08 otağ sirk çadırı görünümlü, tepede hilal; V08 sikke simgesi sikkeye benzemiyor; V09 ve V11 okları Hazar Denizi'nin üstünden geçiyor; V10 İznik kalesi İzmit Körfezi'nin kuzeyinde (İstanbul-Kocaeli üstünde), mor nokta açıklamasız; V01 sayılar kılıç simgelerinin içine yazılıyor (etiket kodla çözüldü); V03 Miryokefalon dairesi farklı renkte (sıralama sorularında ipucu verebilir); V09 Horasan işareti açıklamasız.
- Raporlar: 6/SB.6.3.4/denetim/ (kor_634_a, kor_634_b, kor_634_oyss).

## SB.7.1.1 Gruplarda ve sosyal hayatta etkili iletişim — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 madde, her biri 100 puan; görselli %75/%75/%85). Anahtarlar: T01 AACCDBCDDCDBBA · T02 ACDDAABBABDCCB · T03 BCAACBDADBCDDC · T04 DDCADBACCDCBBA · T05 CBDCACCABADDBD · T06 DABBDCBDACABCA (anahtar_s, Tip1 harfleri C/B/D/A/C/B).
- Ortak: s7_1_1_ortak.py (v02/v04/v07/v08/v09/v10/v11/v12 balon ve ad etiketi yardımcıları; ad etiketleri etiketle ile).
- Kör çözüm: iki çözücü de anahtarla örtüştü (biri T02'de iki harfi kaydırarak yazdı, diğeri T05 S2'de Zeynep'i seçti; Zeynep balonu "Kütüphaneden kitap bulalım." yapılarak belirsizlik giderildi). Düzeltmeler: T01 S3 tek yönlü tanımı "aynı araçla göndericiye cevap veremez" (mektup çift cevap riski); T01 S5 2. satır "pencereden dışarıyı izlemek" (S1 sızıntısı); V01 kökleri telefonu elde göstermiyor; T05 S1 mesaj davet cümlesi; T06 S1 "dinlemediği izlenimi veren iki öğrenci" (Emre görseli suçlayıcı görünmüyor); T02 S4 dil düzeltmesi; S11 uzun şıklı sorularda her testte bir çeldirici ölçülü ama metne dayanmayan biçime çevrildi; akış kutularında taşan metinler kısaltıldı.
- OYSS denetimi uygulandı: O1 M1 kökü cevabı vermiyor, M7b Kart 3'e çevrildi (Kart 2 sızıntısı) ve kısmi puan; O2 M1b, M6, M8 anahtarları genişletildi; O3 M2a Can'ın iki ipucuna çevrildi (Emre belirsizliği), M4 yanlış seçim cezası ve tek itiraz yeterli, M5 "belirsiz" kabul, M6b kısmi puan, M7 Kaan'ın yorumu örnek içermiyor (sızıntı).
- Görsel kullanımı: 12 görselin hepsi 3 kez.
- Yeniden çizim listesi (yer açılınca): V01 2. panelde telefon havada, Ali'nin elinde değil ve telefona bakmıyor; V05 Emre gülümseyerek yukarı işaret ediyor (kaşları çatık, karşısındakini işaret eden duruş olmalı); V07 Ali ve Can yaya geçidinde, kamyon yaklaşırken yolda duruyor (kaldırımda olmalı), balon kuyruğu iki kişinin arasında; V09 öğrenciler sıra hâlinde ayakta, toplantı havası yok (masa etrafında oturan, el kaldıran öğrenci olmalı); V06 sütun altındaki boş daireler ve eksen adı yok; V08 Emre gülümsüyor (öfkeli olmalı).
- Raporlar: 7/SB.7.1.1/denetim/ (kor_711_a, kor_711_b, kor_711_oyss).

## SB.7.1.2 Özel gereksinimli bireyler için fırsat eşitliği — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 = 23 madde, her biri 100 puan; görsel oranı %75/%75/%85). Toplam 107 madde.
- Anahtarlar: T01 DAADCDCBBABABC · T02 CABCDBBACCDADD · T03 ADBBCADCCDABCD · T04 DBCDBDACBACDAC · T05 AACCDBCAABDBBD · T06 AACDCCBDCDABBD
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: T04 S3 sızıntı, T04 S12/S14, T02 S4, T03 S4, T03 S3 ve T05 S4 yarım simge bilgisi, T05 S3, T06 S9.
- OYSS denetimi: 15 bulgu (3 kritik) uygulandı. O1 S1 "İKİ düzenleme", O1 S2 kökte "kaldırım" kaldırıldı ve 3 numara açıklandı, O1 S3 5. satır "uygun tuvalet ve kapılar", O1 S4 adımlar karışık verildi, O2 S1a kök/rubrik netleşti, O2 S5b-c ve S6b rubrikleri, O3 S1 a/b/c'ye bölündü, O3 S2 boyama + öneri, O3 S4 anahtar "yarım simge 1" ve puanlar 4/2/8, O3 S5 ve S7 rubrik notları.
- Yeniden çizim listesi (PNG yazımı açılınca): V02 sarı hissedilebilir yüzey ve çöp kutusu yolda/yaya geçidinde, kaldırıma alınmalı; V01 "Sonra" panelinde sarı şerit küçük ve kesik; V04 rampa kapıdan ayrık, tekerlekli sandalye yolda; V10 direk ve sarı yüzey asfaltta; V09 rampa kapısız duvara çıkıyor; V05 fazladan boş hücreler.
- Raporlar: 7/SB.7.1.2/denetim/ (kor_712_a.txt, kor_712_b.txt, kor_712_oyss.txt)

## SB.7.1.3 Millî meseleler karşısında Türk toplumunun tutum ve davranışları — TAMAM
- 6 test (84 soru) + 3 OYSS (8+8+7 = 23 madde, her biri 100 puan; görsel oranı %87/%75/%85). Toplam 107 madde.
- Anahtarlar: T01 CABADADBACBBDC · T02 BBCADAADABDBCC · T03 DCDBBACBACBADA · T04 ACCADDBCCADBBD · T05 CABABDDCDDCCAB · T06 BAACCDADBABDCB
- Kör çözüm: iki çözücü de 84/84. Düzeltmeler: T01 S8 D şıkkı (S2 sızıntısı), T02 S8 B şıkkı ve S14 akışı (S9 sızıntısı), T03 S5 tablosundan Tayyare 1925 çıkarıldı (S8 sızıntısı), T04 S7 öncülleri (S3 sızıntısı), T05 S6 "salgın döneminde", T05 S13 kan bağışı sütunu → afiş, T03 S3 ve T05 S4 kökleri "kütükleri kalan alan", T06 S4 boş kutuya "Fidan dikimi".
- OYSS denetimi: 3 kritik (O1 S8 olay listesi S1'i veriyordu → yeni olaylar; O2 S1 harita alt yazısı kaldırıldı; O2 S5 Kıbrıs satırı → Marmara 2009 hatası) + 9 orta bulgu uygulandı.
- Yeniden çizim listesi (PNG yazımı açılınca): V02 modern yolcu uçağı → dönemine uygun askerî uçak; V06 1974 simgesi konteyner gemisi → çıkarma/savaş gemisi; V11 orman yanmış görünmüyor (yalnız koyu kütükler); V01/V03 alt bantları tuval dışında (etiketle ile çözüldü).
- Raporlar: 7/SB.7.1.3/denetim/ (kor_713_a.txt, kor_713_b.txt, kor_713_oyss.txt)

## SB.7.2.1 Küreselleşmenin insan ve toplum hayatına etkisi — TAMAM
- Testler T01–T06 (84 soru), iki kör çözücü 84/84. Anahtarlar: T01 ADDCCBDBADCBCA · T02 DDCCDBABACAABB · T03 ABDADBCCABDBCA · T04 CCDDCBBDABDAAC · T05 CBABDCDADBACBA · T06 DDBBCCADACCDBA
- Kör çözüm sonrası düzeltmeler: T03 S3 sızıntı, T03 S1/T04 S4 uydu kökleri, T03 S12, T01 S1/T04 S1 harita notu, T01 S2/T05 S1, T04 S6, T04 S13, T05 S13, T02 S3/T06 S2 yiyecek adları.
- OYSS O1 (8 madde, %87), O2 (8, %87), O3 (7, %85); her biri 100 puan. Denetim: 0 kritik, 8 orta, 9 küçük; hepsi uygulandı (O1 S4 modeli e-kitaba taşındı, O2 S5 tablosu ve S8 Cümle 2 değişti, O2 S1 bant/kök, O2 S4 yalnız 1-2 kart, O3 S3 harfli örnekler, rubrik kabulleri).
- Yeniden çizim listesi: V01 deniz yolları karadan geçiyor · V02 birleşme noktası "1" belirsiz · V08 sinyal yönü belirsiz · V07 yiyecek sınıflaması zayıf (dondurma, ekmek, sebze tabağı) · V06 kamyon limanda değil kumsalda · V05 grafiğe başlık/eksen etiketi.
- Raporlar: 7/SB.7.2.1/denetim/ (kor_721_a, kor_721_b, kor_721_oyss).

## SB.7.2.2 Bölgesel ve küresel sorunların çözümünde ülkemizin rolü — TAMAM
- Testler T01–T06 (84 soru), iki kör çözücü 84/84. Anahtarlar: T01 ADDBCCDACBABCD · T02 ACCABBADBDCCDD · T03 CCADBBCDBACDAD · T04 CAACAABDCDBBDB · T05 BDDCAADACBDBCC · T06 ACCDBDABCBAABD
- Kör çözüm sonrası düzeltmeler: T01 S8 çift olumsuzluk, T02 S12 sızıntı (kavram "iş birliği" yapıldı), T05 S11 tahıl belgeleri ifadesi, T06 S6 kök sadeleştirildi.
- OYSS O1 (8 madde, %87), O2 (8, %87), O3 (7, %85); her biri 100 puan. Denetim: 0 kritik, 8 orta, 11 küçük; metin ve rubrik düzeltmeleri uygulandı (O1 S2 savaş bağlamı, O1 S4 örnek 3, O1 S7 sızıntı, O2 S1 sel kartı, O2 S7c kış bağlamı, O3 S1 puan 9+5, O3 S4 beş aşama, O3 S7b sızıntı).
- Yeniden çizim listesi: V01 1 numaralı ok Etiyopya'da bitiyor, 2 numaralı ok Afganistan-Pakistan sınırında · V05 oturma odası, laboratuvar önlüklü kişi (toplantı salonu ve takım elbise olmalı) · V08 bina TBMM'ye benziyor, arkada cami (modern uluslararası bina olmalı) · V07 kuyu çizimi çok basit · V06 grafikte başlık ve tür etiketi yok · V04 hasar az görünüyor · V12 4. kutu kuraklık bağlamı için su kuyusu olabilir.
- Raporlar: 7/SB.7.2.2/denetim/ (kor_722_a, kor_722_b, kor_722_oyss).

## SB.7.3.1 Osmanlı Devleti'nin cihan devleti hâline gelmesini sağlayan politikalar — TAMAM
- Testler T01–T06 (84 soru), iki kör çözücü 84/84. Anahtarlar: T01 CDCADBDACBADBC · T02 CBDCBCACDAABDD · T03 DCAADBCDBACDBC · T04 ACDACCBDADDBCB · T05 BADBDCDCDABCCA · T06 CADCBBADAABCBD
- Kör çözüm sonrası düzeltmeler: T01/T02/T04 S12 kavram sızıntıları (fetih, donanma, tersane yapıldı), T03 S5 Mohaç ifadesi, T06 S13 dönem adları yüzyıla çevrildi, T02 S3 / T06 S2 çarşı kökü ("günümüze ulaşmış kervansaray").
- OYSS O1 (8 madde, %87), O2 (8, %87), O3 (7, %85); her biri 100 puan. Denetim: 3 kritik, 8 orta, 10 küçük; kritikler giderildi (O1 S5 üçüncü hata görünümü, O2 S2 çarşı kökü, O3 S7b sızıntı), ortaların metin kısmı uygulandı.
- Yeniden çizim listesi: V01 Girit 2. dönemde, Doğu Anadolu ve Rodos 1. dönemde boyalı (kronoloji) · V02 Bizans surlarında ay-yıldızlı bayrak · V04 sipahi tüfekli 20. yy piyadesi gibi, köylü modern giyimli (atlı sipahi olmalı) · V06 İpek yolu Hazar Denizi üzerinden geçiyor · V07 modern sokak, trafik lambası (tarihî çarşı olmalı) · V09/V11 kale simgesinde modern bayrak · V11 sikke para olarak zor tanınıyor.
- Raporlar: 7/SB.7.3.1/denetim/ (kor_731_a, kor_731_b, kor_731_oyss).

## SB.7.3.2 Değişen dünya dengeleri ve Osmanlı yenilikleri — TAMAM
- Test: T01–T06 (84 soru, tohum 3751–3756). İki kör çözücü 84/84 (bir çözücünün T06-S6'daki işareti dikkatsizlik; gerekçesi doğru şıkkı gösteriyor).
- Düzeltmeden sonraki anahtarlar: T01 CBACCADBDDACBD · T02 ABDCCAABBCADBD · T03 ACCBADCABDCDBD · T04 CBADCDBCDABABA · T05 DBAABCDCBCADCD · T06 CABCDAABCDDBAC
- Kör çözüm düzeltmeleri: S13 grafik sorularında doğru cevap artık en küçük sayı değil; "düzelt/özetle" sorularında şık uzunlukları dengelendi; meclisin açılış yılı 1877; T05 şeritte "Matbaa kuruldu"; T02-S9 sızıntısı giderildi; T03-S1, T04-S4, T06-S2 köklerindeki cevap ipuçları ve T02/T04-S12 parantezleri kaldırıldı; T01-S3 ve T04-S2'de "Avrupa" ifadesi görselle uyumlu hâle getirildi.
- OYSS: O1 (K5,K13,K15,K4,K1,K18,K2,K7) · O2 (K15,K13,K4,K3,K14,K10,K9,K8) · O3 (K13,K15,K1,K2,K17,K7,K18); 100/100/100; görsel oranı %87/%87/%85.
- OYSS denetimi: kritik 0, orta 8, küçük 11. Sızıntılar giderildi (O1-S6 modeli buharlı gemiye çevrildi, O2-S8 posta haberine çevrildi, O3-S1b ekonomik etkiye çevrildi); O2-S7 kodlama payı azaltıldı; alternatif cevaplar eklendi.
- Yeniden çizim listesi (PNG yasağı kalkınca): V01 Osmanlı toprakları bugünkü Türkiye sınırıyla boyanmış (16-18. yy sınırları olmalı, Irak-Suriye dahil); V03 fabrika panelinde cami silueti ve modern apartmanlar; V04/V10 asker simgesi 20. yy askeri gibi (Nizam-ı Cedit kıyafeti olmalı); V08 meclis binasının arkasında modern apartmanlar; V05 istasyon ve mektup kartlarına dönem vurgusu.

## SB.7.3.3 Osmanlı kültür ve medeniyet unsurlarına ilişkin ürün paylaşma — TAMAM
- Test: T01–T06 (84 soru, tohum 3761–3766). İki kör çözücü 84/84.
- Anahtarlar: T01 CACDCADBADDBBC · T02 DBDAABABDCABCC · T03 BADAABCBBDADCC · T04 ACBCDCBDBDCADA · T05 BADBACDBDCACCD · T06 DACCBDADCDBACB
- Kör çözüm düzeltmeleri (anahtar değişmedi): Tip1 öncüllerinde Süleymaniye-İstanbul / Selimiye-Edirne / Karagöz gölge oyunu; T03-S7 çeşme ücret öncülü; T02-S6 karşılaştırma maddeleri; T02-S11 ve T06-S11 doğru şıklar kısaltıldı; T05-S2/S4 kökleri sadeleşti; T06-S1 deri açıklaması kaldırıldı; T06-S14 4. kutu "Geri bildirim alınır"; T04-S1 "tam güneyinde".
- OYSS: O1 (K5,K13,K15,K4,K1,K18,K2,K7) · O2 (K15,K13,K4,K3,K14,K10,K9,K8) · O3 (K13,K15,K2,K18,K17,K7,K4); 100/100/100; görsel oranı %87/%87/%85.
- OYSS denetimi: kritik 1 (O2'de paylaşma bileşeni yoktu; O2-S3 ve S6b "c" bileşenine çevrildi), orta 6 (O1-S8 sızıntı → ürün tasarımı K7; O2-S1b kitabe ipucu; O2-S4 çizgi eşleştirme → alan + metinde geçmeyen örnek; O3-S1 kök cevabı veriyordu; O3-S4 kutulara "Kaynak/Hazırlayan" etiketi; O3-S5 1. kanıt hamam), hepsi uygulandı.
- Yeniden çizim listesi (PNG yasağı kalkınca): sadaka taşı düz silindir; gölge oyunu figürleri Karagöz-Hacivat'a benzemiyor; V08 grafikte değer etiketi yok; vazo amfora gibi; kervansaray Selçuklu tipi.
- Raporlar: 7/SB.7.3.3/denetim/ (kor_733_a, kor_733_b, kor_733_oyss).

## SB.7.4.1 Türkiye Cumhuriyeti'nin temel nitelikleri — TAMAM (17.12)
- Test T01–T06 (84 soru, tohum 3771–3776), görselli %71. Kör çözüm 84/84. Anahtarlar: T01 DBCACABACCDDBD · T02 BAABCADBBADCCD · T03 DCDADABDCCACBB · T04 ABDBCACBABDCDA · T05 DDCAABBAABCDCB · T06 ABACADBCDCBDDC
- OYSS O1 (8, %87), O2 (8, %87), O3 (7, %85); her biri 100 puan; her alt maddede puanlama.tam/kismi/sifir.
- Kör çözüm düzeltmeleri: T03 S1 dava/adliye netleşti, T02 S10 laiklik tanımı tamamlandı, T04 S11 ✔→X, T05 S3/S6, 1924 Anayasası adı, O2 S2'ye 7. kart. 12 görselin her biri 3 soruda.
- 17.12 kural taraması (29 kazanım, 262 set): harf tekrarı temiz (3'lü yok); 107 soruya `kaynak` etiketi, 1.354 OYSS alt maddesine KISMİ PUAN ölçütü (puanlama.tam/tam_cevap/kismi/sifir, oy_no 1.1.) ve 89 alt maddeye emir kipli görev cümlesi eklendi. Bu değişiklikler doğrudan sorular.json'a yapıldı; betikler yeniden çalıştırılırsa kaybolur, önce normalizasyon yeniden uygulanmalı.
- 17.12 görsel düzeltme (kodla): 6.2.1 V02 (Gökçeada, 45° D meridyeni; meridyenler 26/30/34/38/42/45), 6.2.1 V07 (Trakya Avrupa kartında), 6.3.2 V01/V12 (Şam, Buhara-Semerkant, parşömen kaldırıldı), 6.3.4 V09/V11 (oklar Hazar'ın güneyinden), V10 (mor nokta kaldırıldı), 7.2.1 V01 (deniz yolları denizden), 7.2.2 V01 (Somali, Pakistan okları), 7.3.1 V06 (İpek yolu Hazar'ın güneyinden), 7.3.2 V01 (XVI-XVIII. yy Osmanlı toprakları). Kalan: sahne gerektirenler (Gemini) ve küçük grafik/etiket notları.
- Normalizasyon betiği: /home/user/norm.py (oturuma bağlı; GitHub'da yok). Bir set betiği yeniden çalıştırılırsa kaynak/kısmi puan alanları için yeniden uygulanmalı.

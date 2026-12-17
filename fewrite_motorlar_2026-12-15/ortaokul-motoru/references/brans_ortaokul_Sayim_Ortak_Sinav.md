# Ortaokul (5–8) MEB ölçme soruları: sayım raporu

Hazırlanma: 2026-12-10. Yöntem: Resmî PDF'ler indirildi ve PyMuPDF ile metinleri çıkarıldı. Görsel ağırlıklı birkaç sayfa ayrıca görüntü olarak kontrol edildi. Sorular tek tek sınıflandırıldı.
**İşaretler:** [S] = soru soru sayıldı. [Y] = yaklaşık sayım (çıkarılan metinden elle sayıldı; cevap anahtarı metni düşüldü; ±%15). [T] = tahmin ya da genelleme.

---

## 1. Kaynak listesi

### A. ÖDSGM ülke geneli ortak yazılı kitapçıkları (uygulanmış, cevaplı; hepsi sabah oturumu)
| Kod | Sınıf / ders | Sınav | URL |
|---|---|---|---|
| t6_2312 | 6 Türkçe | 2023-24 I. dönem 2. yazılı (Ara 2023) | https://cdn.eba.gov.tr/yardimcikaynaklar/2023/12/ortakyazili/sorukitapcik/6tm1.pdf |
| m6_2312 | 6 Matematik | 2023-24 I. dönem 2. yazılı (Ara 2023) | https://cdn.eba.gov.tr/yardimcikaynaklar/2023/12/ortakyazili/sorukitapcik/6m1.pdf |
| t6_2503 | 6 Türkçe | 2024-25 II. dönem 1. yazılı (Mar 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/03/ortaksinav/6S_Turkce_2_Donem_1_Yazili_SABAH_MEB_cevap.pdf |
| m6_2503 | 6 Matematik | 2024-25 II. dönem 1. yazılı (Mar 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/03/ortaksinav/6S_Matematik_2_Donem_1_Yazili_MEB_SABAH_cevap.pdf |
| t6_2604 | 6 Türkçe | 2025-26 II. dönem 1. yazılı (Nis 2026) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2026_04/69d8ed2b8a97c995489780_6S_Turkce_2_DONEM_1_YAZILI_Sabah_Cevap.pdf |
| m6_2604 | 6 Matematik | 2025-26 II. dönem 1. yazılı (Nis 2026) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2026_04/69d69a0293947991034517_6MAT_01-2_don_1_Yaz_Sabah_cevap_1.pdf |
| t7_2501 | 7 Türkçe | 2024-25 I. dönem 2. yazılı (Oca 2025) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2025_01/03163107_7s_turkce_1_donem_2_yazili_meb_sabahcev.pdf |
| m7_2501 | 7 Matematik | 2024-25 I. dönem 2. yazılı (Oca 2025) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2025_01/03162706_7s_mat_1_donem_2_yazili_sabahcev.pdf |
| t7_2503 | 7 Türkçe | 2024-25 II. dönem 1. yazılı (Mar 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/03/ortaksinav/7S_Turkce_2_Donem_1_Yazili_SABAH-CEVAP.pdf |
| m7_2503 | 7 Matematik | 2024-25 II. dönem 1. yazılı (Mar 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/03/ortaksinav/7S_Matematik_2_Donem_1_Yazili_MEB_SABAHcevap.pdf |
| t7_2511 | 7 Türkçe | 2025-26 I. dönem 1. yazılı (Kas 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/11/ortaksinav/7S_Turkce_1_Donem_1_Yazili_SABAH_cev.pdf |
| m7_2606 | 7 Matematik | 2025-26 II. dönem 2. yazılı (Haz 2026) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2026_06/6a1ee5e47ae4f785920227_01-2_don_2_Yaz_Sabah_Cevap.pdf |
| t8_2511 | 8 Türkçe | 2025-26 I. dönem 1. yazılı (Kas 2025) | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/11/ortaksinav/8S_Turkce_1_Donem_1_Yazili_MEB_SABAH_CEV.pdf |
| m8_2604 | 8 Matematik | 2025-26 II. dönem 1. yazılı (Nis 2026) | https://odsgm.meb.gov.tr/meb_iys_dosyalar/2026_04/69d69d1e3df68777114613_8S_Mat_2_Donem_1_Cevap_Sabah.pdf |

URL'ler bir üçüncü taraf listesinden toplandı. Her dosya ÖDSGM'nin resmî alan adından (odsgm.meb.gov.tr, cdn.eba.gov.tr) indirildi ve kapağında "ÖDSGM … (ÜLKE GENELİ ORTAK)" yazdığı doğrulandı.

### B. İl ÖDM ortak yazılı / örnek yazılıları (resmî il ölçme merkezleri)
| Kod | Sınıf / ders | Sınav | URL |
|---|---|---|---|
| ist_fen6 | 6 Fen | İstanbul il geneli, I. dönem 2. yazılı, Oca 2025 (uygulanmış) | https://istanbulodm.meb.gov.tr/meb_iys_dosyalar/2025_01/09185301_fen6sabahcevapanahtari.pdf |
| sii_fen6 | 6 Fen | Siirt il geneli, I. dönem 2. yazılı, Ara 2024 (uygulanmış) | https://siirtodm.meb.gov.tr/meb_iys_dosyalar/2024_12/31170256_fen_oglesorukitapcigi.pdf |
| ist_sos6 | 6 Sosyal | İstanbul il geneli, Oca 2025 | https://istanbulodm.meb.gov.tr/meb_iys_dosyalar/2025_01/08162151_6oglenca.pdf |
| sii_sos6 | 6 Sosyal | Siirt il geneli, Ara 2024 | https://siirtodm.meb.gov.tr/meb_iys_dosyalar/2024_12/31170323_sosyal_oglesorukitapcigi.pdf |
| kk_ing6 | 6 İngilizce | Kırıkkale il geneli, II. dönem 1. yazılı, Mar 2025 | https://kirikkaleodm.meb.gov.tr/meb_iys_dosyalar/2025_03/20131437_ingilizce_asil.pdf |
| ist_fen7 | 7 Fen | İstanbul il geneli, Oca 2025 | https://istanbulodm.meb.gov.tr/meb_iys_dosyalar/2025_01/09140903_7fensabahcevapanahtari.pdf |
| esk_fen7 | 7 Fen | Eskişehir ÖDM örnek, II. dönem 1. yazılı, Mar 2025 (ÖDSGM 2. senaryo) | https://eskisehirodm.meb.gov.tr/meb_iys_dosyalar/2025_03/26124251_ca20242025senaryo2ornek7.pdf |
| esk_mat5 | 5 Matematik (Maarif) | Eskişehir ÖDM örnek, II. dönem 1. yazılı, Mar 2025 | https://eskisehirodm.meb.gov.tr/meb_iys_dosyalar/2025_03/14111032_camatematik5.1.2ornek.pdf |
| esk_fen5a | 5 Fen (Maarif) | Eskişehir ÖDM örnek, II. dönem 1. yazılı, Mar 2025 (5. senaryo) | https://eskisehirodm.meb.gov.tr/meb_iys_dosyalar/2025_03/13112424_ca20242025senaryo55.sinifornek.pdf |
| esk_fen5b | 5 Fen (Maarif) | Eskişehir ÖDM örnek, I. dönem 2. yazılı, Ara 2024 (4. senaryo) | https://eskisehirodm.meb.gov.tr/meb_iys_dosyalar/2024_12/19154837_casenaryo45.sinifornek.pdf |
| ist_mat6 | 6 Matematik | İstanbul il geneli, Oca 2025 | https://istanbulodm.meb.gov.tr/meb_iys_dosyalar/2025_01/07163742_ilkogretimmatematiksabahcevapanahtari.pdf (yalnız biçim için bakıldı; tabloya **girmedi**) |

### C. ÖDSGM 8. sınıf merkezî sınav (LGS) örnek soruları (aylık örnek)
| Kod | Bölüm | Ay | URL |
|---|---|---|---|
| L24-soz | Sözel (Türkçe 10, İnkılap 5, Din 5, İng 5) | Şub 2024 | https://cdn.eba.gov.tr/yardimcikaynaklar/2024/02/ornek/sozel_1.pdf (MEB haberi 32661: meb.ai/xtx5MQ) |
| L24-say | Sayısal (Mat 10, Fen 10) | Şub 2024 | https://cdn.eba.gov.tr/yardimcikaynaklar/2024/02/ornek/sayisal_1.pdf |
| L25-soz | Sözel | Şub 2025 | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/02/ornek/sozel.pdf |
| L25-say | Sayısal | Şub 2025 | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/02/ornek/sayisal.pdf |
| L25b-soz | Sözel | Nis 2025 | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/04/ornek/sozel.pdf |

### D. Program ve yönerge belgeleri
- TYMM Fen Bilimleri Dersi Öğretim Programı (3–8), tymm.meb.gov.tr: https://tymm.meb.gov.tr/assets/pdf/fen-bilimleri-dersi_20260902_111309_119.pdf
- ÖDSGM 2024-25 II. dönem 1. yazılı (ülke geneli) konu-soru dağılım tabloları, Muğla ÖDM kopyası: https://muglaodm.meb.gov.tr/meb_iys_dosyalar/2025_03/06135601_20252.donem1.yaziliulkegeneliortaokul.pdf ; Tokat ÖDM kopyası: https://tokatodm.meb.gov.tr/meb_iys_dosyalar/2025_03/06133111_ulkegeneli7turkce.pdf
- MEB haberleri: LGS örnek sorular (ders başına soru sayısı) https://www.meb.gov.tr/lgs-kapsamindaki-merkezi-sinava-yonelik-ornek-sorular-yayimlandi/haber/42666/tr ; ülke geneli ortak sınav https://www.meb.gov.tr/ulke-geneli-ortak-sinav-soru-ve-cevaplari-yayimlandi/haber/35296/tr

### Okunamayan / bulunamayan
- **Kazanım Kavrama Testleri (odsgm.meb.gov.tr/kurslar):** okunamadı. Sayfa 404 veriyor, arşivi bulunamadı.
- **Aylık örnek sorular 2023-10…2024-01, 2024-03…05, 2024-11…2025-01, 2025-03, 2025-04 sayısal:** cdn.eba'da aynı adla bulunamadı (404). 2025-26 ve 2026-27 kitapçıkları yalnız MEBİ'de (giriş gerekli), **okunamadı**.
- **ABİDE 8. sınıf örnek soruları:** bu oturumda resmî PDF'ye ulaşılamadı, **sayılmadı**.
- **5. sınıf Türkçe, Sosyal, İngilizce; 7. sınıf Sosyal, İngilizce; 8. sınıf Fen, Sosyal (okul içi):** resmî kitapçık bulunamadı, **sayılmadı**.
- Eskişehir'in 6. sınıf Sosyal ve senaryo dosyaları SSL zinciri yüzünden doğrudan inmedi. Sadece yukarıda listelenenler alındı.

---

## 2. Biçim bulgusu (en önemli sonuç) [S]

| Dönem | Kitapçık | Soru sayısı / süre | Tür |
|---|---|---|---|
| 2023-24 ülke geneli (6. sınıf) | t6_2312, m6_2312 | 16 soru / 40 dk | **%100 çoktan seçmeli, 4 seçenek (A–D)**, optik form. 1–12. sorular 7, 13–16. sorular 4 puan |
| 2024-25 ve sonrası, ülke geneli (6, 7, 8) | 12 kitapçık | **7 ya da 8 soru / 40 dk** | **%100 açık uçlu** ("işlemlerinizi göstererek bulunuz", "yazınız"). Soru puanı 6–25 |
| 2024-25 il geneli (İstanbul, Siirt, Kırıkkale) | 6 kitapçık | 6–8 soru / 40 dk | %100 açık uçlu. Çoğu soruda a/b/c alt maddesi var |
| Eskişehir örnek (5 ve 7) | 4 kitapçık | 5–8 soru / 40 dk | %100 açık uçlu. Her sorunun başında ÖÇ kodu yazılı (Maarif: "MAT.5.1.3", "FB.5.4.1.1") |
| LGS aylık örnek (8) | 5 kitapçık | Sözel 25 + Sayısal 20 | %100 çoktan seçmeli, 4 seçenek |

- ÖDSGM tablo dili şöyle [S]: "açık uçlu veya açık uçlu ve kısa cevaplı 7 soru sorulacaktır". Aynı cümle 6 Türkçe, 6 Matematik ve 7 Türkçe tablolarında geçiyor (Muğla, Tokat kopyaları).
- İl yönergeleri [S, arama özetinden]: Şanlıurfa 6 Sosyal 8 soru, Eskişehir 6 Sosyal 10 soru, Siirt 6 İngilizce 5 soru. Hepsi açık uçlu ya da kısa cevaplı.
- Ortak sınavlarda **çoktan seçmeli soru yok** (2024-25'ten beri sayılan 140 maddede 0). **Doğru-yanlış: 0.** Eşleştirme, boşluk doldurma ve tablo doldurma açık uçlunun içinde alt biçim olarak çıkıyor.

---

## 3. Ders × sınıf özet tabloları

### 3a. Açık uçlu ortak yazılılar (2024-25 →) [S, kelime sütunu Y]
Kısaltmalar: KC = kısa cevap (kelime/ifade), YAP = yapılandırılmış (1–3 cümle açıklama, gerekçe ya da işlem), UZ = uzun yazma (≥5 cümle ya da metin üretimi), TD = tablo doldurma/eşleştirme tablosu, ÇİZ = çizim/grafik/model çizdirme.

| Ders / sınıf | n (kitapçık) | Yanıt türü | Ana uyaran | Bağlam (senaryo/karakter) | Kelime/soru (uyaran+kök) |
|---|---|---|---|---|---|
| **Türkçe 6** | 15 (2) | KC 3 (%20), YAP 10 (%67), UZ 2 (%13) | metin/paragraf 11 (%73), tablo 1 (%7), gerçek hayat belgesi (konuşma balonu) 1 (%7), uyaransız 2 (%13) | 8 (%53) | ort ≈ 68, 25–170 |
| **Türkçe 7** | 22 (3) | KC 5 (%23), YAP 14 (%64), UZ 3 (%14) | metin 15 (%68), belge (duvar yazısı, 5N1K kartı, mesaj görseli) 3 (%14), tablo 1 (%5), görsel (seçmeli resim) 1 (%5), uyaransız 2 (%9) | 10 (%45) | ort ≈ 60, 20–150 |
| **Türkçe 8** (ülke geneli) | 7 (1) | KC 1 (%14), YAP 5 (%71), UZ 1 (%14) | metin (cümle/dize/paragraf) 5 (%71), uyaransız 2 (%29) | 1 (%14) | ort ≈ 44, 20–85 |
| **Matematik 5** (Maarif, örnek) | 5 (1) | YAP 4, YAP+ÇİZ 1 | şekil 2 (%40), tablo 2 (%40), uyaransız sözel 1 (%20) | 5 (%100), 4'ü adlı karakter | ort ≈ 46, 30–60 |
| **Matematik 6** | 15 (2) | YAP (işlem göster) 12 (%80), KC/ifade yaz 3 (%20) | şekil 6 (%40), tablo 2 (%13), grafik 1 (%7), şema/harita 1 (%7), gerçek hayat belgesi (uygulama ekranı, video çubuğu) 2 (%13), uyaransız 3 (%20) | 11 (%73) | ort ≈ 39, 20–65 |
| **Matematik 7** | 23 (3) | YAP (işlem göster) 23 (%100) | uyaransız 13 (%57), şekil 9 (%39), tablo 1 (%4) | 10 (%43) | ort ≈ 35, 10–60 |
| **Matematik 8** (ülke geneli) | 7 (1) | YAP 6, KC (ifade/koordinat) 1 | şekil 3 (%43), uyaransız 2 (%29), tablo 1 (%14), tablo+grafik 1 (%14) | 3 (%43) | ort ≈ 43, 15–80 |
| **Fen 5** (Maarif, örnek) | 13 (2) | KC 4, TD 4, ÇİZ 2, gerekçeli açıklama 3 | şekil/görsel (deney düzeneği, eklem, tanecik modeli) 7 (%54), tablo 1 (%8), uyaransız 5 (%38) | 1 (%8) | ort ≈ 30, 15–50 |
| **Fen 6** (il geneli) | 16 (2) | TD 7 (%44), KC 5 (%31), ÇİZ 3 (%19), bulmaca 1 (%6) | şekil/görsel/model 8 (%50), tablo 4 (%25), grafik 1 (%6), metin 2 (%13), uyaransız 1 (%6) | 6 (%38) | ort ≈ 48, 30–80 |
| **Fen 7** (il geneli + örnek) | 13 (2) | TD 5, açıklama 6, KC (alt madde) çok, boşluk doldurma 1, diyagram boyama 1 | metin 5 (%38), şekil/görsel 4 (%31), tablo 2 (%15), uyaransız 2 (%15) | 6 (%46) | ort ≈ 45, 15–90 |
| **Sosyal 6** (il geneli) | 12 (2) | "n örnek yazınız" listeleme 8 (%67), KC 2, TD 1, çıkarım 1 | metin 9 (%75), harita 2 (%17), tablo 1 (%8) | 2 (%17), güncel gerçek hayat durumu | ort ≈ 48, 25–95 |
| **İngilizce 6** (il geneli) | 6 görev / 26 alt madde (1) | eşleştirme 1, KC soru-cevap 3, boşluk doldurma 1, cümle yazma 1 | gerçek hayat belgesi (diyalog, afiş, kimlik kartı) 3, metin 2, görsel (emoji) 1 | 5/6 | görev başı ≈ 57, 30–130 |

**Açık uçlu toplam [S]:** 154 madde/görev. Çoktan seçmeli 0, D/Y 0. Çoğu madde YAP ve tablo doldurma. Uzun yazma yalnız Türkçede (her kitapçığın son sorusu, 20–25 puan).

### 3b. Çoktan seçmeli: 2023-24 ülke geneli 6. sınıf [S]
| Ders | n | Seçenek | Ana uyaran | Olumsuz kök | Öncüllü | Görsel seçenek | Bağlam | Ortak uyarana bağlı soru | Kelime/soru |
|---|---|---|---|---|---|---|---|---|---|
| Türkçe 6 | 16 | 4 | metin (cümle/dize/paragraf) 14 (%88), uyaransız 2 (%12) | 2 (%13) | 0 | 0 | 1 (%6) | 2 grup × 2 soru | ort ≈ 50, 30–70 [Y] |
| Matematik 6 | 16 | 4 | uyaransız 9 (%56), şekil 5 (%31), tablo 2 (%13) | 6 (%38) | 0 | 1 (Venn) (%6) | 6 (%38) | 2 grup × 2 soru | ort ≈ 26, 12–57 [Y] |

### 3c. Çoktan seçmeli: 8. sınıf LGS örnek soruları (Şub 2024 + Şub 2025 + Nis 2025 sözel) [S]
Bütün maddeler 4 seçenekli (A–D).

| Ders | n | Ana uyaran | Olumsuz kök | Öncüllü (I–II–III) | Görsel/tablo seçenek | Bağlam | Kelime/soru (seçenek dahil) [Y] |
|---|---|---|---|---|---|---|---|
| Türkçe | 30 | metin 23 (%77), tablo 2 (%7), grafik 1 (%3), belge (infografik, röportaj) 2 (%7), uyaransız 2 (%7) | 12 (%40) | 1 (%3) | 2 (%7) | 9 (%30) | ort ≈ 88, 33–220 |
| Matematik | 20 | şekil 12 (%60), grafik 4 (%20; 1'i tablo ekli), uyaransız 4 (%20) | 1 (%5) | 0 | 0 | 8 (%40) | ort ≈ 60, 5–120 |
| Fen | 20 | şekil/deney düzeneği 14 (%70), grafik 3 (%15), tablo 1 (%5), uyaransız 2 (%10) | 3 (%15) | 9 (%45) | 1 (%5) | 13 (%65; deney/etkinlik/karakter) | ort ≈ 70, 38–129 |
| İnkılap | 15 | metin 15 (%100; 3'ü alıntı/söz, 2'si madde listesi) | 7 (%47) | 3 (%20) | 0 | 0 (tarihsel metin, karakter yok) | ort ≈ 75, 37–114 |
| Din Kültürü | 15 | metin 15 (%100; ayet/hadis/olay) | 5 (%33) | 1 (%7) | 1 (%7) | 3 (%20) | ort ≈ 75, 45–121 |
| İngilizce | 15 | gerçek hayat belgesi (afiş, broşür, not, diyalog, yorum) 9 (%60), tablo 4 (%27), resim 1 (%7), metin 1 (%7) | 8 (%53; NOT/CANNOT/FALSE) | 0 | 2 (%13; tablo seçenek) | 14 (%93) | ort ≈ 97, 40–178 |
| **Toplam** | **115** | | **36 (%31)** | **14 (%12)** | **6 (%5)** | **47 (%41)** | |

### 3d. Dil düzeyi
- Ortalama cümle uzunluğu [Y, seçenek satırları düşülerek otomatik sayıldı]: LGS sözel 11,0–12,5 kelime, LGS sayısal 12,4–13,6. Ortak yazılı Türkçe 6–8 için 9,8–10,8, ortak yazılı Matematik 6–7 için 9,9–10,2 (bu ikisine cevap anahtarı cümleleri karışık).
- Terim yoğunluğu [T]: Ortak yazılılarda kök kısa ve doğrudan, terim kökte adıyla geçiyor ("haber kipi", "düşünceyi geliştirme yolu", "yöndeş açı", "mitoz"). LGS'de terim seçeneklere taşınıyor. Kök "Buna göre… hangisi…" kalıbında ve 1–2 cümlelik veri ya da senaryo yükü taşıyor.
- Okuma yükü [Y]: Ortak yazılıda madde başına 35–70 kelime, LGS'de 60–100 kelime. En ağır olanlar LGS İngilizce ve Türkçe (en uzunu 220). En hafifi ortak yazılı Matematik 7 (10–60).

---

## 4. Program önerisi: TYMM Fen Bilimleri 2024 programı [S]
Programda ünite başına "Öğrenme çıktılarının değerlendirilmesinde … kullanılabilir" cümlesi var. 3–8. sınıflarda 41 ünite cümlesi sayıldı. Son 24'ü 5–8. sınıflara düşüyor (sınıf eşlemesi başlık sırasından çıkarıldı, ±1 ünite [T]). Bu 24 cümlede araçların geçiş sayısı:

| Araç | 5–8'de geçiş (24 ünite) | 3–8 tümü (41) |
|---|---|---|
| performans görevi | 21 | 38 |
| çalışma kâğıdı/yaprağı | 17 | 22 |
| eşleştirme testi | 14 | 15 |
| yapılandırılmış grid | 14 | 16 |
| tanılayıcı dallanmış ağaç | 12 | 13 |
| açık uçlu soru | 11 | 11 |
| kısa cevaplı test | 9 | 10 |
| doğru-yanlış testi | 5 | 6 |
| boşluk doldurma | 4 | 4 |
| bilgi testi / yazılı yoklama / yazılı sınav | 4 | 4 |
| kavram haritası/ağı | 3 | 4 |
| **çoktan seçmeli** | **0** | **0** (belgenin tamamında "çoktan" sözcüğü yok) |

Programın genel ilkesi: "becerilerin objektif puanlanmasında dereceli puanlama araçlarına öncelik". Her ünitede en az bir performans görevi isteniyor. Matematik, Türkçe, Sosyal ve İngilizce programlarının ölçme bölümleri **okunmadı** (indirilmedi).

---

## 5. Ders bazında tipik soru kalıpları (yapı tarifi, soru kopyalanmadı)

### Türkçe
1. **Kısa metin + dil bilgisi tespiti:** 2–3 madde imli cümle ya da 3–4 cümlelik paragraf verilir, ögeler altı çizilidir. Öğrenci "türünü/anlamını yazınız" der ve çoğu kez "bu deyimi kendi cümlenizde kullanınız" ile üretim ekler. Puan alt parçalara bölünür, örneğin 4×3.
2. **Paragraf + gerekçeli yorum:** 60–150 kelimelik öykü, bilgi metni ya da iki karşılaştırmalı metin verilir. "Ana düşünce", "karakterlerin farkı", "metinden kanıt göstererek" ya da "nedeniyle birlikte yazınız" istenir. Cevap anahtarı "… doğrultusundaki yanıtlar doğru kabul edilir" diye esnektir.
3. **Son soru, yazma görevi (20–25 puan):** Senaryo ("okulunuzda tiyatro…", "müdüre e-posta", "nesne olduğunuzu hayal edin") ve madde imli 2–4 ölçüt verilir ("en az 5 cümle", "başlık koyunuz", "nesnel cümle kurunuz"). Tür olarak duyuru, haber, e-posta, hikâye tamamlama ya da bilgilendirici metin.
- LGS'de: paragraf + "hangisi söylenemez/getirilmelidir", numaralı cümle/söz + "hangisinde", tablo/grafik/infografik okuma. Kökün %40'ı olumsuz.

### Matematik
1. **Bağlamlı tablo/belge + işlem göster:** Fiyat ya da besin tablosu, uygulama ekranı veya video ilerleme çubuğu verilir, adlı karakter vardır (Ayşe Hanım, Ahmet, Seda). Tek sayısal sonuç istenir, "İşlemlerinizi göstererek bulunuz" (10–15 puan).
2. **Geometri şekli + açı/alan/uzunluk:** Gündelik nesneye giydirilmiş çizim (çit, cadde, dolap aynası, otomobil camı filmi, tarla) ya da çıplak geometrik şekil üzerinde bir ölçü istenir. 7. sınıfta açı ve çokgen ağırlıklı.
3. **Uyaransız işlem/cebir:** 10–20 kelimelik doğrudan görev, örneğin "… işleminin sonucunu bulunuz" ya da "cebirsel ifadeyi yazınız". 7. sınıf kitapçıklarının yarıdan fazlası bu tür.
- LGS'de: modelleme şekli (balon yolu, karton-çubuk, kâğıt kareler) ya da çift grafik ile "en az/en fazla kaç". Neredeyse hiç olumsuz kök yok, öncül yok.

### Fen Bilimleri
1. **Model/düzenek görseli + tablo doldurma:** Solunum ve boşaltım modeli, deney kapları ya da tanecik modelleri verilir. "Yapıların adlarını tabloya yazınız" ve sonra "görevini kısaca açıklayınız" alt maddesi gelir.
2. **Senaryo + çizim:** Öğretmen ya da öğrenci etkinliği verilir (top modeli, ışık ışınları, yol-zaman tablosu). Öğrenci "modeli/grafiği çiziniz", "okları çizerek gösteriniz" ya da diyagramı boyar.
3. **Bilgi metni + a/b/c açık uçlu:** Gerçek hayat metni (karaciğer nakli, kayan yıldız, astronot) verilir. Sırasıyla "hangi tür… yazınız", "nedenini açıklayınız", "önemini yazınız" basamakları gelir.
- LGS'de: deney düzeneği/şekil + I–II–III öncül ("hangileri doğrudur/kesinlikle"); %45 öncüllü, %65 bağlamlı.

### Sosyal Bilgiler (6)
1. **Bilgi paragrafı + "iki/üç/dört örnek yazınız":** Tarihî ya da güncel olay 2–4 cümleyle verilir. Etkisi, nedeni ya da sonucu listelettirilir (15–20 puan, örnek başına puan).
2. **Harita/görsel + tek alan:** İpek Yolu haritası ya da mutlak konum görseli verilir, "hangi alanda etkiledi" ya da "iki sonucunu yazınız" diye sorulur.
3. **Önce/sonra tablosu:** "İslamiyet'ten önce / sonra" sütunlu tablonun karşı hücresini doldurtur.

### İngilizce (6 il geneli; 8 LGS)
1. **Gerçek hayat belgesi + kısa cevaplı sorular:** Afiş, broşür ya da kimlik kartı ve altında 4–5 "What time / Where / How much" sorusu.
2. **Kısa diyalog + kim/ne düşünüyor:** 4 satırlık konuşma, ardından fikir bildiren sorular.
3. **Görsel ya da kelime ipucu + boşluk doldurma/eşleştirme:** Emoji–cümle eşleştirme ya da "I'm a p……" türü meslek tamamlama. Son görev olarak karta göre tam cümle yazma.
- LGS'de: belge/tablo + karakter senaryosu + "which of the following CANNOT/NOT…" (%53 olumsuz).

### İnkılap ve Din Kültürü (yalnız LGS örneği)
- İnkılap: 50–110 kelimelik tarih paragrafı ya da Atatürk sözü verilir, "hangisi söylenemez/vurgulanmıştır" ya da I–II–III "yargılarından hangilerine ulaşılabilir" diye sorulur. Görsel 0.
- Din: ayet/hadis ya da numaralı olay metni ile "hangisine örnektir/değinilmemiştir". Seçenekler zaman zaman ayet metinlerinden oluşur.

---

## 6. Tahmin ve eksik notları
1. **Örneklem küçük:** 154 açık uçlu ve 147 çoktan seçmeli madde sayıldı. Ders başına n=5–30. Yüzdeler ±10–15 puan oynayabilir [T].
2. **5. sınıf** yalnız Eskişehir ÖDM **örnek** sorularından sayıldı (Mat 5, Fen 13). Uygulanmış resmî kitapçık değil. Kapakta ÖDSGM senaryo tablosuna göre hazırlandığı yazıyor.
3. **Fen, Sosyal, İngilizce 6–7** il geneli kitapçıklardan sayıldı (İstanbul, Siirt, Kırıkkale, Eskişehir). Ülke geneli kitapçık yok, çünkü ülke geneli ortak sınav yalnız Türkçe ve Matematikte yapılıyor (2025-26'da 8'de de) [S, kitapçık listesinden].
4. **Bağlam** ölçütü: adlı karakter, sınıf/deney etkinliği ya da gerçek hayat verisi ve belgesi varsa "bağlamlı" sayıldı. Tarihî metin ve ayet bağlam sayılmadı. Bu sınır yargıya dayanır [T].
5. **Kelime sayıları** PDF metin çıkarımından geldi. Formüller, kesirler ve şekil içi etiketler düşük sayıldı. Ortak yazılılarda cevap anahtarı metni elle ayıklandı [Y].
6. **Görselin işlevselliği:** LGS ve ortak yazılı matematik ve fen görsellerinin tamamı çözüm için gerekli (işlevsel) [S]. Tek istisna t6_2503-3'teki doktor görseli: metni taşıyan dekoratif karakter [S]. Kırıkkale İngilizce emoji görseli işlevsel (eşleştirme) [S].
7. **2023-24 → 2024-25 biçim değişimi** kesin [S]: ülke geneli 6. sınıf kitapçığı 16 ÇS'den 7 açık uçluya geçti. 2025-26 kitapçıkları (6 Türkçe/Mat, 7 Türkçe/Mat, 8 Türkçe/Mat) da açık uçlu ve 7–8 sorulu.
8. **8. sınıf okul içi:** Ülke geneli kitapçıklar (8 Türkçe Kas 2025, 8 Mat Nis 2026) okul içi yazılının yerini tutuyor, açık uçlu. LGS örnekleri ise ÇS-4. Okul içi 8 Fen, İnkılap ve İngilizce yazılı örneği **bulunamadı**.
9. **Kazanım Kavrama Testleri ve ABİDE okunamadı.** Bunların ÇS-4 ve LGS'ye benzer olduğu yalnız genel bilgi [T], sayıma katılmadı.

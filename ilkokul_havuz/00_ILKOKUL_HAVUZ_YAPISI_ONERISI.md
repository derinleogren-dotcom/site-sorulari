# İlkokul (1–4) · Sınıf öğretmeni sitesi · Soru havuzu yapısı (ÖNERİ, Mert'in onayını bekliyor)

Hazırlandı: 10.12.2026. Henüz hiçbir soru yazılmadı.

Dayanak: `fewrite_motorlar/ilkokul-motoru/SKILL.md` ve references (Kademe Profili, Kademe Kalite Standardı KK1–KK7, KB1–KB8), `meb_belgeleri/Ozetler/ilkokul/`, Mert'in 10.12 kuralları.

## 1. Dersler ve programlar (resmî 2026-27 yıllık planlarından doğrulandı)

Resmî planlar tymm.meb.gov.tr (Taslak Çerçeve Planları, Temel Eğitim) ve dogm.meb.gov.tr'den indirildi; `meb_belgeleri/yillik_planlar/` altında. Hafta hafta listeler: `ilkokul_havuz/kazanimlar/<Ders>_<sınıf>.md` (+ tek JSON).

| Ders | 1 | 2 | 3 | 4 | Program |
|---|---|---|---|---|---|
| Türkçe | 17 çıktı | 37 | 35 | 78 kazanım | 1–3 Maarif; 4 → 2019 programı (MEB Yay. ve Ada Yay. planı) |
| Matematik | 19 | 25 | 33 | 71 | 1–3 Maarif; 4 → 2018 programı |
| Hayat Bilgisi | 23 | 23 | 20 | – | Maarif |
| Fen Bilimleri | – | – | 20 | 44 | 3 Maarif; 4 → 2018 programı |
| Sosyal Bilgiler | – | – | – | 33 | 2018 programı |
| İngilizce | – | 6 tema (138 alt kod) | 6 tema (138 alt kod) | 10 ünite (47 kazanım) | 2–3 Maarif; 4 → 2018 programı |
| Din Kültürü ve Ahlak Bilgisi | – | – | – | 19 | 2018 programı (DOGM planı) |
| İnsan Hakları, Vatandaşlık ve Demokrasi | – | – | – | 29 | 2018 programı |

Önemli: **4. sınıf bu yıl Maarif'te değil.** Bütün 4. sınıf planları eski programla (M.4.…, F.4.…, SB.4.…, T.4.…, E4.…) yazılmış. Maarif 4. sınıfa 2027-28'de gelecek. Sorular kodu ve kapsamı buna göre alır; biçim yine Maarif tarzı olur.

Bilinen küçük noktalar:
- DKAB 4 dosyasının başlığında "2025-2026" yazıyor ama dosya adı ve tarihler 2026-27. Plan kazanımlara kod vermiyor; ünite.sıra ile `DKAB.4.<ünite>.<sıra>` kodu verdim.
- Türkçe 2 ve 3 planı ilk haftalarda bir önceki sınıfın çıktılarını (hatırlatma) da yazıyor; listede olduğu gibi duruyor.
- Fen 4'teki "Fen, Mühendislik ve Girişimcilik" haftaları ürün sunumudur; soru havuzu açılmaz.
- Trafik Güvenliği, Görsel Sanatlar, Müzik, Beden Eğitimi ve Oyun, Serbest Etkinlikler için soru havuzu önermiyorum. Resmî haftalık ders çizelgesini (ttkb.meb.gov.tr) bu ortamdan açamadım; ders listesini yayımlanan yıllık planlardan çıkardım.

## 2. Havuz birimi

| Ders | Birim | Birim sayısı |
|---|---|---|
| Matematik, Hayat Bilgisi, Fen, Sosyal, DKAB, İHVD | Her öğrenme çıktısı / kazanım | 148 + 66 + 63 + 33 + 19 + 29 |
| Türkçe | Her tema (planda çıktılar her temada tekrar ediyor, metin temaya bağlı) | 4 sınıf × 8 tema = 32 |
| İngilizce | Her tema / ünite | 6 + 6 + 10 = 22 |
| **Toplam** | | **≈ 412 birim** |

## 3. Bir birimin içi (her birim için)

| Parça | Motor | Adet |
|---|---|---|
| Test sorusu | soru-motoru + ilkokul-motoru | 10 (1. sınıfta 8) |
| ABİDE tipi açık uçlu (aynı bağlama bağlı) | ilkokul-motoru | 2 |
| Etkinlik (çalışma kâğıdı: eşleştirme, boyama, tablo doldurma, D/Y) | etkinlik-motoru | 1 |
| Konu özeti (kısa anlatım + UYGULA) | konu-motoru | 1 |

Seçenek sayısı (motor kuralı): 1–3. sınıf 3 seçenek (A–C), 4. sınıf 4 seçenek (A–D). 1. sınıfta seçenekler resimli, yönergeyi öğretmen okur.

### Soru kalıbı dağılımı (10 soruluk sette)

| Kalıp | Adet | Not |
|---|---|---|
| Görselli soru | 3 | Resim süs değil; soru resme bakılarak çözülür |
| Grafikli / tablolu soru | 2 | Şekil grafiği, sütun grafiği, çetele, simgeli tablo |
| Bağlam sorusu | 2 | Adlı karakter ve gündelik durum; en az 1'i görselli |
| Uzun şıklı soru | 1 | Her şık tam cümle (Mert onayı 10.12: ortaokulda 15-25 kelime). İlkokulda: 4. sınıf 10-18, 3. sınıf 8-12, 2. sınıf 5-8 kelime; 1. sınıfta yazılmaz, yerine görselli soru |
| Öncüllü soru | 1 | Yalnız 3-4. sınıfta, en çok 3 öncül (Mert kararı 10.12). 1-2. sınıfta yerine görselli soru |
| Serbest (numaralı cümle, sıralama, metin sorusu vb.) | 1 | Ders kalıbından |

- **Görsel oranı en az %60** (Mert kuralı): görselli + grafikli + tablolu + görselli bağlam en az 6/10. Hayat Bilgisi 1'de motor tabanı %80, o korunur.
- **Zorluk homojen:** her sette 3 kolay, 4 orta, 3 zor; her kalıp üç düzeye dağıtılır.
- **Sorular uzun (Maarif tarzı):** soru ortalaması sınıfın motor sınırının üst bandında tutulur (ör. Matematik 3: ort. ~30 kelime, en çok 60; Türkçe 4: ort. ~70, en çok 130). 1–2. sınıfta çocuk henüz akıcı okumadığı için motorun kelime ve cümle sınırı (cümle ≤10 kelime) aşılmaz; uzunluk bağlam ve görselle verilir.
- Olumsuz kök: 1–2. sınıfta yok, 3–4'te en çok %20 ve altı çizili (motor kuralı).
- Çocuğu korkutan ya da tehlikeli davranışı özendiren bağlam yok; gerçek marka ve kişi adı yok.

## 4. OYSS havuzu (ayrı klasör)

Mert'in kuralı: OYSS ayrı havuz. Yer: `ilkokul_havuz/oyss/<ders>/<sınıf>/`.
- Biçim: senaryolu, a/b/c alt maddeli, puanlı, beklenen cevaplı ve dereceli puanlama anahtarlı açık uçlu madde (OYSS Uygulama Kılavuzu 2026 mantığı, ilkokul diline uyarlanmış).
- Birim başına 4 madde.
- Okumam: ilkokulda yazılı sınav 4. sınıfta var; bu yüzden OYSS havuzunu önce 4. sınıfın 7 dersi için kurmayı öneriyorum (≈ 214 birim). 1–3. sınıf için istenirse aynı biçimde "dönem sonu izleme" maddeleri eklenir.

## 5. Görseller

İstemler `gemini_kuyruk/ilkokul_<ders>/<soru_kodu>.txt` olarak yazılır; PNG aynı adla gelir. Stil (Mert onayı, görsel thread'inden 10.12): ilkokulda animasyon tarzı; istemin sonuna `gemini_kuyruk/_relay/00_STIL_EKI_ANIMASYON.txt` eki gelir. GS4: görselin içine yazı, harf ya da rakam çizdirilmez; etiket yerine boş kutu bırakılır, yazı sonradan vektörle eklenir. Ben resim çizmem; yalnız veri grafikleri, tablo, noktalı/kareli kâğıt şekilleri `kademe.py grafik` ile çizilir.

## 6. Denetim ve teslim

- Her set: kademe denetimi (KB1–KB8) ve kör çözüm (KK7).
- Baskı: 1–3. sınıf 14 pt, 4. sınıf 12 pt, tek sütun A4; öğrenci ve çözümlü PDF.
- Sorular JSON: `ilkokul_havuz/<ders>/<sınıf>/<kod>/sorular.json` (siteye aktarım için).
- Onaylanan örnekler Mert'in masaüstünde `site soruları/<ders>/<sınıf>/` klasörüne konur (bilgisayar bağlantısı gerekecek).

## 7. Sıra

1. Öncüllü (yalnız 3-4) ve uzun şıklı mantığı kararlaştı. Mert yapıyı onaylar.
2. Pilot: **3. sınıf Matematik MAT.3.1.14 "Olayların oluş sürelerini tahmin ederek yargıda bulunabilme"** (bu haftanın, 7–11 Aralık, çıktısı): 10 test + 2 açık uçlu + etkinlik + konu özeti, kör çözüm. İstenirse 4. sınıftan bir OYSS pilotu da eklenir.
3. Onaydan sonra ders ders devam.

## 8. Site adı önerileri (FerrumOne mantığında)

FidanOne · FilizOne · TomurcukOne · KaratahtaOne · ÇınarOne

# İngilizce soru havuzu · durum (11.12.2026, 17:00)

## Bitenler
- **Kazanım listesi:** `00_HAFTALIK_KAZANIMLAR.md` ve `ogrenme_ciktilari.json` 2026-27 resmî yıllık plana göre hazır. Toplam 501 kazanım: 5. sınıf 184, 6. sınıf 184 (Maarif, ENG.g.t.xx), 7. sınıf 63, 8. sınıf 70 (2018 programı, E7/E8.u.xx).
  - 1. dönem 247 kazanım: 5. ve 6. sınıfta Tema 1-4 (her biri 92), 7. sınıfta Ünite 1-5 (31), 8. sınıfta Ünite 1-5 (32). Tema 4, 17-20. haftalar arasında iki döneme yayılıyor; tamamı 1. döneme sayıldı.
- **Pilot test seti:** `8_U1_Friendship_Ornek/`, 8 soru (LGS profili).
  - KB1-KB8 geçti, kör çözüm 8/8.
  - sorular.json, gorseller/*.svg, öğrenci ve çözümlü PDF hazır.
  - Eski Ferrum baskısıyla basıldı. A düzenine henüz geçirilmedi.
- **Pilot OYSS:** `OYSS/8_U1_Friendship/`, 2 madde, kör çözüm uygun.
- **Plan:** `00_CESITLILIK_VE_GORSEL_PLANI.md`.
  - 13 kalıp, kazanım başına 100 sorunun dağılımı.
  - Görsel oranı: 5-6. sınıf %70, 7-8. sınıf %65, OYSS %50.
- **Gemini istemleri:** `gemini_kuyruk/ingilizce/`. ING8_U1_S03, S04, S07, S08, ING8_OYSS_U1_01 ve 02 için PNG'ler geldi. Bunlar gerçekçi stilde; yeni vektör stil eki henüz uygulanmadı.
- **Yerel araçlar:** `denetim/araclar_yerel/`.
  - liste.py: kazanım listesi.
  - pilot.py: pilot setin üreticisi.
  - bindir.py ve s07.py: PNG + vektör etiket → SVG.
  - Ayrıca `denetim/kademe_baski_yerel.py` ve `denetim/kademe_ingilizce8_yerel.json`.

## Açık kararlar
- KARAR (Mert, 11.12.2026 17:00): kazanım ya da grup başına 50 site sorusu + 15 OYSS. 5-6. sınıfta 23 çıktı 6 beceri grubunda birleşir (plan §2). 1. dönem: 111 birim, 5.550 + 1.665 soru.
- Görsel üretim yöntemi (hibrit) MERT_KARARLARI.md'de karar bekliyor.

## Kalınan yer / sıradaki adım
- Asıl havuz üretimine (birim başına 50+15) henüz başlanmadı; yazım 12.12.2026'da başlayacak.
- Sıradaki iş 8. sınıf Unit 1:
  - E8.1 kazanımlarının her birini 13 kalıplı plana dökmek.
  - Pilot 8 soruyu bu havuza katmak.
  - Gemini istemlerini 00_STIL_EKI_VEKTOR.txt ile yazmak.
  - A düzeniyle (`sayfa_duzeni/kod/a_duzeni.py`) basmak.
- Paralel işe bölünürse her sınıf kendi klasörünü kullanır: `ortaokul/ingilizce/<sınıf>_<ünite/tema>_<kazanım>/sorular.json` ve `OYSS/<sınıf>_<…>/`.

## 11.12.2026 akşam · ilk tam set
- Görseller: 8 U1 (90), 7 U1 (75), 5 Tema 1 (90), 6 Tema 1 (90) hazır. 20:09 sonrası SVG'ler parça gömmeden (bağlantılı) kaydediliyor.
- Yeni araç: `gorseller/ingilizce/_ortak/etiketle.py` (balon, panel bandı, takvim başlığı metni bindirme; 1600 px PNG). Kodla çizilen nesneler: `ingkit.KOD` (analog saat, Türk bayrağı, süpürge, sulama kabı, saksı, çöp kutusu, zil).
- **8_E8.1.L1**: 50 test (`uret.py` + `sorular_metin.py` → `sorular.json`), 13 kalıp, zorluk 17/17/16, harf 13/13/12/12, görselli 34/50, uzun şıklı 9, grafik her 10'lu dilimde. Kör çözüm (ayrı ajan) 49/50; Q39 "most" belirsizliği düzeltildi, Q17 görseli, Q25 grafik adları, Q2 metin-resim uyumu, Q11 yönerge düzeltildi.
- **OYSS/8_E8.1.L1**: 15 açık uçlu madde, 9 görselli, puanlama anahtarlı.
- Baskı: A düzeni öğrenci + çözümlü PDF (her iki set).
- Not: A düzeni OYSS öğrenci sayfasında kazanım şeridini basıyor; motor kuralı ÖÇ'nün öğrenci kâğıdında olmamasını istiyor (a_duzeni.py ortak; dokunulmadı).
- 23:10 Paket 21: kütüphanede süpürge, sulama kabı, saksı, okul zili, kadro _yan_gosteren/_yan_telefon/_on_el_sallama geldi. ingkit artık bu dört nesnede varsa Gemini parçasını kullanıyor (saat ve bayrak kodla kalır). Çizilmiş görseller değiştirilmedi.

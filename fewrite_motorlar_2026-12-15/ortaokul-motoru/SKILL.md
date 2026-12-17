---
name: ortaokul-motoru
description: Ortaokul (5., 6., 7. ve 8. sınıf, LGS dahil) Türkçe, Matematik, Fen Bilimleri, Sosyal Bilgiler, T.C. İnkılap Tarihi ve İngilizce için MEB tarzında soru, mini test, kazanım testi, ortak sınav hazırlığı ve LGS denemesi yazar. Uyaran dağılımını (görsel, tablo, grafik, metin, belge), seçenek sayısını (4), okuma yükünü ve dil düzeyini YKS'den değil gerçek LGS kitapçıklarından ve MEB ortak sınav sorularından sayılmış kademe profilinden alır; dizgisi gerçek alt/üst indisli, tablosu Ferrum tablosu, görseli işlevsel ve özgündür; kör çözümden geçirip Ferrum dizgisiyle A4 basar. Kullanıcı "LGS", "8. sınıf", "ortaokul", "5. sınıf", "6. sınıf", "7. sınıf", "kazanım kavrama testi", "ortak sınav", "ortak yazılı", "LGS denemesi", "Türkçe paragraf sorusu", "yeni nesil matematik", "Fen deney sorusu", "İnkılap Tarihi", "İngilizce diyalog sorusu", "ortaokul mini test" dediğinde bu skill'i kullan. Lise (9–12) kimyası için soru, test ve deneme motorları; 1–4. sınıf için ilkokul-motoru kullanılır.
---

# Ortaokul Motoru

Ortaokul sorusunu MEB'in kendi sorularına benzetir. Bütün oranlar `references/brans_ortaokul_Kademe_Profili.md`'dedir ve gerçek MEB sorularından sayılmıştır. Lise ya da YKS oranı buraya taşınmaz.

## Dosyalar

| Dosya | Ne zaman |
|---|---|
| `references/Kademe_Kalite_Standardi.md` | **Her soruda.** KK1 dizgi, KK2 tablo, KK3 görsel ve `cizim`, KK4 dağılım (profilden), KK5 dil ve okuma yükü, KK6 baskı, KK7 kör çözüm; bitti ölçütü KB1–KB8 |
| `references/brans_ortaokul_Kademe_Profili.md` | **Yazmadan önce.** Ders × sınıf profili: soru türleri, uyaran dağılımı, kök kalıpları, kelime sınırı, program (Maarif mi 2018 mi), sayım kaynakları |
| `references/brans_ortaokul_Sayim_LGS.md`, `brans_ortaokul_Sayim_Ortak_Sinav.md` | Oran değiştirilecekse ya da kaynağı sorulursa: ham sayım ve URL'ler |
| `references/brans_ortaokul_kademe.json` | `kademe.py`'nin ölçtüğü hedefler (seçenek, görsel, tablo, uyaransız, kelime, bağlam, olumsuz kök) |
| `references/Soru_Tipleri_Yazim_Standardi.md` | Bölüm 0: soru parçaları, zorluk (adım sayısı), çeldirici kaynakları, son kontrol |
| `references/Gorsel_Standardi.md` | Görselli soru yazarken: `cizim` tarifi buna göre yazılır |
| `references/Denetim_Katalogu.md` | Kör çözüm ve PDF kapısı |

Komutlar FeWrite klasöründe çalışır (`scripts/` kopyası da olur):

```bash
python3 standart/araclar/kademe.py durum ortaokul            # bütün setler, KB1–KB8
python3 standart/araclar/kademe.py durum ortaokul/fen/8_Mini_Test --liste
python3 standart/araclar/kademe.py grafik <set>               # sütun/çizgi grafiklerini grafik.py ile çizer
python3 standart/araclar/kademe.py paket <set>                # cevapsız kör çözüm paketi
python3 standart/araclar/kademe_baski.py <set> [--cozumlu]    # Ferrum A4 (output/kademe-baski/)
```

## Yer ve biçim

Set klasörü: `ortaokul/<ders_kod>/<sınıf>_<Ad>/sorular.json`. Ders kodları: `turkce`, `matematik`, `fen`, `sosyal`, `inkilap`, `ingilizce`.

```json
{"kademe": "ortaokul", "ders": "Fen Bilimleri", "ders_kod": "fen", "sinif": 8, "program": "2018",
 "baslik": "Basınç · Mini Test", "sinav_profili": "LGS",
 "sorular": [{"no": 1, "ogrenme_ciktisi": "F.8.3.1.1 …", "beceri": "değişken kontrolü", "zorluk": "orta",
   "uyaran": "şema", "uyaranlar": ["tablo"], "baglam": true, "kok_tipi": "olumlu",
   "kok": "…", "tablo": {"baslik": [], "satirlar": []},
   "cizim": {"tur": "deney düzeneği", "tarif": "…", "etiketler": [], "veri": {}, "sizdirma": "…"},
   "secenekler": ["…", "…", "…", "…"], "cevap": "C",
   "ilke": "…", "veri": "…", "sonuc": "…", "celdiriciler": {"A": "…"}, "surum": 1}]}
```

`uyaran` ana uyarandır, tek değer: `resim`, `şema`, `grafik`, `tablo`, `metin`, `belge`, `yok`. Ek uyaranlar `uyaranlar` listesine. `resim`, `şema` ve `grafik` görselli sayılır ve `cizim` ister. `belge`: afiş, ilan, diyalog, mesaj, bilet, menü gibi gerçek hayat belgesi. `kok_tipi`: `olumlu`, `olumsuz`, `öncüllü`, `eşleştirme`, `sıralama`, `görsel seçenek`.

## İş akışı

1. **Parametreler:** ders, sınıf, öğrenme çıktısı ya da kazanım, soru sayısı, set türü. Eksiği varsay ve çıktının başında tek satırda yaz. Set türü profil §1'dedir (`sinav_profili`):
   - `LGS`: 8. sınıf, 4 seçenekli çoktan seçmeli.
   - `okul`: 5–7. sınıf testi, 4 seçenekli.
   - `ortak sınav`: 5–8. sınıf yazılı hazırlığı. MEB 2024-25'ten beri ortak yazılıyı tümüyle açık uçlu yapıyor: 6–8 soru, 40 dakika, a/b/c alt maddeli. Maddeler `"tur": "açık uçlu"`, `beklenen`, `puan` ve `parts` alanlarıyla yazılır. Türkçede son soru 20–25 puanlık yazma görevidir.
1b. **Mert kuralları (SİTE SORULARI projesi, 11.12.2026):**
   - `site testi` (4 şıklı ÇS) setinde her sette şu kalıpların her biri en az 1 kez bulunur:
     öncüllü (I–II–III), bağlam (okunmadan çözülemeyen senaryo), grafikli (sütun, çizgi ya da daire),
     görselli (resim, şema ya da harita), uzun şıklı (şıklar cümle ya da paragraf), OYSS (sette en az 1 açık uçlu madde).
   - Görselli oranı ≥ %60. Yalnız işlevsel görsel sayılır: görsel kaldırılınca soru çözülemiyorsa.
   - `ortak sınav` (OYSS hazırlığı): yalnız açık uçlu ve kısa cevaplı. D/Y, eşleştirme, boşluk doldurma ve şık YOK
     (OYSS Uygulama Kılavuzu 2026, s. 2). 6–8 soru, 40 dk, toplam 100; a/b/c alt maddeli; her maddede ÖÇ kodu,
     puan ve esnek puanlama anahtarı. Türkçede son madde yazma görevi. ÖÇ kodu öğrenci kâğıdına basılmaz;
     yalnız öğretmen anahtarında durur (ÖDSGM düzeni).
   - Öğrenme çıktısı, 2026-27 resmî yıllık planından birebir (meb_belgeleri/yillik_planlar). 5, 6 ve 7. sınıf Maarif
     kodları; 8. sınıf ve 7. sınıf İngilizce 2018/2019 kazanım kodları.
   - OYSS seti MEB konu soru dağılım tablosundaki senaryoya bağlanır: set başlığında "Senaryo n", her maddede ÖÇ kodu.
     Bir ÖÇ'ye 1–3 madde düşer.
   - Hiçbir üretim adımı Mert'in onayı olmadan başlamaz. Onaylı örnekler masaüstünde "site soruları/<ders>/<sınıf>" klasörüne gider.
   - Bu projede resim, şema ve düzenek istemi Codex'e değil gemini_kuyruk/<ders>/<soru_kodu>.txt kuyruğuna yazılır
     (stil eki: gemini_kuyruk/_relay/00_STIL_EKI_VEKTOR.txt). SVG istisnaları Gorsel_Standardi.md "Vektör ders kitabı stili"nde.
   - Ayrıntı ve kaynaklar: ortaokul_kaynaklar/02_..., 03_..., 04_MEB_OYSS_ORNEK_ANALIZI.md.
2. **Programı seç:** Profil §1'deki tablo hangi sınıfın hangi programla okutulduğunu söyler. Maarif modelindeki sınıflarda (5, 6, 7) öğrenme çıktısı, 2018 programındaki 8. sınıfta kazanım kodu kullanılır. LGS yalnız 8. sınıf kazanımlarından sorulur.
3. **Dağılımı profilden al:** Ders × sınıf satırındaki uyaran yüzdelerini soru sayısına çevir; 5 soruluk mini testte en yakın tam sayıya yuvarla. Bu sayılar `kademe.json`'daki tabandır; aşmak serbest, altına inmek yasak.
4. **Yaz:** Kalıpları profil §3'ten seç. Afiş, ilan, diyalog ve görüş kartı `belge` alanına yazılır, çizim istemez (KK Biçim). Görselli soruda görsel işlevseldir: görmeden çözülemez. Bağlam okunmadan çözülemez. Olumsuz kök altı çizili yazılır (`<u>değildir</u>`). Seçenekler 4 tanedir (A–D); sayısal seçenekler küçükten büyüğe dizilir. Zorluğu metni uzatarak değil adım sayısıyla artır. Kelime sınırı profildedir.
5. **Çözüm:** Her soruya `ilke`, `veri`, `sonuc` (onaylı DZ11 biçimi) ve her çeldiriciye bir gerekçe yaz.
6. **Öz denetim:** `kademe.py durum <set> --liste`. KB1–KB6 ✓ olmadan kör çözüme gönderme.
7. **Grafikler:** `kademe.py grafik <set>`. Resim, şema ve düzenek Codex'e gider (günlükte `Haber: Codex`).
8. **Kör çözüm (KK7):** `kademe.py paket <set>` paketini yazmayan çözer (Codex ya da ayrı bir ajan). Cevaplar `denetim/kademe/<ad>_kor.json`'a yazılır. Tutmayan soru düzeltilir, `surum` 1 artar, yeniden çözülür.
9. **Bas:** `kademe_baski.py <set>` ve `--cozumlu`. PDF'ye göz kontrolü (Denetim Motoru). KB8 (çizim) tamamlanmadan öğrenciye basılmaz; prova basılabilir.

## Sınırlar

- YKS, lise ya da hat oranını ortaokula taşıma. Oran değişikliği yeni kaynak sayımıyla olur (`motorlari-egit`).
- Programın istemediği işlemi sorma: önce profilde dersin "sınır" satırına bak.
- Görsel özgün çizilir; ders kitabı ya da yayınevi görseli kopyalanmaz. Gerçek kişi ve marka adı kullanılmaz; karakter adları kısa ve Türkçe.
- Kaynak güveni: ÖDSGM resmî OYSS örnek kitapçıkları (ortaokul_kaynaklar/MEB_OYSS_ornek/, 201 kitapçık) EN ÜSTTE >
  il ÖDM örnekleri > yayınevi > öğretmen yapımı > oyss.org.tr (resmî değil). Çelişkide ÖDSGM kazanır.
  Eski programlı kaynaktan (T.5.3.x, M.7.x gibi kodlar, 2023-24 ve öncesi 5–7) yalnız biçim alınır, içerik alınmaz.
  Dizin: ortaokul_kaynaklar/00_DOSYA_DIZINI.md
- Gerçek film afişi, marka, ünlü kişi ve tanınabilir gerçek okul adı kullanılmaz.
- Çeldirici bir kavram yanılgısından gelir; saçma ya da şaka çeldirici yazılmaz.
- Dersler arası zorla örüntü ya da beceri etiketi konmaz (oyss.org.tr hatası).
- Din Kültürü görsellerinde insan, peygamber ya da dinî figür çizilmez.
- Commit, GitHub ve yayın yalnız kullanıcının açık onayıyla.

## Rapor

Kısa: hazır setler (dosya bağlantısıyla), KB tablosu, kör çözüm sonucu, Codex'e giden çizimler, en çok 3 karar.

## Yeni skill (FeWrite 15.12.2026) ile birlikte uygulama (Mert onayı 17.12.2026)
- Varsayılan kural seti FeWrite 15.12.2026 paketidir; yukarıdaki SİTE SORULARI kuralları onun üstünde geçerlidir.
- ÖSYM dizgisi (Soru_Tipleri_Yazim_Standardi.md §0.7, ÖY kuralları) bütün derslerde uygulanır: öncül öncesi giriş kalın ve noktalamasız, kapanış kalın, seçenek harfi normal, olumsuzluk sözcüğü kalın + altı çizili, testte aynı cevap harfi art arda en çok 2.
- Kaynak etiketi (KE1–KE5) her soruda `kaynak` alanında, öğrenci sayfasında basılmaz. Ortaokul ve ilkokulda MEB ders kitabı sayfası görülerek yazılır; görülmediyse `Program <ÖÇ kodu> · <ÖÇ ifadesi> — dayanak`.
- Kapsama tablosu (KP1–KP5) her yeni ÖÇ yazılmadan önce çıkarılır (MEB ders kitabı, MEBİ, OGM Materyal).
- OYSS maddelerinde OY kuralları (OYSS_Yazim_ve_Puanlama_Kurallari.md): ana soru "1.", alt soru "1.1.", görev 2. çoğul emir kipinde ve kalın, her alt soruda TAM PUAN / KISMİ PUAN / SIFIR PUAN; SIFIR PUAN cümlesi: "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
- BK10–BK13 (fotogerçekçi bağlam sahnesi) yalnız kimya 9–12 içindir; bu projede görsel stili "Vektör ders kitabı stili" ve Gemini kuyruğudur.
- Femily çok ajanlı kurul ve Codex kör çözümü bu projede çalıştırılmaz (token kararı, 17.12.2026); tek geçiş yazım + betik denetimi yapılır.

---
name: soru-motoru
description: Maarif modeline uygun, onaylı standartlarla çoktan seçmeli ve açık uçlu (OYSS) soru ve test üretir. Soru Sınıfı (Sınıf1–5) × Soru Türü (T01–T03) × üretim Tipi (Tip1–6) eksenleriyle çalışır; ÖÇ kodu, FBAB/KB etiketi, çeldirici gerekçesi, cevap anahtarı ve dağılım tablosu verir; testi A1–A10 kurallarıyla otomatik denetler. Kullanıcı herhangi bir dersten (pilot kimya; fizik, biyoloji, matematik vb. aktarımla) soru, test, konu testi, tema testi, sarmal test, bağlam sorusu, öncüllü/grafikli/görselli soru, yazılı sorusu ya da "Tip3b ile 3 soru", "KİM.10.1.4'ten 12 soruluk test", "B-10.1.9-04 bağlamıyla soru yaz" gibi bir istek yaptığında bu skill'i kullan — "soru" kelimesi geçmese bile ölçme maddesi yazılacaksa kullan; yalnız bağlam aranıyorsa baglam-motoru yeterlidir.
---

# Soru Motoru

Bu skill, onaylı soru standartlarına göre soru ve test yazar. Kurallar `references/` içindedir; bu dosya iş akışını ve hangi kuralın nerede olduğunu anlatır. Standartlar kullanıcıyla tek tek onaylandı; bu yüzden "daha iyi olur" diye kural esnetme — bir kural uygun değilse çıktıda belirt ve kullanıcıya sor.

## Referanslar (gerektiğinde oku)

| Dosya | Ne zaman |
|---|---|
| `references/Soru_Sinifi_ve_Turu_Standardi.md` | Her istekte: sınıf kuralları (kapsam, soru sayısı), tür (T01–T03) karar sırası, üretim parametreleri (§D) |
| `references/Tip_Katalogu.md` | Tip seçildiğinde: o tipin anatomi, kök kalıpları, seçenek kuralları, kontrol listesi. Tip3 a–l alt biçimleri burada |
| `references/Soru_Tipleri_Yazim_Standardi.md` | Bölüm 0 her soruda geçerli: soru parçaları, zorluk ölçütü (K/O/Z = adım sayısı), çeldirici kaynakları (1–8), dizgi, son kontrol |
| `references/Test_Yapisi_Standardi.md` | Test ya da 6 ve üstü soru istenince: A1–A10 ve test türleri (konu, beceri_baglam, tema, sarmal, deneme, yazili). 5 soruya kadar kısa istekte yalnız A9–A10 |
| `references/Mufredat_ve_MEB_Mantigi.md` | **Her istekte, yazmadan önce:** programın ÖÇ sınırları, MEB tema sonu sorularının mantığı, bağlam kuralları. Programın istemediği hesabı sorma; kullanıcı isterse uyar, aynı konunun hesapsız sorusunu öner |
| `baglam-motoru` skill'i | Kimyada soru yazarken her zaman (4. adım): olayı Bağlam Havuzu'ndan seçer, bağlam kartını verir (BK5–BK9). Buradaki `baglam/` klasörü yalnız o skill kurulu değilse kullanılır |
| `references/Kimya_Ogrenme_Ciktilari.md` | Kimyada ÖÇ ifadesi, süreç bileşenleri (a, b, c…) ve programın açıklaması (Program, Hesap, Sınır satırları): sorunun ölçtüğü şeyi buradan sınırla |
| `references/brans_kimya.json` | Beceri kodları, doğruluk kontrol listesi, bilinen piyasa hataları |
| `references/Brans_Aktarim.md` | Ders kimya değilse: hangi kural aynen, hangisi uyarlanarak taşınır |
| `references/Dizgi_Standardi.md` | PDF/basılı çıktı istenirse: DZ1–DZ12 sayfa kuralları, JSON biçimi, `scripts/ferrum_dizgi.py`, `scripts/cozum_pdf.py` |
| `gorsel-motoru` skill'i | Görselli ya da grafikli soru yazarken (5. adım): onaylı hazır çizimi bulur, çizim verisini verir |
| `references/Gorsel_Standardi.md` | Görsel, grafik ya da tablo çizilecekse (her zaman): GS, GR, TB kuralları; `scripts/grafik.py`, `scripts/model3b.py`. Hep özgün çiz; kalite tabanının altında kalan çizimi yalnız taslak diye göster, onaysız PDF'e koyma |

## İş akışı

1. **İsteği parametrelere çevir** (Standart §D): `ders, sinif_duzeyi, hedef_cikti (ÖÇₙ), soru_sinifi, soru_turu, tip, zorluk, test_turu, soru_sayisi`. Eksik olanı makul varsayılanla doldur ve çıktının başında tek satırda yaz ("Varsayım: Sınıf1, T01, karışık zorluk"). Yalnız hedef ÖÇ belirsizse sor — yanlış ÖÇ'ye yazılmış soru tümden çöptür.
2. **Kapsama tablosunu çıkar** (havuz, konu ya da ÖÇ testi yazılıyorsa; `references/Mufredat_ve_MEB_Mantigi.md` §4 KP1–KP5). ÖÇ'nün MEB, MEBİ ve OGM sorularını listele; yazdığın sorular hepsini karşılasın, biçim çeşitliliğini oradan al.
2b. **Kapsamı sınırla.** ÖÇₙ'nin ifadesini ve süreç bileşenlerini oku. Sonraki çıktılar hiçbir sınıfta sorulmaz; ön bilgi kullanılabilir ama ölçülmez. Aynı temadaki önceki çıktı, hedef çıktı ona dayanıyorsa yalnız ara adım olur. Sınıf2/Sınıf4'te önceki çıktılardan en az biri birleştirilir.
3. **Tip ve kök seç.** Tip kartındaki kök kalıplarından birini kullan. Tip belirtilmemişse ÖÇ'nün beceri fiiline uygun tipi seç (ör. "tahmin" → Tip3c/Tip5, "deney" → Tip6, "karar" → Tip3k).
4. **Bağlamı Bağlam Motoru'ndan al** (kimya). `baglam-motoru` skill'ini çağır, **Besle** adımlarını uygula: bağlam isteyen soruları ayırır, olayı Bağlam Havuzu'ndan seçer, bağlam kartını hazırlar. Kullanıcı bağlamsız istediyse atla. Skill çağrılamıyorsa `<skill>/../baglam-motoru/SKILL.md` dosyasını, o da yoksa `baglam/Baglam_Kurallari.md` dosyasını oku (`<skill>`: bu skill'in klasörü).
5. **Yaz.** Bağlamlı soruyu bağlam kartından yaz. Bağlam işlevsel olmalı (okunmadan çözülemesin); bilgi bağlama, iş köke. Zorluğu metni uzatarak değil adım sayısıyla ayarla. Her çeldirici 0.3'teki bir kaynağa dayansın. Görselli ya da grafikli soruda önce `gorsel-motoru` skill'iyle hazır parça ara, soruyu o çizime göre kur; FeWrite klasörü yoksa (parça kutusu oradadır) görseli Görsel Standardı'na göre kur.
6. **Doğrula.** Bilimsel doğruluğu kendin çöz: tek kesin doğru var mı, sayısal cevap tutuyor mu, gerçek veri (kaynama noktası, yoğunluk) doğru mu? Kimyada `brans_kimya.json → dogruluk_kontrol` listesini uygula. Sonra soruyu bir kez de kimya bilmeyen biri gibi çöz (Yazım Standardı 0.6). Okuduğunu anlayıp dört işlem yapan biri doğru seçeneği kesin buluyorsa soru basılmaz, yeniden yaz. Ölçüt: yalnız tablo ya da grafik okuma, dört işlem, sağduyu ya da cevabın metinde yazması.
7. **Test ise denetle** (test adı verilmeden istenen 5 soruya kadar soruda çalıştırma; etiket ve anahtar yeter). Soruları JSON'a dök ve çalıştır:
   ```bash
   python3 <skill>/scripts/test_denetle.py sorular.json --mod test   # öğretmen sayı ya da Tip verdiyse --ogretmen
   ```
   ✗ varsa düzelt: harf dengesi için seçenekleri karıştır ama sayısal sıra (küçükten büyüğe) ve öncül sırası (tekler → ikililer → üçlü) bozulmaz; bozulacaksa soru sırasını değiştir. Script yoksa A1–A8'i elle say.
8. **Çıktıyı ver** (aşağıdaki biçim).

## Çıktı biçimi

Her soru:

```
**<no>.** <bağlam / uyaran>
**<öncül öncesi giriş>**   (öncüllüyse; kalın, noktalamasız: "Buna göre", "… ile ilgili")
<öncüller varsa I. II. III.>
**<kök>**            (olumsuzluğu taşıyan sözcük kalın + altı çizili)
A) …  B) …  C) …
     D) …  E) …
```

Ardından (öğrenciye gösterilmeyen bölüm):

| S | ÖÇ | FBAB/KB | Sınıf | Tür | Tip | Zorluk | Cevap | Kaynak (KE) | Çözüm ve çeldirici kaynakları |
|---|---|---|---|---|---|---|---|---|---|

**Kaynak (KE1–KE5):** her soruya öğretmen etiketi; öğrenci sayfasında basılmaz. Yalnız MEB, MEBİ, OGM Materyal ya da program anılır; piyasa yayını ve Ferrum asla (esinlenilse de). Biçim: `MEB 9 s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · Ölçme ve Değerlendirme 15 — benzeri`. Sayfa basılı numaradır ve görülerek yazılır; karşılık yoksa etiket boş kalmaz, "karşılığı yok" yazılmaz; programdaki dayanak yazılır: `Program KİM.x.y.z <alt madde> · <sorunun neden bu konuda olduğunu gösteren alt madde içeriği> — dayanak`. JSON'da `kaynak` alanı.

Bağlamlı soru varsa tablonun altına tek satır (BK9): `Bağlam: 3 → B-10.1.9-05 · 8–9 → B-10.1.9-07 · 6 → banka dışı`. Testlerde en sona denetim satırı: harf dağılımı, olumsuz/öncüllü/hesap oranları, Tip sayısı, zorluk K/O/Z.

Sınıf5 (OYSS) sorularında seçenek yoktur; bağlam + alt maddeler + puanlama anahtarı (kısmi puan ölçütüyle) + ÖÇ–Soru–Beceri tablosu verilir. Yazım ve puanlama kuralları (OY-* kodları; kalın yönerge, X.Y. alt soru, TAM/KISMİ/SIFIR PUAN biçimi): `references/OYSS_Yazim_ve_Puanlama_Kurallari.md`.

## Dizgi kısa notları
Hâl belirteçleri `(g) (s) (k) (suda)`, tersinir `⇄`, ondalık virgül `0,25`, `6,02 × 10²³`; atom kütleleri kökle aynı satırda parantezle `(H: 1, C: 12)`; seçenekler 5 tane (LGS profilinde 4).

## ÖSYM dizgisi (13.12.2026)
Her soruda `references/Soru_Tipleri_Yazim_Standardi.md` §0.7 (ÖY kuralları, ÖSYM TYT 2018–2026, çelişkide 2026 esas) uygulanır. Özet:
- **Seçenek harfi normal** (`A)` kalın değil) (ÖY-S1).
- **Öncüllü soruda giriş ve kapanış kalın** (ÖY-K1, K2). Veri: `on` → `ks2` (öncül öncesi giriş) → `onc` → `ks` (kapanış). Girişi `on` sonuna yazma, `ks2`'ye yaz.
- **Giriş noktalamasız, "Buna göre" virgülsüz** (ÖY-K3, K4, G4): "Buna göre", "Kimyanın alt disiplinleriyle ilgili".
- **Olumsuzluk:** olumsuzluğu taşıyan sözcük kalın + altı çizili, yüklem dışı "olmadığı" dahil; soru işareti çizilmez. "yanlış kullanılmıştır / yanlışlık yapılmıştır", "kesinlikle" ve olumlu vurgu çizilmez (ÖY-V1–V4).
- **Dört dizilim** (ÖY-S2, S5): tek satır 5'li (kısa sayı, Roma rakamı) · 3+2, D–E kaydırmalı (Yalnız I …) · 2+2+1, E ortada (terim, isim öbeği, grafik) · tek sütun (cümle, tablo).
- **Öncül noktalaması** (ÖY-G3): cümle öncül büyük harf + nokta; öbek öncül küçük harf + virgül, sonuncusu noktalamasız.
- **Kapanış adı** öncül türünü söyler: yargılarından / ifadelerinden / niceliklerinden / yorumlarından / sıralamalarından / eylemlerinden / değişkenlerinden hangileri … (ÖY-K6).
- **Yan cümle seçeneği** ("…masına", "…diğine") büyük harfle başlar, noktasız (ÖY-S4).
- **Fen şekil etiketi** şeklin altında ortalı "1. düzenek", "1. kap"; "Şekil" yazılmaz (ÖY-T3).
- **Veri tablosu** başlığı normal, krem zemin (#FEF4DA); tablo seçeneğinde başlık normal + altı çizili (ÖY-T1, T2).
- **Cevap harfi** art arda en çok 2 (ÖY-C2, A2); harf dengesi A1 (ÖY-C1).

## Kimya dışı dersler
Önce `Brans_Aktarim.md`'yi oku. O dersin profili yoksa kuralları aktarımla uygula ve her sorunun künyesine **"aktarım (🟡)"** yaz: bu, kuralın o dersin örnekleriyle henüz sınanmadığını gösterir. Dersin ÖÇ'lerini kullanıcıdan ya da programdan al; ÖÇ uydurma.

## Test kitabı ve dağılım
Soru bankası, fasikül, kitap planı ya da 12'den uzun test isteniyorsa `test-motoru` skill'ini öner. Kısa testte soru dağılımını elle uydurma: `python3 <skill>/scripts/test_plan.py --tur ogrenme --n <soru> --oc <KİM.x.y.z>` (yalnız sayı verildiyse, otomatik) ya da `--secim "Tip5a:3,set:0"` (öğretmen sayı verdiyse; kalanı otomatik dolar, oran ihlali "⚠ öğretmen tercihi" yazılır). Planlayıcı `? …` satırı yazıp durursa onu öğretmene sor; cevap gelmeden soru yazma.

## Öğrenme
Kullanıcı yeni kaynak getirir ya da bir kuralın değişmesini isterse kuralı burada değiştirme; `motorlari-egit` skill'inin akışına yönlendir (öğrenme raporu → onay).

## PDF ve dizgi
Kullanıcı PDF, basılı test ya da "dizgi" isterse Ferrum şablonunu kullan; tasarımı yeniden kurma. `references/Dizgi_Standardi.md`'yi oku, soruları JSON'a yaz (örnek: `scripts/dizgi_ornek_ogrenme.json`), sonra:
```bash
python3 <skill>/scripts/ferrum_dizgi.py test.json Test.pdf
```
Bağlam seti ya sağ sütunun tamamı (2 soru) ya da tam sayfadır (4–6 soru). Betik taşma (✗) gösterirse soruları taşı ya da sayıyı 1–2 değiştir, A1–A10'u yeniden denetle. Basılan PDF'yi teslim etmeden `denetim-motoru` skill'iyle denetle.

**Yazılı (Sınıf5) PDF'i** aynı betikle basılır: soruda seçenek yoktur, puan ve cevap alanı vardır. Puanlama anahtarı ve ÖÇ–Soru–Beceri tablosu `ogretmen` alanına yazılır, ayrı `_Ogretmen.pdf` dosyasına çıkar (örnek: `scripts/dizgi_ornek_yazili.json`).

**Çözümlü PDF** istenirse (çözümlü test, çözüm sayfası, çözüm kitapçığı) onaylı DZ11 tasarımını kullan: kareli kutu, mavi el yazısı, yuvarlak içinde doğru seçenek. Her soruya öğrenci diliyle 2–3 kısa `coz_adim` yaz, sonra:
```bash
python3 <skill>/scripts/cozum_pdf.py test.json Test_Cozumlu.pdf
```

## Yeni skill (FeWrite 15.12.2026) ile birlikte uygulama (Mert onayı 17.12.2026)
- Varsayılan kural seti FeWrite 15.12.2026 paketidir; yukarıdaki SİTE SORULARI kuralları onun üstünde geçerlidir.
- ÖSYM dizgisi (Soru_Tipleri_Yazim_Standardi.md §0.7, ÖY kuralları) bütün derslerde uygulanır: öncül öncesi giriş kalın ve noktalamasız, kapanış kalın, seçenek harfi normal, olumsuzluk sözcüğü kalın + altı çizili, testte aynı cevap harfi art arda en çok 2.
- Kaynak etiketi (KE1–KE5) her soruda `kaynak` alanında, öğrenci sayfasında basılmaz. Ortaokul ve ilkokulda MEB ders kitabı sayfası görülerek yazılır; görülmediyse `Program <ÖÇ kodu> · <ÖÇ ifadesi> — dayanak`.
- Kapsama tablosu (KP1–KP5) her yeni ÖÇ yazılmadan önce çıkarılır (MEB ders kitabı, MEBİ, OGM Materyal).
- OYSS maddelerinde OY kuralları (OYSS_Yazim_ve_Puanlama_Kurallari.md): ana soru "1.", alt soru "1.1.", görev 2. çoğul emir kipinde ve kalın, her alt soruda TAM PUAN / KISMİ PUAN / SIFIR PUAN; SIFIR PUAN cümlesi: "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
- BK10–BK13 (fotogerçekçi bağlam sahnesi) yalnız kimya 9–12 içindir; bu projede görsel stili "Vektör ders kitabı stili" ve Gemini kuyruğudur.
- Femily çok ajanlı kurul ve Codex kör çözümü bu projede çalıştırılmaz (token kararı, 17.12.2026); tek geçiş yazım + betik denetimi yapılır.

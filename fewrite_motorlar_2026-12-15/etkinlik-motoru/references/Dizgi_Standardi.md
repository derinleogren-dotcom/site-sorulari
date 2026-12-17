# Ferrum Dizgi Standardı

**Durum:** ✅ onaylı (07.12.2026) · sürüm 1.2 · ÖSYM dizgisi (§5, ÖY kuralları) eklendi 13.12.2026, 2. turda araç durumu, `ks2` alanı ve `c: 2` kuralı güncellendi (13.12.2026) · Araçlar: `ferrum_dizgi.py` (test, deneme, yazılı, etkinlik), `cozum_pdf.py` (çözümlü test) · Örnekler (motorun `scripts` klasöründe hangisi varsa): `dizgi_ornek_ogrenme.json`, `dizgi_ornek_beceri.json`, `dizgi_ornek_yazili.json`, `dizgi_ornek_etkinlik.json`

Testin, denemenin, yazılının ve etkinliğin basılı görünümü buradan çıkar. Tasarımı elle yeniden kurma: içeriği JSON'a yaz, betiği çalıştır.

## 1. Sayfa kuralları (DZ)

| Kod | Kural |
|---|---|
| **DZ1** | A4, iki sütun, 9 pt Arial, iki yana yaslı, Türkçe heceleme. Yazılı ve etkinlik tek sütun, 10 pt. Üst başlık ve alt bilgi ile sorular arasında ferah boşluk kalır. |
| **DZ2** | **Başlık:** kırmızı-beyaz Fe cam kapsülü. Kırmızı yarıda "Test n" (denemede "Deneme n", yazılıda "Yazılı n", etkinlikte "Etkinlik n"), beyaz yarıda konu (en çok 30 harf); yanında test türü ve ÖÇ kodu (kısa yazılır: KİM.9.1.3–9.1.8). Tek sayfada solda, çift sayfada sağda. |
| **DZ3** | Başlık ve etiketlerde her kelimenin ilk harfi büyük, kalanı küçük. Tamamı büyük harfli başlık yok. |
| **DZ4** | **Kenarlar:** gerçek moleküllerin çizgi-bağ formülleri (serotonin, dopamin, adrenalin, aspirin, kafein, parasetamol, vanilin, mentol). |
| **DZ5** | **Orta çizgi:** tek yazı "Ferrum Yayınları". Logo ve filigran yok. |
| **DZ6** | **Alt bilgi:** solda "www.ferrumone.com'dan ücretsiz üretilmiştir.", ortada erlenmayer içinde sayfa numarası, sağda ferrumone'a giden tıklanır QR ("Daha fazlası için dokun ya da okut"). |
| **DZ7** | Testte cevap anahtarı son sayfanın altında küçük tablo. **Denemede (DTür1–4) ve TYT/AYT kitabında öğrenci sayfasına anahtar basılmaz;** öğretmen sayfasında ya da kitap sonundadır (denemede kendiliğinden, `"anahtar": true` yazılsa da; kitapta `"anahtar": false`). |
| **DZ8** | **Bağlam seti ya sayfanın sağ sütununun tamamıdır ya da tam sayfadır.** Başka yerleşim yok. Sağ sütun: görsel + metin + 2 soru. Tam sayfa: üstte bağlam, altında 4–6 soru. Yere göre soru sayısı artırılır ya da azaltılır. |
| **DZ9** | Set üstünde "Bağlam Kur" yazmaz; yalnız "8 ve 9. soruları aşağıdaki bilgilere göre cevaplayınız." yazar (betik ekler). |
| **DZ10** | Sütun taşmaz, sıkışmaz. Sayfa dengesi için soru sayısı 1–2 değişebilir (ör. 10 yerine 9); değişince A1–A10 yeniden denetlenir. **Denemede sayı değişmez (D1):** soru taşınır ya da sayfa eklenir. |
| **DZ11** | **Çözüm sayfası** (çözümlü çıktıda test sayfalarının ardından): üstte Ferrum One logosu, pembe noktalar ve "10. SINIF KİMYA" etiketi; kırmızı "Konu - Çözüm" başlığı, altında ÖÇ kodu, test ve soru numaraları. Soru, görseli ve seçenekleriyle yeniden verilir; altında **kareli çözüm kutusu** bulunur. Çözüm **mavi el yazısıdır** (Bradley Hand, 12,5 pt), doğru seçenek mavi kalemle yuvarlak içine alınır, son satır "Cevap: D". Sayfada çoğunlukla iki soru, sığmazsa bir soru. DZ3'ün büyük harf kuralı yalnız bu sınıf etiketinde uygulanmaz. |
| **DZ12** | **Yazılı ve etkinlik:** üstte ad, sınıf, numara satırı (yazılıda puan da). Soru ya da görevin altında çizgili, kareli ya da boş cevap alanı. Cevaplar, puanlama anahtarı ve dağılım tablosu öğrenci sayfasına girmez; ayrı **öğretmen sayfası** dosyasına basılır. Denemede kapak ve optik form istenirse ayrı sayfadır. |

## 2. JSON biçimi

```json
{"tur": "TTür1", "no": 1, "baslik": "Gaz Yasaları", "kod": "KİM.10.1.9", "ilk_sayfa": 1, "anahtar": true,
 "sayfalar": [
   {"sol": [1,2,3], "sag": [4,5]},
   {"sol": [6,7], "baglam": "dalis", "yer": "sag"}],
 "baglamlar": {"dalis": {"sorular": [8,9], "gorsel": "<svg …>", "metin": "<p>…</p>", "banka": "B-10.1.9-07"}},
 "sorular": [{"no": 1, "gv": "<p>…</p>", "ks2": "Buna göre", "onculler": ["…","…","…"], "kok": "…", "sec": ["…×5"], "cevap": "D", "c": 3,
   "tip": "Tip3g", "zorluk": "K", "uyaran": "yok", "onculu": true, "olumsuz": false, "hesap": false, "oc": "KİM.10.1.9"}]}
```

- `tur`: TTür1–5, DTür1–4 ya da ESınıf1–6; kapsülün yanındaki adı belirler. `tur_adi` o adı değiştirir: tema testinde `"tur": "TTür3", "tur_adi": "Tema Testi"` (yazılmazsa "Bölüm Testi" çıkar). `kapsul`: "Test 1" yerine başka yazı.
- `sayfalar[].yer`: `sag` (set soruları sağ sütuna kendiliğinden gelir, `sag` yazılmaz) ya da `tam` (`sol`+`sag` = set soruları).
- `gv`: uyaran (metin, tablo `<table class="ft">` (`grafik.py` üretir; soru ve bağlam sahnesinde ince düz siyah çerçeveli, köşesiz basılır, ÖY-T2; öğretmen/cevap tablosu `ft cvt` Ferrum renginde kalır), görsel `<svg class="g" style="max-width:70mm">`). `onculler` ayrı verilir. **`ks2` (isteğe bağlı):** öncül öncesi giriş ("Buna göre", "… ile ilgili"); betik kalın basar (`<p class="kok ks2">`), öncüllerin hemen üstüne. Giriş **noktalamasızdır** ve `gv`'nin sonuna kalın yazılmaz, `ks2`'ye yazılır; kapanış (`kok`) da kalındır (ÖY-K1, K2, G4). Sıra: `gv` (gövde, normal) → `ks2` → `onculler` → `kok`. Eski dosyalarda `gv` sonundaki `<p><b>…</b></p>` girişi de doğru basılır. *ÖSYM 2026'ya göre güncellendi (13.12.2026); `ks2` 2. turda eklendi.*
- **Resim dosyası** JSON ile aynı klasörde durur, sayfaya gömülür. Sahnede `"gorsel": {"dosya": "valf.jpg", "etiketler": [[620, 880, "Valf"]]}` (etiketin yeri resmin pikseliyle), soruda `<img class="g" style="max-width:70mm" src="valf.jpg">`.
- `c` seçenek düzeni: 5 = tek satır (kısa sayı) · 3 = 3+2 (öncüllü, orta) · 2 = 2+2+1 (1–3 sözcüklük terim, isim öbeği, grafik/görsel; **E ortada**) · 1 = alt alta (uzun). **5 seçenekli metin sorusunda `c: 2` → 2+2+1, E ortada**; grafikli/görselli seçenek `c` 2 ya da 3 olsa da 2+2+1 basılır (ÖY-S2, T4). *ÖSYM 2026'ya göre güncellendi (13.12.2026); 2. turda `ferrum_dizgi.py` buna göre düzeltildi (`c: 2` + 5 metin seçeneği → `r4`, 5. seçenek ortalı).* Çok sütunlu seçenek: `"a|b|c"`, sütun adları `sutun`.
- Olumsuz kelime `<u>yanlıştır</u>` (yalnız olumsuzluğu taşıyan sözcük; "yanlış kullanılmıştır", "kesinlikle" çizilmez: ÖY-V1–V3); not `<span class="n">(…)</span>`; alt simge `<sub>`.
- **Çözümlü çıktı:** her soruya `coz_adim` (2–3 kısa adım), teste `cozum_sayfalari` (ör. `[[1,2],[3,4],[5,6],[7],[8,9]]`; yazılmazsa sayfa başına bir soru). Sınıf etiketi koddan çıkar; gerekirse `sinif` ve `ders` ("FİZİK") yazılır. Adımlar öğrenci diliyledir: öncüllüde "I. doğru: …", eşleştirmede "1 → b: …". Çeldirici analizi ve öğretmen notu buraya yazılmaz.
- **Öğretmen sayfası** ayrı `…_Ogretmen.pdf` dosyasına basılır; içindekiler öğrenci sayfasına girmez.
  - `"ogretmen": true` → soru sayısı, süre (`"sure": "20 dk"`) ve zorluk; cevap anahtarı; dağılım tablosu (soruda `tema`, `konu`, `oc`, `beceri`, `sinif`, `tip`, `zorluk` varsa girer); bağlam satırı (soruda ya da sette `banka` varsa); denemede karne; soruda `coz` (çözüm ve çeldiriciler) varsa ayrı sayfada çözümler.
  - Liste verilirse her öge bir sayfadır: `[["<h2>Puanlama Anahtarı</h2>", "<div><h3>1.1 (4 puan)</h3><p>…</p></div>", "@dagilim"]]`. Hazır parçalar: `"@kunye"`, `"@anahtar"`, `"@dagilim"`, `"@baglam"`, `"@karne"`, `"@cozum"`. **Yazılıda ve etkinlikte liste yazılır** (puanlama anahtarı, öğretmen sürümü).
- **Yazılı ve etkinlik (açık uçlu):** sayfa `{"tek": [...]}` ile tek sütun olur; içine soru numarası, hazır HTML ya da `{"gorsel": …, "metin": "<p>…</p>"}` (sahne) yazılır. Soruda `sec` yoktur: `kok`, `puan` (yazılıda), `bosluk` (cevap alanı: `24` = 24 mm çizgili, `"kareli 40"`, `"kutu 40"`), `alan` (başlıklı boş tablo gibi hazır HTML; boş tabloda `class="ft cvt"`). Alt maddeler `alt: [{"kok", "puan", "bosluk"}, …]` yazılır, 1.1, 1.2 diye numaralanır; a), b) parçaları `parca`. Alt maddenin de kendi `gv`, `onculler` ve `alt` alanı olabilir (2.1.1, 2.1.2). Sayfaya sığmayan soru bölünür: `{"soru": 1, "alt": [3,4]}`.
- Etkinlikte `kunye`: `{"Amaç": "…", "Süre": "10 dk", "Çalışma": "Bireysel"}`; yönerge `<div class="yng"><b>Yönerge</b><ol><li>…</li></ol></div>`, güvenlik `<div class="gvn">`.
- **Deneme ekleri (istenirse):** `sayfalar` listesine `{"kapak": {"baslik": "…", "satirlar": ["13 soru · 15 dakika"], "yonerge": ["…"]}}` ve `{"optik": true}`.
- Aynı dosya `test_denetle.py` ile de denetlenir (yazılıda puan toplamına bakar; etkinlikte çalıştırılmaz).

## 3. İş akışı

1. Soruları JSON'a yaz; 1. sayfa çoğunlukla 5 soru (3+2), 2. sayfa 2 soru + sağ sütun bağlamı.
2. `python3 <skill>/scripts/test_denetle.py test.json` (denemede `--mod konu|deneme|gis`)
3. `python3 <skill>/scripts/ferrum_dizgi.py test.json Test.pdf` — sütun başına boş mm yazar. ✗ taşma, ⚠ çok boş: soru taşı, azalt ya da ekle (denemede azaltma, sayfa ekle), yeniden bas.
4. Sayfaları gözle denetle (görsel, seçenek hizası), sonra PDF'yi ver.
5. Çözümlü istenirse: `python3 <skill>/scripts/cozum_pdf.py test.json Test_Cozumlu.pdf`. ✗ taşma derse `cozum_sayfalari` alanında soruları ayır.

Chrome yoksa betik HTML bırakır; tarayıcıdan PDF yazdırılır. Korumalı alanda Chrome açılmazsa kullanıcıdan izin iste.

## 4. Görsel çizimi
`Gorsel_Standardi.md` (GS1–GS6; grafikte GR1–GR8, tabloda TB1–TB7) uygulanır: kalite Orbital 1. Aşama Deneme'nin altına düşmez, çizim her zaman özgündür. Soru içindeki veri tablosunun çerçevesi ÖY-T2'ye uyar: ince (≈0,5 pt / 0,2 mm) düz siyah (#000), köşesiz; başlık satırı krem (#FEF4DA) ve normal ağırlık, gövde beyaz. Öğretmen/cevap (`.cvt`), künye ve uygulama arayüzü tabloları Ferrum renginde kalır (kullanıcı kararı 14.12.2026).

## 5. ÖSYM dizgisi (ÖY kuralları, 13.12.2026)

Kaynak: `OSYM_Yazim_ve_Dizgi_Kurallari.md` (ÖSYM TYT 2018–2026; çelişkide 2026 esas). Yazım tarafı `Soru_Tipleri_Yazim_Standardi.md` §0.7'dedir; burada basılı görünüm vardır. Sayfa kimliği (DZ2–DZ6) Ferrum'undur; ÖSYM üst/alt bilgisi (ÖY-D3) uygulanmaz.

| Kod | Kural | Araç durumu |
|---|---|---|
| **ÖY-S1** | Seçenek harfi "A)" ve seçenek metni **normal** ağırlıkta; harf kalın basılmaz. | Uyuyor (`ferrum_dizgi.py`; `app.html` `.secenek .h`, `table.iki td.h` 400: 1. tur). |
| **ÖY-K1, K2** | Kök kalın ve düz; soru işareti de kalın. Öncüllü soruda öncül öncesi giriş (`ks2`) ve kapanış (`ks`) **ikisi de kalın**; öncül numarası ve metni normal. | Uyuyor (`app.html` `ks2` → `<p class="kok">`; `ferrum_dizgi.py` `ks2` alanı kalın: 1. tur). Veride 105 giriş `on`'dan `ks2`'ye taşındı; `ks2`'siz öncüllü 25 soru kaldı. |
| **ÖY-K3, K4, G4** | Öncül girişi noktalamasız, "Buna göre" virgülsüz. ~~"… ile ilgili,"~~ *ÖSYM 2026'ya göre güncellendi (13.12.2026).* | Uyuyor (veri, 1. tur: 1.497 `ks2` virgülsüz; standart ve örnek JSON'lar 2. tur). |
| **ÖY-K5** | Çözüm verisi kökten sonra parantezde, normal ağırlıkta (`<span class="n">`). | Uyuyor. |
| **ÖY-G1** | Öncül numarası "I." normal, **sola hizalı** (I., II., III. aynı sütundan başlar), metinler ortak hizada; taşan satır asılı girintili. *2. turda düzeltildi (2026 s41).* | Uyuyor (`.on>div` 5,5 mm + 1fr ızgara). |
| **ÖY-G6** | Bağlam seti yönergesi kalın, kalın (~2 pt) siyah düz çerçeveli, keskin köşeli kutuda; numara "NN - NN.". DZ9 metni korunur. | Uyuyor (`ferrum_dizgi.py` `.yon` 0,7 mm siyah düz çerçeve, keskin köşe; "NN - NN.": 1. tur). |
| **ÖY-S2, S5** | Dört dizilim: tek satır 5'li (`c: 5`), 3+2 D–E kaydırmalı (`c: 3`), 2+2+1 E ortada (`c: 2`), tek sütun (`c: 1`; uzun seçenekler arası ~1 satır). Taşan seçenek asılı girintili. | Uyuyor (`ferrum_dizgi.py` `r4` 5. seçenek ortalı: 1. tur; `c: 2` + 5 metin seçeneği → 2+2+1: 2. tur. `app.html` `s5`, `s32`, `s221`, `s1` ve asılı girinti: 1. tur). |
| **ÖY-T1** | Tablo biçimli seçenekte sütun başlıkları normal, altı çizili, çerçevesiz; harf sütununa başlık yok. | Uyuyor (`ferrum_dizgi.py` `.fs th` normal; `app.html` `table.iki th` 400: 1. tur). |
| **ÖY-T2** | Soru içindeki veri tablosu (soru gövdesi ve bağlam sahnesi) tam çerçeveli: **ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çizgi, köşesiz**; hücreler ortalı; başlık satırı **normal** ağırlıkta, **krem zemin #FEF4DA**, gövde beyaz. Öğretmen/cevap tabloları (`.cvt`), künye ve uygulama arayüzü tabloları **Ferrum renginde** kalır. ~~Kalın başlık, pembe zemin~~ *ÖSYM 2026'ya göre güncellendi (13.12.2026); çerçeve: kullanıcı kararı 14.12.2026 (K2).* | Başlık uyuyor (`app.html` `table.tb th` 400, `thead th` #FEF4DA; `ferrum_dizgi.py` `.ft`/`.t` başlığı normal, #FEF4DA: 1. tur, cevap tablosu dışı ayrımı 2. tur). Çerçeve: `ferrum_dizgi.py` `:is(.q,.bt) table:is(.t,.ft):not(.cvt)` 0,5 pt #000, köşe 0 (3. tur); `app.html` `table.tb` .5pt düz #000, köşe 0 (3. tur); OYSS öğretmen anahtarı `.oyss-anahtar table.tb` Ferrum renginde (K2 istisnası). **Uyuyor.** |
| **ÖY-T3** | Fen şekli giriş ile kök arasında ortalı; "Şekil" yazılmaz, etiket şeklin altında ortalı: "1. düzenek", "1. kap". | Yazımla sağlanır. |
| **ÖY-T4** | Görsel/grafik seçenek 2+2+1, E ortada; harf görselin sol üstünde, çerçevenin dışında. | Uyuyor (`r4` 5. seçenek ortalı: 1. tur). |
| **ÖY-V1, V2** | Olumsuzluğu taşıyan sözcük kalın + altı çizili (`<u>`), soru işareti çizgisiz; olumlu yüklemli "yanlış kullanılmıştır" çizilmez. "hatalıdır" çizilir (ÖY-V1; kullanıcı kararı 14.12.2026), V2 istisnası değildir. | Uyuyor (veri, 1. tur: 19 kök işaretlendi; 2. tur: 43 kök düzeltildi). 3. tur (T16, K1): 3 "hatalıdır" kökü çizildi (`9-3-4/447`, `9-3-5/533`, `10-2-3/330`). |
| **ÖY-B1–B3** | Alt simge `<sub>`, yük `<sup>` (rakam önce), sayı-boşluk-birim, tepkime ayrı satırda girintili. | Uyuyor. |
| **ÖY-D1, D2** | Soru numarası kalın, sola asılı; iki sütun; soru sütunlar arasında bölünmez (DZ1, DZ10). | Uyuyor. |

"Araç durumu" sütunu 2. turda güncellendi (13.12.2026); 3. turda (14.12.2026) K1 "hatalıdır" ve K2 tablo çerçevesi kararları işlendi: §8 sıra 1–6'daki araç işleri 1. turda yapıldı, `c: 2` düzeni 2. turda. Çıktı PDF'i yine gözle denetlenir (iş akışı 4). Ayrıntı: `OSYM_Yazim_ve_Dizgi_Kurallari.md` "Uygulama sonucu".

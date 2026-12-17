# Kademe Kalite Standardı (KK)

Kullanıcı kararı, 10.12.2026: "Ortaokul ve ilkokul soru tarzları için de skill oluştur; hatta ve YKS'de yaptığımız gibi." Ardından: "Soru dağılımı, görsel, grafik ve tablo dağılımları onlara özel olsun. MEB nasıl yaptıysa sen de ona göre oranla."

Bu standart, Hat Kalite Standardı'nı (HK1–HK7) ilkokula ve ortaokula taşır. Kalite tabanı aynıdır:
- gerçek alt ve üst indis;
- Ferrum tablo dizgisi;
- işlevsel ve özgün görsel;
- kör çözüm;
- yalnız Ferrum dizgisiyle baskı.

Dağılım ise kademeye özeldir. Oranlar YKS'den ya da hatlardan kopyalanmaz. MEB'in kendi sorularından sayılır: LGS kitapçıkları, ortak sınavlar, kazanım kavrama testleri, ABİDE ve Maarif modeli programlarının ölçme önerileri. Sayılar, kaynakları ve sayılan ile tahmin olanın ayrımı kademe profillerindedir:
- `standart/brans/ortaokul/Kademe_Profili.md` ve `kademe.json`;
- `standart/brans/ilkokul/Kademe_Profili.md` ve `kademe.json`.

Motorlar: `skills/ortaokul-motoru`, `skills/ilkokul-motoru`. Ölçen araç: `standart/araclar/kademe.py`. Baskı: `standart/araclar/kademe_baski.py`.

## Biçim

Set klasörü: `<kademe>/<ders_kod>/<sınıf>_<Ad>/sorular.json`, görseller `gorseller/<no>.svg`.

| Alan | Değer |
|---|---|
| Set: `kademe`, `ders`, `ders_kod`, `sinif`, `program`, `baslik`, `sinav_profili` | `program`: `maarif` ya da `2018`; `sinav_profili`: `LGS`, `ortak sınav`, `ABİDE`, `okul` |
| `ogrenme_ciktisi` | Maarif sınıflarında öğrenme çıktısı, 2018 sınıflarında kazanım kodu ve ifadesi |
| `uyaran` | Ana uyaran, tek değer: `resim`, `şema`, `grafik`, `tablo`, `metin`, `belge`, `yok` |
| `uyaranlar` | Ek uyaranlar (liste) |
| `baglam` | `true`: karakterli ya da gündelik hayat durumu |
| `kok_tipi` | `olumlu`, `olumsuz`, `öncüllü`, `eşleştirme`, `sıralama`, `görsel seçenek` |
| `tablo`, `cizim`, `gorsel` | HK2 ve HK3 ile aynı |
| `belge` | Afiş, ilan, etiket: `{"tur": "afiş", "baslik": "…", "satirlar": ["…"]}`; diyalog: `satirlar: [["Ada", "Hello…"]]`; görüş kartları: `kartlar: [{"ad": "Mert", "metin": "…"}]`. Çerçeveli kutu olarak basılır; çizim gerekmez. |
| `tur`, `beklenen`, `puan`, `parts` | Açık uçlu madde (`tur: "açık uçlu"`): beklenen cevap ve puan; alt maddeler `parts: [{"label": "a", "kok", "beklenen", "puan"}]` |
| `secenekler`, `cevap` | Sayısı kademe profilindedir |
| `ilke`, `veri`, `sonuc`, `celdiriciler` | DZ11 çözüm biçimi |
| `surum` | Metin, görsel ya da cevap değişince 1 artar |

Uyaran sözlüğü:
- **resim:** nesne, kişi, sahne ya da durum çizimi.
- **şema:** diyagram, harita, model, deney düzeneği, sayı doğrusu, geometrik şekil, zaman şeridi.
- **grafik:** sütun, çizgi, daire ya da şekil grafiği.
- **tablo:** veri tablosu (`tablo` alanı).
- **metin:** paragraf, şiir ya da bilgi metni.
- **belge:** afiş, ilan, diyalog, mesaj, bilet, menü, takvim, e-posta.
- **yok:** yalnız kök.

`resim`, `şema` ve `grafik` görselli sayılır.

## KK1 · Dizgi

HK1 aynen geçerlidir:
- `<sub>` ve `<sup>`, ya da Unicode indis kullanılır (cm², 10⁻³, H₂O).
- Eksi işareti `−`, çarpma `×`, bölme `÷`.
- LaTeX ve `^` kullanılmaz.

Ek olarak:
- Matematikte kesir `a/b` ya da `<sup>a</sup>⁄<sub>b</sub>` yazılır.
- Ondalık ayırıcı virgüldür. Binlik ayracı boşluktur (12 500).
- Olumsuz ve vurgulu kök sözü altı çizili yazılır: `<u>değildir</u>`, `<u>ulaşılamaz</u>`.
- İngilizce: LGS ve ortaokulda kök, metin ve seçenekler İngilizcedir; olumsuz söz büyük harfle ve altı çizili yazılır (`<u>NOT</u>`) [LGS sayımı]. İlkokul 2–3'te kısa Türkçe yönerge kullanılabilir.

## KK2 · Tablo

HK2 aynen geçerlidir: tablo `tablo` alanına yazılır, metnin içine konmaz, birim başlık hücresinde durur.

İlkokulda en çok 4 sütun ve 5 satır kullanılır. Tablo hücresine resim gerekiyorsa soru `şema` olur ve tablo çizimin içine alınır.

## KK3 · Görsel

HK3 aynen geçerlidir. Soruyu yazan `cizim` isteğini yazar. Çizimi Codex yapar. Sütun ve çizgi grafiğini `kademe.py grafik` `grafik.py` ile çizer.

Görsel işlevseldir: görmeden çözülen soru görselli sayılmaz.

İlkokulda resim büyük ve sadedir:
- tek sahne;
- en çok 6 nesne;
- etiket 12 pt ve üstü;
- renk tek başına bilgi taşımaz: renk farkı şekil ya da etiketle desteklenir.

Görsel seçenekli soruda dört (ilkokul 1–3'te üç) küçük çizim istenir: `cizim.secenekler` = {"A": {"tarif": "…"}}.

## KK4 · Dağılım: kaynaktan çıkan kademe oranı

Oranlar ders × sınıf bazındadır ve kademe profilinin §2 tablosundadır. `kademe.json` bunların ölçülebilen tabanıdır:
- `secenek`: seçenek sayısı;
- `gorsel_en_az`: görselli soru yüzdesi;
- `veri_en_az`: görselli ve tablolu soru yüzdesi;
- `uyaransiz_en_cok`: uyaransız soru yüzdesi;
- `kelime_ort_en_cok`, `kelime_en_cok`: kök, metin ve tablo kelimesi;
- `baglam_en_az`: bağlamlı soru yüzdesi;
- `olumsuz_en_cok`: olumsuz kök yüzdesi.

İki ölçü vardır:
- **Ders seti (mini test, kazanım testi, ünite testi)** öğretir. Görsel, gerçek sınavdakinden en çok 15 puan bol olabilir. `kademe.json` bu setin tabanıdır.
- **Deneme ve sınav** (LGS denemesi, ortak sınav hazırlığı) gerçek sınava benzer. Payı profilin "gerçek" sütunundan ±10 puan sapar.

Görsel oranını tutturmak için sözel soru süslenmez. Soru görselden okunacak biçimde yeniden yazılır (HK7).

## KK5 · Dil ve okuma yükü

- Kelime sınırı ve cümle uzunluğu sınıfa göredir (profil §2).
- Zorluk metni uzatarak değil adım sayısıyla artırılır.
- Terim yalnız programda geçtiği sınıftan itibaren kullanılır.
- LGS sözel ve sayısal kitapçık dili örnek alınır: "Buna göre", "… verilenlerden hangisidir?" kalıpları.
- İlkokul 1–2. sınıfta:
  - tek yargılı kısa cümle;
  - öncüllü soru yok;
  - olumsuz kök yok.
- 3–4. sınıfta olumsuz kök yalnız profil izin veriyorsa kullanılır.

## KK6 · Baskı

PDF yalnız `kademe_baski.py` ile çıkar. Bu araç `hat_baski.py`'nin Ferrum dizgisini ve DZ11 çözümünü kullanır.

| Kademe | Düzen |
|---|---|
| İlkokul 1–3 | Tek sütun, 14 pt, büyük görsel, seçenekler yan yana |
| İlkokul 4 | Tek sütun, 12 pt |
| Ortaokul 5–8 | İki sütun, 10 pt (LGS kitapçığı gibi); Matematik ve Fen tek sütun (geniş görsel) |

Çizimi bitmemiş soru öğrenci baskısına girmez. Prova basılabilir; çizilmemiş soruda "Görsel çiziliyor" kutusu çıkar.

## KK7 · Kör çözüm

Soruyu yazan çözmez. `kademe.py paket <set>` cevapsız paketi yazar. Codex ya da ayrı bir ajan paketi çözer. Cevaplar `denetim/kademe/<ad>_kor.json` dosyasına yazılır.

Kör cevap, sorunun `surum` değerine bağlıdır: eski sürümün cevabı sayılmaz. Tutmayan ya da notlu soru düzeltilir, `surum` 1 artar ve soru yeniden çözülür.

Denetim Motoru'nun kusur listesi geçerlidir:
- tek doğru;
- koşul;
- dayanak;
- belirsizlik;
- kapsam;
- dil;
- bilgisiz çözüm.

Bilgisiz çözüm, o dersi bilmeyen birinin yalnız okuyarak doğru seçeneği bulmasıdır. Türkçe okuma sorularında okuma becerisi ölçülür; bu sorular bilgisiz çözüm sayılmaz.

## Bitti ölçütü (kademe.py)

| Ölçüt | Koşul |
|---|---|
| KB1 seçenek | Her soruda profildeki seçenek sayısı; cevap seçeneklerde |
| KB2 dizgi | `hat_dizgi` kusuru 0 |
| KB3 görsel | Görselli ve görsel+tablolu oran tabanda, uyaransız oran tavanda |
| KB4 okuma | Ortalama ve en uzun soru kelime sınırında |
| KB5 bağlam | Bağlamlı soru tabanda |
| KB6 olumsuz kök | Tavanda ve altı çizili |
| KB7 kör çözüm | Bütün sorular güncel sürümle kör çözülmüş ve tutmuş |
| KB8 çizim | Çizilecek görsel kalmamış (öğrenci baskısı için) |

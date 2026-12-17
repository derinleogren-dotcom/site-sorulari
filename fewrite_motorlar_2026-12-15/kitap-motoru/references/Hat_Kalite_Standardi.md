# Hat Kalite Standardı (HK)

Kullanıcı kararı, 10.12.2026: Olimpiyat, IB, Üniversite ve TUS sorularının kalitesi **en az YKS düzeyinde** olur. Bu standart üç hattın hepsinde geçerlidir. Hat profillerindeki eski "görsel en çok 5" sınırının yerine geçer.

Ölçen araçlar:
- `python3 standart/araclar/hat_dizgi.py denetle <klasör|hat>`: dizgi kusurlarını sayar.
- `python3 standart/araclar/hat_dizgi.py duzelt <klasör>`: mekanik kusurları düzeltir, dosyaya yazar.
- `python3 standart/araclar/hat.py durum <hat>`: HB10 dizgi, HB11 görsel oranı.

## HK1 · Dizgi

Kök, seçenek, açıklama ve çeldirici metninde düz yazı gösterimi kullanılmaz.

| Yanlış | Doğru |
|---|---|
| `C_p,m`, `k_t`, `Δ_fH°` | `C<sub>p,m</sub>`, `k<sub>t</sub>`, `Δ<sub>f</sub>H°` |
| `10^-3`, `cm^3`, `K^-1` | `10<sup>−3</sup>` ya da `10⁻³`, `cm³`, `K⁻¹` |
| `\frac{a}{b}`, `\cdot`, `\times` | `a/b`, `·`, `×` |
| `-0,5` (kısa çizgi) | `−0,5` (eksi işareti) |
| Kökte `| a | b |` ve `|---|` satırları | `tablo` alanı (HK2) |

Kimyasal formülde Unicode indis yeterlidir (H₂SO₄, Fe³⁺). Harfli ya da çok karakterli indis (p,m · eş · max) `<sub>` ile yazılır. Yalnız şu HTML etiketleri kullanılır: `<sub> <sup> <i> <b> <u> <br>`.

## HK2 · Tablo

Veri tablosu soru metninin içine yazılmaz; sorunun ayrı `tablo` alanına girer:

```json
"tablo": {"baslik": ["Gaz", "He", "N₂", "CO₂"],
          "satirlar": [["C<sub>p,m</sub> (298 K), J/(mol·K)", "20,8", "29,1", "37,1"]],
          "not": "isteğe bağlı dipnot"}
```

Kök tabloya "Tablodaki verilere göre…" diye başvurur. Birim başlık hücresine yazılır.

## HK3 · Görsel

"Görselli soru", çizilmiş bir şekli olan sorudur: şema, grafik, düzenek, yapı formülü, spektrum, anatomik çizim, histoloji kesiti, EKG. Tablo görsel sayılmaz. Görsel işlevseldir: görseli görmeden çözülen soru görselli sayılmaz (BK1'deki ilke).

Soruyu yazan, çizim isteğini `cizim` alanına yazar; çizimi Codex yapar:

```json
"cizim": {"tur": "anatomik şema", "tarif": "Sağ el, palmar yüz; karpal kemikler 1–8 numaralı …",
          "etiketler": ["1", "2", "3"], "veri": {}, "sizdirma": "kemik adları görselde yazılmaz"}
```

- Grafikte `veri` alanına eksenler, birimler, noktalar ya da fonksiyon yazılır: `{"x": "t (s)", "y": "[A] (mol/L)", "noktalar": [[0, 1.0], [10, 0.5]]}`.
- Çizim bitince Codex şunları yazar: `"gorsel": "gorseller/<no>.svg"` ve `"cizim": {"durum": "cizildi"}`.
- Çizim `standart/Gorsel_Standardi.md`'ye uyar ve özgündür. Kalitesi Orbital 1. Aşama'nın altına düşmez.
- Grafik ve yapı formülü için önce hazır araçlara bakılır: `gorsel_parca.py bul`, `grafik.py`, ferrum_dizgi molekül çizici.
- Eski `gorsel_tarifi` alanı `cizim.tarif` olarak okunur.

## HK4 · Görsel oranı: kaynaktan çıkan dağılım (kullanıcı kararı, 10.12.2026)

Oran YKS'ye göre değil, her sınav türünün gerçek sorularına ve ders kitaplarına göre belirlenir. Kaynak analizi (10.12.2026) şunlara dayanır:
- **Üniversite:** 217 gerçek GK, 148 organik ve 12 analitik vize ve final sorusu sayıldı. Petrucci'nin 3 402 bölüm sonu alıştırması taranıp uyaranlar sayıldı. Chang bölümleri yalnız tür için okundu.
- **TUS:** ÖSYM kitapçıkları ve ders ders yapılan sayımlar.
- **IB:** Paper 1A, 1B ve 2 ile 2016–2024 kâğıtları; dağılım bilgiye dayanıyor, payda ±10 puan sapma olabilir.
- **Olimpiyat:** 2021–2024 TÜBİTAK 1. aşama kitapçıklarındaki 164 soru tek tek sayıldı.

Sayılmayan yerde dağılım bilgiye dayanır ve analizde böyle işaretlidir.

İki ölçü vardır:
- **Ders bloğu** öğretir. Görsel, gerçek sınavdakinden bol olabilir. Bu tablo blok başına tabandır; `hat.py` HB11 bunu ölçer.
- **Deneme ve sınav** gerçek sınava benzer (HK5).

### Üniversite kimyası (ders bloğu)

| Blok | Görselli en az | Görselli + tablolu en az | Olmazsa olmaz görsel |
|---|---|---|---|
| GK1 ve GK2 (öneksiz GK blokları) | %12 | %20 | Faz diyagramı, musluklu kap ve piston, Lewis ve VSEPR görsel seçenekleri, kalorimetre, derişim–zaman grafiği, birim hücre. Ölçme, mol ve sulu çözeltide görsel zorlanmaz. |
| ORG1 | %60 | %60 | Çizilmiş yapı formülü ve tepkime şeması. Yazıyla verilen yapı görsel sayılmaz. |
| ORG1_Stereo… | %70 | %70 | Fischer, Newman, sandalye ve kama–kesik çizgi |
| ORG2 | %50 | %55 | Yapı, tepkime şeması, eğri oklu mekanizma |
| ORG2_NMR, ORG2_Spektroskopi | %60 | %65 | En az %50 çizilmiş spektrum: çok katlı ¹H NMR, IR geçirgenlik ve MS çubuk spektrumu. Yalnız ppm listesi spektrum sayılmaz. |
| AK1 | %12 | %27 | Titrasyon eğrisi, α–pH diyagramı, tekrar ölçüm tablosu |
| AK2, EA | %25 | %37 | Kalibrasyon doğrusu, UV-Vis spektrumu, kromatogram, E–V eğrisi, voltamogram |
| AK2_Kromatografi, EA_GC | %30 | %40 | Çizilmiş kromatogram |
| EA_NMR, EA_Luminesans | %40 | %45 | Çizilmiş spektrum |
| FK1, FK2 | %20 | %32 | P–V çevrimi, Arrhenius ve ln[A]–t grafikleri, izoterm, E–T grafiği |
| FK1_Faz | %40 | %45 | Faz diyagramı (tek ve iki bileşenli) |
| AN1, AN2 | %35 | %43 | MO diyagramı, d-yarılması, Born–Haber çevrimi, birim hücre, kompleks izomerleri, Tanabe–Sugano diyagramı |
| AN1_Simetri | %50 | %50 | 3B molekül ve simetri elemanları |
| BK | %20 | %28 | Lineweaver–Burk grafiği, yolak şeması, Haworth formülü, peptit yapısı, aminoasit titrasyon eğrisi |
| KK | %20 | %25 | ψ ve ψ² grafikleri, radyal dağılım, enerji düzeyi diyagramı |

### TUS (ders bloğu)

Gerçek TUS'ta görsel azdır (%1–3), vaka çoktur. Ders bloğu ise tıp fakültesinin teorik ve pratik ders sınavına göre kurulur; anatomi ve histolojide görsel ağırdır (kullanıcı kararı). Kullanılan görseller özgün çizimdir: kadavra fotoğrafı ya da atlas kopyası kullanılmaz.

| Blok | Görselli en az | Görselli + tablolu en az | Olmazsa olmaz görsel |
|---|---|---|---|
| TUS_ANAT | %60 | %60 | Numaralı şema: pleksus, kesit, üçgen, kanal, beyin sapı ve medulla spinalis kesiti, Willis poligonu, şematik BT ve MR kesiti |
| TUS_HIST | %50 | %50 | Çizilmiş mikroskop görünümü (H&E benzeri), hücre bağlantısı, sarkomer, embriyo evreleri |
| TUS_PAT | %25 | %35 | Preparat şeması, IF paterni; IHK ve translokasyon tablosu |
| TUS_FIZ | %25 | %30 | Aksiyon potansiyeli, Wiggers diyagramı, P–V döngüsü, O₂–Hb eğrisi, spirometri; ABG tablosu |
| TUS_MIK | %20 | %30 | Gram dizilimi, parazit evreleri, virüs yapısı; seroloji tablosu. Parazitoloji ve mikolojide %35. |
| TUS biyokimya blokları | %15 | %25 | Yolak şeması, Michaelis–Menten ve Lineweaver–Burk grafikleri, elektroforez. Klinik_Lab'de tablo %30. |
| TUS_FAR | %12 | %17 | Cp–zaman ve doz–yanıt eğrisi, "bilinmeyen ilaç" kan basıncı izi |
| TUS_DAH | %15 | %30 | Şematik EKG, periferik yayma; ABG, SFT ve hemogram tablosu. Kardiyoloji, nefroloji ve hematolojide %25. |
| TUS_PED | %15 | %25 | Persentil eğrisi, soy ağacı, şant şeması; kan gazı tablosu |
| TUS_CER | %15 | %25 | İnguinal kanal, Calot üçgeni, yanık haritası, kırık sınıflaması; GKS ve ATLS tablosu |
| TUS_KD | %20 | %20 | Müller anomalileri, KTG trasesi, partograf, menstrüel siklus eğrisi |

Klinik vakada laboratuvar değerleri `tablo` alanına yazılır.

### IB (ders bloğu, konu)

| Blok | Görselli en az | Görselli + tablolu en az | Olmazsa olmaz görsel |
|---|---|---|---|
| S1.1 | %40 | %50 | Tanecik kutusu, ısıtma eğrisi, ayırma düzeneği |
| S1.2 | %35 | %45 | Element kütle spektrumu (m/z çubuk grafiği) |
| S1.3 | %45 | %50 | Emisyon çizgi spektrumu, ardışık IE grafiği, orbital kutusu |
| S1.4, S1.5 | %20 | %32 | P–V ve PV/RT–P grafikleri, gaz şırıngası |
| S2.x | %45 | %55 | Lewis yapısı, VSEPR, dev yapılar, bağ üçgeni (S2.4) |
| S3.1 | %40 | %60 | Periyodik eğilim grafiği |
| S3.2 | %70 | %75 | Çizilmiş spektrum: blokta en az 3 ¹H NMR, 3 IR, 2 MS ve 1 birleşik tanımlama. Metinle verilen δ listesi spektrum sayılmaz. |
| R1.x | %35 | %50 | Enerji profili, kalorimetri soğuma grafiği, Hess ve Born–Haber döngüsü |
| R2.1 | %5 | %20 | Titrasyon verisi tablosu |
| R2.2 | %55 | %75 | Maxwell–Boltzmann eğrisi, derişim–zaman grafiği, başlangıç hızı tablosu; HL'de Arrhenius |
| R2.3 | %25 | %45 | Derişim–zaman (bozma) grafiği |
| R3.1 | %30 | %40 | pH titrasyon eğrisi |
| R3.2 | %35 | %50 | Galvanik ve elektroliz hücre şeması |
| R3.3, R3.4 | %50 | %55 | Eğri oklu mekanizma |

### Olimpiyat (TÜBİTAK 1. aşama, ders bloğu)

Gerçek sınavda görselli ve tablolu soru %28,7'dir. Bunun 23 puanı çizilmiş yapı formülünden gelir; tablo %0,6, grafik %1,2'dir.

| Blok | Görselli en az | Olmazsa olmaz |
|---|---|---|
| Stereokimya, Organik_Tepkimeler | %80 | Çizilmiş yapı. Seçeneklerin en az %25'i yapı formülü. En az 2 sandalye ya da Newman gösterimi, en az 4 çok adımlı sentez şeması. |
| Adlandirma_ve_Izomeri | %55 | Çizilmiş yapı |
| Atom, Bag, MO, Koordinasyon, Kati_Hal | %12 | Orbital kutusu, Lewis ve rezonans, VSEPR modeli |
| Gazlar, Cozeltiler, Termokimya, Kinetik, Denge, Asit_Baz, Cozunurluk | %10 | PE diyagramı, Arrhenius, titrasyon eğrisi, manometre ya da piston |
| Mol, Redoks, Cekirdek | %7 | Pil ve elektroliz düzeneği |

Olimpiyatta tablo en çok %5'tir; tablodaki veri köke ya da denklem listesine taşınır. 2. aşama ve IChO hazırlık setinde görselli ve tablolu soru en az %60'tır.

## HK5 · Dağılım: sınav ve havuz

- **Sınav gerçek sınava benzer** (`sinav_kur.py`):
  - **TUS denemesi:** Her derste en çok 1 görselli soru bulunur; temel bilimlerde vaka en az %30, klinik derslerde en az %50'dir. Laboratuvar tablosu 1–2 sorudur.
  - **Üniversite vize ve final:** Görselli soru, ders bloğu tabanının yarısıdır (en az %10). Organikte ise ders bloğu tabanının tamamıdır, çünkü gerçek organik sınavı yapıyla sorulur.
  - **IB:** Paper 1A en az %30 görselli; Paper 1B'de her soru tablo ya da grafikli (en az %40'ı grafik ya da düzenek); her Paper 2 setinde en az 1 tam spektroskopi sorusu (IR, MS ve ¹H NMR).
  - **Olimpiyat denemesi:** Görselli ve tablolu soru %25–32, organik payı %25–30.
- **Her sınavda:** En az 4 farklı uyaran türü bulunur. Harf dağılımı %20 ± 4, zorluk yaklaşık 30/45/25 olur. Aynı alt başlıktan 3'ten çok soru alınmaz.
- **Havuz:** Seçim önce görselli soruyu, sonra tabloluyu dengeler. Çizimi bitmemiş soru (`cizim` var, `gorsel` yok) basılı sınava alınmaz.

## HK6 · Baskı

PDF yalnız Ferrum dizgisiyle çıkar: `ferrum_dizgi.py` ya da DZ11 `cozum_pdf.py` tabanlı hat baskısı. Markdown'dan PDF'ye doğrudan basılmaz.

Baskıda şunlar gerçek olarak çıkar: `<sub>`, `<sup>`, `tablo` (Ferrum `ft` tablosu) ve SVG görsel.

Baskıdan önce şu ölçütler geçmelidir:
- HB10 dizgi kusuru 0;
- HB11 görsel oranı;
- HB3 kör çözüm;
- PDF'ye göz kontrolü (Denetim Motoru).

## HK7 · Yeniden yazım

Görsel oranını tutturmak için sözel soru görselli soruya çevrilir. Görsel süs olamaz; soruyu çözmek için görsel gerekir. Örnekler:
- "Hangi sinir…" sorusu, numaralı çizimde "3 numaralı yapı…" sorusuna döner.
- Hız sorusu, derişim–zaman grafiğinden okunan bir soruya döner.

Yeniden yazılan sorunun `surum` değeri 1 artar ve soru yeniden kör çözülür (HB3). Yeni sürüm basılmadan önce eski kör kaydı geçmez.

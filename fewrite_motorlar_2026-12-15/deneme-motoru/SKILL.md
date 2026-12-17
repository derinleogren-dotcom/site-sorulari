---
name: deneme-motoru
description: Deneme sınavı ve deneme kitabı üretir — Konu Denemesi, Gelişim İzleme Sınavı (GİS, sarmal), OYSS (ortak yazılı) hazırlık kitapçığı ve ÖSYM/merkezî sınav (TYT, AYT, LGS) denemesi. Soru dağılımını YKS konu paylarından hesaplar (GİS'te işlenen konulara yeniden ölçekleme), MEB senaryo tablolarına uyar, kazanım dağılım tablosu, cevap anahtarı ve karne alanlarını (istenirse kapak ve optik formu) verir, D1–D13 ve A1–A10 kurallarını denetler. Kullanıcı "deneme", "GİS", "gelişim izleme", "TYT/AYT/LGS denemesi", "branş denemesi", "yazılıya hazırlık kitapçığı", "senaryo", "deneme kitabı", "12 deneme × 7 soru" gibi bir şey istediğinde bu skill'i kullan; tek soru ya da konu testi için soru-motoru yeterlidir.
---

# Deneme Motoru

Onaylı Deneme Kataloğu'na göre deneme ve deneme kitabı kurar. Denemedeki her soru soru-motoru standartlarıyla yazılır (o referanslar da bu skill'de var). Dağılımı tahminle değil betikle hesapla: kullanıcı YKS oranının birebir korunmasını özellikle istedi.

## Referanslar

| Dosya | Ne zaman |
|---|---|
| `references/Deneme_Katalogu.md` | Her istekte: türler (§1a), profiller ve tam dağılımlar (§1b), D1–D13 (§2), türe özgü kurallar (§3), demolar (§4), parametreler (§5), kontrol listesi (§6) |
| `references/Test_Yapisi_Standardi.md` | A1–A10 (deneme hepsini devralır) |
| `references/Tip_Katalogu.md`, `Soru_Tipleri_Yazim_Standardi.md`, `Soru_Sinifi_ve_Turu_Standardi.md` | Soruları yazarken (Sınıf5 kuralları OYSS için) |
| `references/brans_kimya.json` | `konu_paylari` (TYT_kimya_7, AYT_kimya_13), tema ders saatleri, doğruluk kontrolleri |
| `references/Mufredat_ve_MEB_Mantigi.md` | **Her istekte, yazmadan önce:** programın ÖÇ sınırları, MEB tema sonu sorularının mantığı, bağlam kuralları. Programın istemediği hesabı sorma; kullanıcı isterse uyar, aynı konunun hesapsız sorusunu öner |
| `baglam-motoru` skill'i | Kimyada deneme yazarken her zaman (4. adım): olayı Bağlam Havuzu'ndan seçer, bağlam kartını verir (BK5–BK9). Buradaki `baglam/` klasörü yalnız o skill kurulu değilse kullanılır |
| `references/Kimya_Ogrenme_Ciktilari.md` | Kapsamdaki ÖÇ'ler, süreç bileşenleri ve programın açıklaması (Program, Hesap, Sınır satırları) |
| `references/Brans_Aktarim.md` | Ders kimya değilse |
| `references/Dizgi_Standardi.md` | PDF/basılı çıktı istenirse: DZ1–DZ12 sayfa kuralları, JSON biçimi, `scripts/ferrum_dizgi.py`, `scripts/cozum_pdf.py` |
| `references/Gorsel_Standardi.md` | Görsel, grafik ya da tablo çizilecekse (her zaman): GS, GR, TB kuralları; `scripts/grafik.py`, `scripts/model3b.py`. Hep özgün çiz; kalite tabanının altında kalan çizimi yalnız taslak diye göster, onaysız PDF'e koyma |

## Eksenler

- **Tür:** DTür1 Konu · DTür2 GİS (sarmal) · DTür3 OYSS Hazırlık · DTür4 ÖSYM/Merkezî
- **Profil:** P-TYT (9–10; kimya 7 soru, 5 seçenek, ≈10 dk) · P-AYT (11–12; kimya 13, ≈15 dk) · P-LGS (8; Fen 20, 4 seçenek, 40 dk) · P-OYSS (senaryo kadar soru, 100 puan, açık uçlu ya da kısa cevaplı)
- Kullanıcının kuralı: 9–10. sınıfın her denemesi TYT, 11–12'nin her denemesi AYT dağılımındadır; konu denemesi ve GİS de bu blok uzunluğunu kullanır.

## İş akışı

1. **Parametreler** (§5): `deneme_turu, profil, sinif, kapsam_bitis, konu, yazili, senaryo, bicim (brans|tam), adet`. Eksikleri türün kuralından türet ve başta yaz.
2. **Dağılımı hesapla.**
   - DTür2 GİS ve DTür4 (9–11. sınıfta yalnız işlenen konular) için (`<skill>`: bu skill'in klasörü):
     ```bash
     python3 <skill>/scripts/dagilim.py <skill>/references/brans_kimya.json --profil TYT_kimya_7 --blok 7 --kapsam K1-K5,K6:5/7 --adet 4
     ```
     Kapsam: işlenen konular; yarım konu `K6:5/7` (işlenen ÖÇ / konu ÖÇ). AYT'de ön koşul havuzu otomatik sabit 2 soru alır. `--adet` > 1 ise kitap toplamı korunur ve küçük konular denemelere döndürülür.
   - DTür1: tek konu; konunun her ÖÇ'si en az 1 kez (ÖÇ > blok ise kitaba dağıt). ÖÇ başına soru sınırı yoktur; aynı ÖÇ'nün farklı süreç bileşenleri sorulur.
   - DTür3: `kapsam` = MEB senaryo tablosu. Kullanıcıdan o yılın tablosunu iste; her senaryo bir prova yazılı. Katalogda yalnız 9. sınıf 1. dönem 1. yazılı var (Demo 3). Tablo gelmezse işlenen ÖÇ'lerden 6 ana soru (100 puan) yaz ve "senaryo varsayımı" de.
   - DTür4 tam deneme: §1b tablosu birebir (TYT 120 soru/165 dk, AYT 160/180, LGS 50+40).
3. **Konu → ÖÇ → soru planı:** her konunun sorularını ÖÇ'lere dağıt (D5: 7'likte ÖÇ başına 1, zorunluysa 2; 13 ve 20'likte en çok 2; konu denemesinde sınır yok). Planı tablo olarak göster.
4. **Bağlamları Bağlam Motoru'ndan al** (kimya). `baglam-motoru` skill'ini çağır, **Besle** adımlarını uygula: bağlam isteyen sorulara ve sete birer bağlam kartı hazırlar; model, tablo ya da grafikle kurulan soru bağlamsız kalabilir. Aramada:
   - Soru planındaki çıktıları birlikte ver: `--oc 9.1.6,9.2.2,10.1.5 --oneri 3`. Konu denemesinde bölümün bütün listesine bak (`--oc K7 --ozet`), seçtiklerini `--id` ile aç.
   - Kitapta aynı kimlik ikinci kez kullanılmaz (D9): önceki denemelerin klasörünü `--haric denemeler/` ile çıkar; ilk denemede yazma.
   - Deneme süresi kısıtlıdır: birbirinden farklı, tek soruda 1–3 cümlede anlatılabilen olayları seç (set daha uzun olabilir). OYSS'de her ana soruya bir bağlam: `--tip Sınıf5,Sınıf3`.

   Skill çağrılamıyorsa `<skill>/../baglam-motoru/SKILL.md` dosyasını, o da yoksa `baglam/Baglam_Kurallari.md` dosyasını oku (`<skill>`: bu skill'in klasörü).
5. **Soruları yaz** (soru-motoru kuralları): bağlamlı soru bağlam kartından; müfredat sırası (D7), zorluk 30/45/25, ilk soru kolay/orta, son ikiden biri zor (D8), en çok 1 set (D11).
6. **Denetle:**
   ```bash
   python3 <skill>/scripts/test_denetle.py deneme.json --mod deneme   # konu denemesi: --mod konu (Konu Tarama'da ayrıca --zorluk 0/40/60) · GİS ve işlenen konulara uyarlanmış deneme: --mod gis · LGS: --secenek 4
   ```
   Denemede aynı harf en çok 2 (13'lükte 3, LGS 20'likte 6), art arda aynı harf yok, her harf en az 1 (D6). GİS'te hesap oranı (A8) tek denemede değil kitap genelinde aranır (D13). Kitap bitince bütün denemeleri birlikte denetle: harf payı, hesap, tekrar, hiç sorulmayan ÖÇ:
   ```bash
   python3 <skill>/scripts/test_denetle.py --mod kitap denemeler/ --oc 10.1.1-11   # --oc: kitabın kapsamı
   ```
7. **Ekleri öğretmen bölümünde ver (D10, D12):** süre · cevap anahtarı · bağlam satırı (BK9) · kazanım dağılım tablosu (Soru – Tema – Konu – ÖÇ – FBAB – Tip – Zorluk – Cevap) · karne alanları (net: TYT/AYT 4Y=1D, LGS 3Y=1D; ÖÇ bazında D/Y/B; tekrar listesi). Öğrenci sayfasında anahtar yoktur; kapak ve optik form yalnız istenirse, ayrı sayfa olarak eklenir. Kitapta bağlam/kök tekrarı yok, kapsamdaki ÖÇ'lerin %100'ü en az bir kez (D9).

## Çıktı biçimi

```
ÖĞRENCİ SAYFASI
<Deneme adı> · <konu ya da kapsam>
<no>. <uyaran> · öncüller I. II. III. · **kök** · A) … E)
(istenirse kapak ve optik form: ayrı sayfa)

ÖĞRETMEN BÖLÜMÜ
<Tür> · <Profil> · <soru sayısı> soru · <süre> dk
Kapsam: …        Dağılım: K2 1 · K3 2 · …
Cevap anahtarı + kazanım dağılım tablosu + karne alanları
Bağlam: 2 → B-9.2.2-04 · 6 → banka dışı
Denetim: harf dağılımı · olumsuz/öncüllü/hesap · Tip sayısı · zorluk K/O/Z · D5/D6 sonucu
```

OYSS kitapçığında her prova: başlık (yazılı, senaryo no), puanlı sorular ve cevap alanları; öğretmen bölümünde puanlama anahtarı ve ÖÇ–Soru–Beceri tablosu.

## Dikkat
- YKS (TYT/AYT) dağılımı 2028 ve sonrası için kullanıcı tarafından teyit edildi; ÖSYM yapıyı değiştirirse yalnız §1b ve `konu_paylari` güncellenir (motorlari-egit akışıyla).
- 12. sınıf OYSS tablosu 2026-27'de eski kazanım kodlarıyla (12.1.1.1 …) yayımlandı; aynen kullan.
- Kimya dışı derste branş profili yoksa konu paylarını o dersin programından aynı formülle (tema ders saati × konu ÖÇ / tema ÖÇ) hesapla, künyeye "aktarım (🟡)" yaz. Program elinde yoksa konu listesini ve ders saatlerini kullanıcıdan iste.

## PDF ve dizgi
Kullanıcı PDF, basılı test ya da "dizgi" isterse Ferrum şablonunu kullan; tasarımı yeniden kurma. `references/Dizgi_Standardi.md`'yi oku, soruları JSON'a yaz (örnek: `scripts/dizgi_ornek_ogrenme.json`), sonra:
```bash
python3 <skill>/scripts/ferrum_dizgi.py test.json Test.pdf
```
Bağlam seti en çok bir tanedir: 2 soru, sağ sütunun tamamı (D11). Betik taşma (✗) gösterirse soruları taşı ya da sayfa ekle; **soru sayısını sen değiştirme.** Öğretmen azaltmak isterse önce sayfa eklemeyi öner; yine isterse "öğretmen tercihi" diye yaz (D1). Denemede `"tur": "DTür1"`…`"DTür4"`, `"sure": "10 dk"` ve `"ogretmen": true` yaz: anahtar öğrenci sayfasına basılmaz; süre, anahtar, kazanım tablosu, bağlam satırı (`banka`), karne ve çözümler (`coz`) ayrı `_Ogretmen.pdf` dosyasına çıkar. Yazılıda `ogretmen` alanına puanlama anahtarı liste olarak yazılır. Kapak ve optik form istenirse `sayfalar` listesine eklenir (`Dizgi_Standardi.md` §2). OYSS yazılısı şıksız basılır (örnek: `scripts/dizgi_ornek_yazili.json`). Basılan PDF'yi teslim etmeden `denetim-motoru` skill'iyle denetle.

**Çözümlü PDF** istenirse (çözümlü test, çözüm sayfası, çözüm kitapçığı) onaylı DZ11 tasarımını kullan: kareli kutu, mavi el yazısı, yuvarlak içinde doğru seçenek. Her soruya öğrenci diliyle 2–3 kısa `coz_adim` yaz, sonra:
```bash
python3 <skill>/scripts/cozum_pdf.py test.json Test_Cozumlu.pdf
```

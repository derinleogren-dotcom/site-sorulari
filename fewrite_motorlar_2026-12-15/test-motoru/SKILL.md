---
name: test-motoru
description: Test kitabı, soru bankası, fasikül ve testler kurar — Öğrenme (ÖÇ) Testi, Beceri/Bağlam Testi, Bölüm/Tema Testi, Sarmal Test, Üst Düzey Test; KP-Okul/TYT/AYT/LGS profilleriyle. Soru dağılımını iki modda verir; otomatik modda yalnız soru sayısından set, soru sınıfı, görselli/tablolu/grafikli/öncüllü/hesap ve Tip dağılımını hesaplar, öğretmen seçimli modda öğretmenin sayılarını uygulayıp kalanı doldurur. Kitap planı, bölüm planı, ÖÇ başına test sayısı, TK1–TK10 ve A1–A10 denetimi, cevap anahtarı ve kazanım tablosu verir. Kullanıcı "soru bankası", "test kitabı", "fasikül", "öğrenme testi", "ÖÇ testi", "bölüm testi", "tema testi", "sarmal test", "üst düzey test", "100 soru hazırla", "kitap planı", "dağılımı ben seçeceğim", "3 Tip5a 2 Tip6b olsun" dediğinde bu skill'i kullan; tek soru için soru-motoru, deneme için deneme-motoru yeterlidir.
---

# Test Motoru

Onaylı Test Motoru Kataloğu'na göre test ve test kitabı kurar. Soruların kendisi soru-motoru standartlarıyla yazılır (o referanslar da bu skill'de var). Dağılımı tahminle değil planlayıcı betikle hesapla: kullanıcı oranların testten teste ve kitap genelinde tutarlı olmasını istiyor.

## Referanslar

| Dosya | Ne zaman |
|---|---|
| `references/Test_Motoru_Katalogu.md` | Her istekte: türler (§1a), profiller (§1b), kitap akışı ve kᵢ (§2), **dağılım modları (§2b)**, TK1–TK10 (§3), demolar (§4), parametreler (§5), kontrol listesi (§6) |
| `references/Test_Yapisi_Standardi.md` | A1–A10 (her test devralır) |
| `references/Tip_Katalogu.md`, `Soru_Tipleri_Yazim_Standardi.md`, `Soru_Sinifi_ve_Turu_Standardi.md` | Soruları yazarken: Tip kartı, zorluk ölçütü, çeldirici kaynakları, sınıf kapsamı |
| `references/Mufredat_ve_MEB_Mantigi.md` | **Her istekte, yazmadan önce:** programın ÖÇ sınırları, MEB tema sonu sorularının mantığı, bağlam kuralları. Programın istemediği hesabı sorma; kullanıcı isterse uyar, aynı konunun hesapsız sorusunu öner |
| `baglam-motoru` skill'i | Kimyada test yazarken her zaman (4. adım): olayı Bağlam Havuzu'ndan seçer, bağlam kartını verir (BK5–BK9). Buradaki `baglam/` klasörü yalnız o skill kurulu değilse kullanılır |
| `references/Kimya_Ogrenme_Ciktilari.md`, `brans_kimya.json` | ÖÇ ifadesi, süreç bileşenleri ve programın açıklaması (Program, Hesap, Sınır satırları); tema ders saati (kᵢ için), doğruluk kontrolleri |
| `references/Brans_Aktarim.md` | Ders kimya değilse; künyeye "aktarım (🟡)" |
| `references/Dizgi_Standardi.md` | PDF/basılı çıktı istenirse: DZ1–DZ12 sayfa kuralları, JSON biçimi, `scripts/ferrum_dizgi.py`, `scripts/cozum_pdf.py` |
| `references/Gorsel_Standardi.md` | Görsel, grafik ya da tablo çizilecekse (her zaman): GS, GR, TB kuralları; `scripts/grafik.py`, `scripts/model3b.py`. Hep özgün çiz; kalite tabanının altında kalan çizimi yalnız taslak diye göster, onaysız PDF'e koyma |

## Eksenler

- **TTür1** Öğrenme Testi (Sınıf1, 10–12, sonda 2 soruluk set) · **TTür2** Beceri/Bağlam (Sınıf3/4; 4–6 soruluk tek set ya da 8 = 2 set) · **TTür3** Bölüm/Tema (Sınıf2 birleştirici ≥ %50, en az 1 set, 10–12) · **TTür4** Sarmal (%60 güncel / %40 önceki, 8–10) · **TTür5** Üst Düzey (Sınıf4 + Sınıf2, zorluk 0/40/60, 6–8)
- **KP-Okul / KP-TYT / KP-AYT** 5 seçenek · **KP-LGS** 4 seçenek

## Dağılım modu — önce bunu belirle

- **Mod-O (otomatik, varsayılan):** kullanıcı yalnız soru sayısı verdiyse. Kullanıcının isteği: "sadece soru sayısını girsin, görselli, bağlamlı, tablolu, öncüllü dağılımını sen ekle". 10 soruda bile bir bağlam seti olur.
- **Mod-S (öğretmen seçimli):** kullanıcı herhangi bir Tip, sınıf, set, uyaran, biçim ya da zorluk sayısı verdiyse. Verdiği sayılar aynen uygulanır; vermediklerini Mod-O doldurur.

```bash
# <skill>: bu skill'in klasörü
python3 <skill>/scripts/test_plan.py --tur ogrenme --n 10 --oc KİM.10.1.9                  # Mod-O
python3 <skill>/scripts/test_plan.py --tur ogrenme --n 100 --oc KİM.10.1.5 --ozet          # 25+ soru: 10–12'lik testlere böler
python3 <skill>/scripts/test_plan.py --tur ogrenme --n 100 --oc KİM.10.1.5 --bolme yok     # "tek blok" istenirse
python3 <skill>/scripts/test_plan.py --tur ogrenme --n 10 --oc KİM.10.1.7 --secim "set:0,grafik:4,onculu:4,Tip6b:2"   # Mod-S
python3 <skill>/scripts/test_plan.py --tur bolum --n 12 --oc KİM.10.1.8,KİM.10.1.9,KİM.10.1.10,KİM.10.1.11 --json plan.json
python3 <skill>/scripts/test_plan.py --tur ogrenme --n 12 --oc KİM.10.1.5 --zorluk 40/45/15   # ÖÇ'nün ilk testi (TK5); sonuncusu 20/45/35
```

Türler: `ogrenme · beceri · bolum · tema · sarmal · ust_duzey`. `--oc`: testin çıktıları; program hiçbirinde hesap istemiyorsa hesap sorusu konmaz, A8 uygulanmaz (kimya dışında `--hesap yok`). Seçim anahtarları: `set, sinif1, sinif2, yok, metin, gorsel, deney, grafik, tablo, onculu, olumsuz, hesap, K, O, Z, TipXy`. `set` toplam set sorusudur: bir ikili `set:2`, iki ikili `set:2x2`, tek dörtlü `set:1x4`. `Tip5a:2` tam iki, `Tip5a:0` hiç demektir; yazılmayan otomatik dolar.

Planlayıcı `? …` satırı yazıp durursa (anlaşılmayan ya da birlikte sığmayan seçim, 1 ya da 3 soruluk set, 4'ten az ya da 7 soruluk beceri testi, programın istemediği hesap) onu öğretmene sor; cevap gelmeden soru yazma. "Olduğu gibi yap" derse `--sorma`.

Planı kullanıcıya özet tabloyla göster (Mod-S'de seçtikleri ve otomatik dolanlar ayrı belli olsun), sonra soruları plana göre yaz. Plan bir iskelettir: bir ÖÇ'ye o uyaran/Tip gerçekten uymuyorsa (ör. ölçülemeyen deney) aynı kovada başka Tip seç ve nedenini denetim satırında yaz.

**Mod-S kuralları:**
- Toplam soru sayısını tutmayan seçimde soruları yazmadan önce sor.
- Öğretmen tercihi A2 (Tip serisi), A3 (yalnız oran), A4–A8 ve TK6 oranlarını aşabilir; ihlali gizleme, denetimde "⚠ öğretmen tercihi" yaz.
- Hiçbir seçim şunları kaldıramaz: kapsam (sonraki ÖÇ yok), program sınırı (yasak hesap yazılmaz; uyar, hesapsız benzerini öner), A1–A2 harf dengesi ve harf serisi, A3 sıra (ilk soru olumsuz değil, art arda değil), A9–A10, TK4 tekrar yasağı, bilimsel doğruluk.
- Tip'i olmayan birleşim (ör. görselli hesap) istenirse en yakın Tip'i öner.

## İş akışı

1. **Parametreler** (§5): `test_turu, kitap_profili, sinif, kapsam, soru_sayisi, mod (tek_test | bolum_plani | kitap_plani | kitap), dagilim, secim, bolme`. Eksikleri makul varsayılanla doldur ve başta tek satırda yaz. Yalnız kapsam (ÖÇ) belirsizse sor.
2. **Kitap ya da bölüm planıysa** (§2): tema → bölüm → ÖÇ sırası; kᵢ = max(1, round(ÖÇ saati / 3)), hesap ya da çok yasa içeren ÖÇ'ye +1 (gerekçeyle); bölüm sonu beceri + bölüm testi; tema sonu tema + üst düzey + sarmal (2. temadan itibaren). Tablo: Sıra · Test · Kapsam · Soru · Sayfa; toplam soru ve sayfa.
3. **Dağılımı planla** (`test_plan.py`).
4. **Bağlamları Bağlam Motoru'ndan al** (kimya). `baglam-motoru` skill'ini çağır, **Besle** adımlarını uygula: setlere ve bağlam isteyen sorulara birer bağlam kartı hazırlar. Seçtiğin kimlikleri ve kitabın önceki testlerinin klasörünü `--haric` ile çıkar (TK4). Kitap planında beceri testlerinin setlerine kimlik öner (ör. "Set 1: B-10.1.9-05 Doğal gaz faturası"). Skill çağrılamıyorsa `<skill>/../baglam-motoru/SKILL.md` dosyasını, o da yoksa `baglam/Baglam_Kurallari.md` dosyasını oku (`<skill>`: bu skill'in klasörü).
5. **Soruları yaz** (soru-motoru kuralları): her soru kendi Tip kartına; bağlamlı soru bağlam kartından; set soruları aynı bağlama, kolayla başlayıp zorla biter; bağlam işlevsel; çeldirici kaynaklı. Görselli ve grafikli soruda önce `gorsel-motoru` skill'iyle hazır parça ara.
6. **Denetle:**
   ```bash
   python3 <skill>/scripts/test_denetle.py test.json --mod test   # Mod-S: --ogretmen · ÖÇ'nün ilk testi: --zorluk 40/45/15, son testi: --zorluk 20/45/35 · LGS: --secenek 4
   ```
   ✗ varsa düzelt (seçenek sırası karıştırılır, sayısal ve öncül sırası bozulmaz). Kitapta bütün testleri birlikte de denetle (TK1 kapsam, TK3 harf ve Tip payları, TK4 tekrar, TK6 uyaran); TK5 ÖÇ içi zorluk eğrisine kendin bak:
   ```bash
   python3 <skill>/scripts/test_denetle.py --mod kitap testler/ --oc 10.1.1-11   # --oc: kitabın kapsamı
   ```
7. **Ekler:** cevap anahtarı (Okul: test altında; TYT/AYT: kitap sonunda), kazanım dağılım tablosu (Test – ÖÇ – soru – Tip dağılımı), çözüm notu ve çeldirici gerekçesi, bağlam satırı (BK9), karne alanı.

## Çıktı biçimi

```
ÖĞRENCİ SAYFASI
<Test adı> · <konu> · <ÖÇ/kapsam>
<no>. <uyaran> · öncüller I. II. III. · **kök** · A) … E)
Cevap anahtarı (Okul)

ÖĞRETMEN BÖLÜMÜ
<TTür> · <KP> · Mod-O | Mod-S · <soru> soru · <süre> dk
Dağılım: set … · Sınıf … · uyaran … · öncüllü/olumsuz/hesap … · K/O/Z …
| S | ÖÇ | FBAB | Sınıf | Tip | Zorluk | Cevap | Çözüm ve çeldiriciler |
Bağlam: 3 → B-10.1.9-05 · 8–9 → B-10.1.9-07 · 6 → banka dışı
Denetim: A1–A8 sonucu · TK4 · Mod-S ihlalleri "⚠ öğretmen tercihi"
```

## Sınırlar
- Tek soru ya da 2–5 soruluk hızlı istek → soru-motoru. Deneme, GİS, yazılı hazırlık → deneme-motoru (kitap sonu bağlantısı verilir).
- Etkinlik kitabı → etkinlik-motoru.
- Yeni soru bankası/kaynak gelir ya da kural değişsin istenirse → motorlari-egit; kataloğu burada değiştirme.

## PDF ve dizgi
Kullanıcı PDF, basılı test ya da "dizgi" isterse Ferrum şablonunu kullan; tasarımı yeniden kurma. `references/Dizgi_Standardi.md`'yi oku, soruları JSON'a yaz (örnek: `scripts/dizgi_ornek_ogrenme.json`), sonra:
```bash
python3 <skill>/scripts/ferrum_dizgi.py test.json Test.pdf
```
Bağlam seti ya sağ sütunun tamamı (2 soru) ya da tam sayfadır (4–6 soru). Betik taşma (✗) gösterirse soruları taşı ya da sayıyı 1–2 değiştir, A1–A10'u yeniden denetle. Basılan PDF'yi teslim etmeden `denetim-motoru` skill'iyle denetle. `"ogretmen": true` yazılırsa öğretmen bölümü ayrı `_Ogretmen.pdf` dosyasına basılır: anahtar, dağılım, bağlam satırı (`banka`) ve çözümler (`coz`).

**Çözümlü PDF** istenirse (çözümlü test, çözüm sayfası, çözüm kitapçığı) onaylı DZ11 tasarımını kullan: kareli kutu, mavi el yazısı, yuvarlak içinde doğru seçenek. Her soruya öğrenci diliyle 2–3 kısa `coz_adim` yaz, sonra:
```bash
python3 <skill>/scripts/cozum_pdf.py test.json Test_Cozumlu.pdf
```

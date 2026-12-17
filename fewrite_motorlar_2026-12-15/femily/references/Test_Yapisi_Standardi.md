# Test Yapısı Standardı

**Onay:** ✅ 06.12.2026

Bu standart tek tek soruların değil, **testin bütününün** nasıl kurulacağını belirler. Soru düzeyindeki kurallar başka dosyalardadır:
- Tip kuralları: `Tip_Katalogu.md`
- Sınıf kuralları: `Soru_Sinifi_ve_Turu_Standardi.md`

**Dayanak:** 6 piyasa kitabındaki 5.082 sorunun ve 2.570 cevap anahtarı kaydının analizi (`Soru_Bankasi_Analizi.md`). Hedefler piyasa ortalamasının üstüne konmuştur.

**Çelişki halinde:** Sınıf kuralı daha sıkıysa o geçerlidir. Örnekler:
- Sınıf3 setinde aynı harf art arda gelmez.
- Olumsuz kök için havuz sınırı %15 (Tip3a), test sınırı %25'tir.

---

## A. Ortak kurallar (bütün test türleri)

> **Kısa istek:** Test adı verilmeden istenen 5 soruya kadar soruda yalnız A9–A10 aranır; Tip'i öğretmen seçtiyse seçimi geçer ("Tip3b ile 3 soru"). Beceri testi (4–6 soru) testtir, bu kolaylığa girmez.

| # | Kural | Ölçüt | Piyasa (karşılaştırma) |
|---|---|---|---|
| A1 | **Cevap harfi dengesi** | N ≥ 10: her harf en az 1, en çok ⌈N/seçenek⌉+1 kez. N 5–9: en az 4 farklı harf. Havuz/kitap genelinde her harf %20 ± 2; **A en az %18**. | A %10–17; 10+ soruluk testlerin %6–14'ünde eksik harf |
| A2 | **Seri** | Aynı harf art arda en çok 2. Aynı Tip art arda en çok 2 (Tip'i öğretmen seçtiyse aranmaz). | 3–4'lü harf serileri var |
| A3 | **Olumsuz kök** | Test başına en çok %25. İki olumsuz kök art arda gelmez. Testin ilk sorusu olumsuz kök olmaz. | %13–24 |
| A4 | **Öncüllü (I-II-III) payı** | Testin en çok %40'ı. | %50–57 |
| A5 | **Tip çeşitliliği** | N ≥ 8: en az 4 farklı Tip. Hiçbir Tip %40'ı geçmez. Tip3h en çok 2. | Düşük |
| A6 | **Uyaran çeşitliliği** | N ≥ 8: en az 1 grafik ya da tablo ve en az 1 görsel ya da deney. Bağlamsız soru en çok %25. | Bağlamsız %13–34 |
| A7 | **Zorluk dağılımı** | Kolay %30, orta %45, zor %25 (±1 soru). Üst düzey testin ve Konu Tarama denemesinin 0/40/60'ı ile bir ÖÇ'nün ilk ve son testinin oranı (TK5) istisnadır. İlk 2 soru kolay ya da orta. Son çeyrekte en az 1 zor. Set içinde kademeli (Sınıf3 madde 14). | Belirsiz |
| A8 | **Hesap** | Programın hesap istediği ÖÇ'de (bkz. Mufredat_ve_MEB_Mantigi §1) en az %15 hesap sorusu (Tip3f, 5d, 6b). GİS'te kitap genelinde denetlenir (Deneme D13). | %5–17 |
| A9 | **Kapsam etiketi** | Her soruda: ÖÇ kodu, FBAB/KB kodu, Tip, Sınıf, zorluk, cevap. Testin sonunda dağılım tablosu (Soru – ÖÇ – Beceri – Tip – Zorluk – Cevap). | Yalnız deneme kitabında |
| A10 | **Cevap anahtarı** | Test sonunda ya da sayfa altında (denemede yalnız öğretmen sayfasında, D10). Kısa istek dışında test üretildikten sonra A1–A3 otomatik denetlenir; ihlal varsa seçenek sırası karıştırılarak düzeltilir. | |

**Seçenek karıştırma notu:** Harf dengesi için seçenekler yer değiştirirken şu sıralar bozulmaz:
- sayısal seçeneklerde küçükten büyüğe sıra;
- öncüllü seçeneklerde tekler → ikililer → üçlü sırası.

Bu durumlarda dengeyi sağlamak için soru sırası değiştirilir. Denemede sıra sabittir (D7): öncül ya da sayı değiştirilir, soru yeniden çözülüp doğrulanır.

---

## B. Test türleri

> Kitap düzeyi (test kitabı, soru bankası, otomatik / öğretmen seçimli soru dağılımı) `test-motoru`ndadır. Eşleme: Konu (ÖÇ) testi = **TTür1** · Beceri/Bağlam = **TTür2** · Tema testi = **TTür3** · Sarmal = **TTür4** · Üst Düzey Test = **TTür5** (yalnız orada; zorluk 0/40/60 istisnası).

| Test türü | Sınıf | Soru sayısı | Yapı |
|---|---|---|---|
| **Konu (ÖÇ) testi** | Sınıf1 | 10–12 | Tek ÖÇ. A kuralları geçerli. Sonda isteğe bağlı 1 mini set (2 soru, Sınıf3 kurallarıyla). |
| **Beceri/Bağlam testi** | Sınıf3 / Sınıf4 | 4–6 (tek set) ya da 8 (2 set × 4) | Önerilen dizi: 1. set 3a (otantik bağlam), 2. set 3b (veri uyaranı) ya da 4a/4b. Her set kendi sayfasında. Sınıf3/4 set kuralları geçerli. |
| **Tema testi** | Sınıf2 | 10–12 | Birleştirici soru ≥ %50. Temanın her ÖÇ'si en az 1 kez. En az 1 set. Tema bölümü seçilebilir. |
| **Sarmal test** | Sınıf1 + Sınıf2 karışık | 8–10 | %60 güncel tema, %40 önceki temalar. Önceki temaların her birinden en az 1 soru. Eski ÖÇ'ler yalnız kendi derinliğinde sorulur. Diğer kurallar A'daki gibi. |
| **Branş denemesi** | Karma | Profile göre: TYT 7 · AYT 13 · LGS Fen 20 (ayrıntı: `deneme-motoru`) | ÖÇ tekrarı D5'e göre (7 soruda 1, zorunluysa 2; 13 ve 20 soruda en çok 2; konu denemesinde sınır yok). Sıra müfredat sırası. En az 4 farklı FBAB (kapsamda o kadar yoksa kapsamdakilerin hepsi). En çok 1 set (2 soru). Zorluk D8'e göre. Kazanım dağılım tablosu zorunlu (Soru – Tema – Konu – ÖÇ – FBAB – Tip – Zorluk – Cevap). |
| **Yazılı (OYSS)** | Sınıf5 | 6–7 ana soru (MEB senaryosu varsa senaryodaki sayı) / 100 puan | Sınıf5 kuralları (ÖÇ–Soru–Beceri tablosu, puanlama tablosu). |

### Üretim parametresi
`test_turu`: konu | beceri_baglam | tema | sarmal | deneme | yazili

Örnek istekler:
- "KİM.10.1.5 konu testi, 12 soru"
- "2. Tema sarmal testi"
- "11. sınıf AYT kimya branş denemesi, A2 bitti, 13 soru"
- Deneme için ayrıca `deneme_turu` ve `profil`: `deneme-motoru`

### Test kontrol listesi
- [ ] A1 harf dengesi ve A2 seri (kısa istekte aranmaz)
- [ ] A3 olumsuz kök ≤ %25, art arda değil, ilk soru değil
- [ ] A4 öncüllü ≤ %40
- [ ] A5 en az 4 Tip (N ≥ 8)
- [ ] A6 grafik/tablo + görsel/deney var; bağlamsız ≤ %25
- [ ] A7 zorluk 30/45/25 (üst düzey testte 0/40/60; ilk ve son testte TK5) ve eğri
- [ ] A8 hesap ≥ %15 (uygunsa)
- [ ] A9 etiketler ve dağılım tablosu
- [ ] Test türüne özgü kural (B)

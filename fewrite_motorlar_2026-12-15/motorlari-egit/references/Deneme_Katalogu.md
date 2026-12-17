# Deneme Motoru Kataloğu

**Durum:** ✅ Onaylandı (06.12.2026) · Tüm türler, profiller, D1–D13 ve demolar. Makine okunur hâli: [soru_tipleri.json](soru_tipleri.json) → `deneme`. Kart sayfası: [Soru_Tipi_Kartlari.html](Soru_Tipi_Kartlari.html) → Deneme Motoru.

**Dayanak:**
- Kullanıcının tanımı (4 deneme türü, ÖSYM gibi soru dağılımı).
- MEB ODSGM *1. Dönem Konu Soru Dağılım Tabloları 2026-2027*, Kimya 9–12 (kimya4.xlsx; 9. sınıf 5+9, 10. sınıf 6+8, 11. sınıf 5+7, 12. sınıf 5+10 senaryo).
- LGS soru dağılımı (Word belgesi).
- ÖSYM YKS soru kitapçıkları (2026 TYT/AYT).
- Kimya Dersi Öğretim Programı tema ders saati oranları.
- Mevcut [Test_Yapisi_Standardi.md](Test_Yapisi_Standardi.md) A1–A10 kuralları (deneme hepsini devralır).

> ✅ YKS (TYT/AYT) dağılımı kullanıcı tarafından **2028 ve sonrası** sınavlar için doğru olarak teyit edildi (06.12.2026). Yapı değişirse yalnız §1b tablosu ve JSON `tam_dagilim` güncellenir.

---

## 1. Eksenler

Deneme motoru iki eksenle çalışır: **Deneme Türü (DTür)** × **Sınav Profili (P)**. Soru ise yine bizim Sınıf × Tip motorumuzdan gelir.

### 1a. Deneme Türleri

| Kod | Ad | Kapsam | Ne zaman |
|---|---|---|---|
| **DTür1** | Konu Denemesi | Yalnız o konu (içerik çerçevesi), ör. "Gazlar" | Konu bitince |
| **DTür2** | Gelişim İzleme Sınavı (GİS) | Sarmal: o konu + öncesindeki bütün konular (önceki sınıflar dahil) | Her tema ya da yazılı dönemi sonunda |
| **DTür3** | OYSS Hazırlık | MEB ortak yazılı senaryolarındaki ÖÇ'ler | 1D-1Y, 1D-2Y, 2D-1Y, 2D-2Y öncesi |
| **DTür4** | ÖSYM / Merkezî Sınav Denemesi | Sınavın tam formatı (tüm dersler ya da branş bölümü) | Dönem içi, tatil, mezun |

### 1b. Sınav Profilleri

Soru sayısı, süre ve seçenek sayısını profil belirler.

| Kod | Kime | Branş bloğu (kimya) | Seçenek | Net | Süre oranı |
|---|---|---|---|---|---|
| **P-TYT** | 9–10. sınıf (ve TYT'ye hazırlanan 11–12/mezun) | **7 soru** | 5 (A–E) | 4 yanlış 1 doğruyu götürür | 165 dk / 120 soru ≈ 1,4 dk/soru → 7 soru **10 dk** |
| **P-AYT** | 11–12. sınıf / mezun | **13 soru** | 5 (A–E) | 4Y = 1D | 180 dk / 160 soru ≈ 1,1 dk/soru → 13 soru **15 dk** |
| **P-LGS** | 8. sınıf (5–7 için "LGS tarzı ara sınıf") | Fen **20 soru** | 4 (A–D) | 3Y = 1D | 80 dk / 40 soru = 2 dk/soru → 20 soru **40 dk** |
| **P-OYSS** | 9–12 okul yazılısı | MEB senaryosu: 5–9 soru / 100 puan | Açık uçlu ya da kısa cevaplı (Sınıf5 kuralları) | Puan | 40 dk (1 ders saati) |
| **P-OLİ1** | Olimpiyat sınıfı: Hazırlık, 9, 10, 11 (TÜBİTAK 1. Aşama) | Tam: **32 soru** · mini: **16 soru** | 5 (A–E) | Çağrıda yazmıyor; her yılın duyurusundan doğrula | 100 dk / 32 soru ≈ 3 dk/soru → 16 soru **50 dk**. Fonksiyonel hesap makinesi serbest |
| **P-OLİ2** | Olimpiyat 2. Aşama hazırlığı | Çok adımlı açık uçlu problem | Açık uçlu | Kısmi puan (OYSS altyapısı) | Problem başına 20–30 dk |

**Tam deneme dağılımları (DTür4)** · YKS satırları 2028 ve sonrası için geçerli (teyitli):

| Sınav | Oturum / test | Dağılım | Süre |
|---|---|---|---|
| **TYT** | 120 soru | Türkçe 40 · Sosyal 20 (Tarih 5, Coğrafya 5, Felsefe 5, Din 5) · Temel Matematik 40 · Fen 20 (**Fizik 7, Kimya 7, Biyoloji 6**) | 165 dk |
| **AYT** | 160 soru | Matematik 40 · Fen 40 (**Fizik 14, Kimya 13, Biyoloji 13**) · TDE-Sos1 40 (Edebiyat 24, Tarih-1 10, Coğrafya-1 6) · Sos2 40 (Tarih-2 11, Coğrafya-2 11, Felsefe grubu 12, Din 6) | 180 dk |
| **LGS** | Sözel 50 | Türkçe 20 · İnkılap Tarihi 10 · Din 10 · Yabancı Dil 10 | 75 dk |
| | Sayısal 40 | Matematik 20 · Fen 20 | 80 dk |

**OLİ profili (Olimpiyat, 09.12.2026 onayı):** Yalnız Olimpiyat sınıfında kullanılır. Bu profilde MEB hesap yasağı (Müfredat M2) uygulanmaz; kapsam ÖÇ yerine `brans/olimpiyat/` kapsam listesidir. Kaynak: TÜBİTAK 2202 çağrısı 2026, 1. Aşama 2017–2018 kitapçıkları (`brans/olimpiyat/Ogrenme_Raporu_Olimpiyat_1.md`). Konu payları 🟡 (iki kaynak).

Senin kuralın: **9–10. sınıf her denemesi TYT, 11–12. sınıf her denemesi AYT dağılımında.** Konu denemesi ve GİS de aynı blok uzunluğunu kullanır: kimyada 9–10 için 7, 11–12 için 13 soru. Kitapçık, bu blokların art arda dizilmesidir (ör. 12 deneme × 7 soru).

### 1c. Tür × Profil eşleşmesi

| | P-TYT | P-AYT | P-LGS | P-OYSS | P-OLİ1 | P-OLİ2 |
|---|---|---|---|---|---|---|
| DTür1 Konu | ✅ 7'li | ✅ 13'lü | ✅ 20'li | — | ✅ 16'lı mini | ✅ problem seti |
| DTür2 GİS | ✅ 7'li | ✅ 13'lü | ✅ 20'li | — | — | — |
| DTür3 OYSS | — | — | — | ✅ | — | — |
| DTür4 ÖSYM | ✅ tam/branş | ✅ tam/branş | ✅ tam/branş | — | ✅ 32'lik tam deneme | — |

---

## 2. Ortak Kurallar (D1–D13)

| Kod | Kural |
|---|---|
| **D1** | **Soru sayısı profilden gelir, değiştirilmez:** 7 / 13 / 20 ya da tam sınav; OYSS'de senaryodaki toplam. Sığmazsa soru azaltılmaz, sayfa eklenir. Öğretmen açıkça başka sayı isterse o sayı yazılır, "öğretmen tercihi" diye belirtilir. |
| **D2** | **Süre** profil oranıyla hesaplanır ve öğretmen bölümünde yazılır (kapak istenirse kapağa da). |
| **D3** | **Seçenek sayısı:** TYT/AYT 5, LGS 4. OYSS'de seçenek yok (açık uçlu ya da kısa cevaplı). |
| **D4** | **Kapsam:** türün kapsam kuralına uyar (§3). Kapsam dışı ÖÇ'den soru yazılmaz. |
| **D5** | **ÖÇ tekrarı:** 7'lik blokta bir ÖÇ en çok 1 soru (zorunlu hâlde 2). 13 ve 20'likte en çok 2 soru. Konu denemesinde (DTür1) sınır yoktur; aynı ÖÇ'nün farklı süreç bileşenleri sorulur. |
| **D6** | **Test Yapısı A1–A10 geçerli.** Harf dengesi kitap genelinde %20±2 (LGS %25±2). Tek denemede her harf en az 1 kez, aynı harf en çok 2 kez (13'lükte 3, LGS 20'likte 6), art arda aynı harf yok. |
| **D7** | **Sıra müfredat sırasıdır:** önceki konular önce, güncel konu sonra. Tam denemede ÖSYM test sırası. |
| **D8** | **Zorluk** 30/45/25 (Konu Tarama denemesinde 0/40/60). İlk soru kolay ya da orta, son iki sorudan en az biri zor. |
| **D9** | **Kitap kuralı:** aynı kitapta aynı bağlam ya da kök tekrar etmez. Kitap genelinde kapsamdaki ÖÇ'lerin %100'ü en az bir kez sorulur. |
| **D10** | **Ekler:** cevap anahtarı ve kazanım dağılım tablosu (Soru – Tema – Konu – ÖÇ – FBAB – Tip – Zorluk – Cevap) zorunludur ve yalnız öğretmen sayfasındadır. Kapak ve optik form istenirse ayrı sayfa olarak eklenir. |
| **D11** | **Set:** bağlam paylaşan soru seti denemede en çok 1 tane (2 soru). |
| **D12** | **Karne:** net (profil kuralıyla), ÖÇ bazında doğru/yanlış/boş ve "tekrar et" listesi. |
| **D13** | **Hesap oranı (A8) istisnası:** GİS ve konu payı YKS uyarlamasıyla belirlenen denemelerde A8 (hesap ≥ %15) tek denemede değil, **kitap genelinde** denetlenir. |

---

## 3. Türlere Özgü Kurallar

### DTür1 · Konu Denemesi
- Bütün sorular tek konudan (içerik çerçevesi) gelir. 7'lik blokta konunun her ÖÇ'si en az 1 kez sorulur. ÖÇ sayısı 7'yi aşarsa ÖÇ'ler kitaptaki denemelere dağıtılır.
- Sorular ÖÇ'lere eşit dağıtılır (ÖÇ ders saati = tema saati ÷ temadaki ÖÇ sayısı); artan soru süreç bileşeni çok olan ÖÇ'ye gider.
- Kitap: konu başına 2–4 deneme. Sonda **"Konu Tarama"** denemesi: o konunun en zor soruları (7; 11–12. sınıfta 13), zorluk 0/40/60.

### DTür2 · Gelişim İzleme Sınavı (sarmal) — **YKS oranı uyarlaması**
**İlke:** Dersin bütün konularının YKS'deki soru payı bir kez hesaplanır. GİS hangi konuya gelmişse, yalnız o ana kadar işlenen konuların payları alınır ve blok uzunluğuna (7 / 13 / 20) **orantılı olarak yeniden ölçeklenir**. Güncel konuya ayrıca ağırlık verilmez; dağılım her an "YKS'nin küçültülmüş hâli"dir.

**1. Konu payı (YKS ağırlığı).** Konu ağırlığı = tema ders saati × (konunun ÖÇ sayısı / temanın ÖÇ sayısı). Pay = ağırlık / toplam × blok.
- Bu, programdaki süre oranıdır. Maarif programı için henüz ÖSYM geçmişi yok. İleride gerçek YKS frekansı birikince aynı tabloya yazılır ve motor değişmeden çalışır.
- Ders bağımsızdır: her ders kendi konu listesini ve ders saatini verir.

**TYT kimya (9–10, blok 7):**

| Konu | ÖÇ | Ağırlık (saat) | Tam TYT payı (7) |
|---|---|---|---|
| K1 Kimya Hayattır | 9.1.1–2 | 5,5 | 0,28 |
| K2 Atomdan Periyodik Tabloya | 9.1.3–8 | 16,5 | 0,85 |
| K3 Etkileşimler (bağlar, adlandırma) | 9.2.1–6 | 17,5 | 0,90 |
| K4 Etkileşimden Maddeye (mol. arası, katı, sıvı) | 9.2.7–13 | 20,5 | 1,05 |
| K5 Nanoparçacıklar ve Ekolojik Sürd. | 9.3.1–2 | 8,0 | 0,41 |
| K6 Kimyasal Tepkimeler | 10.1.1–7 | 20,4 | 1,05 |
| K7 Gazlar | 10.1.8–11 | 11,6 | 0,60 |
| K8 Çözeltiler | 10.2.1–8 | 26,0 | 1,34 |
| K9 Yeşil Kimya, Çevresel ve Ekolojik Sürd. | 10.3.1–2 | 10,0 | 0,51 |
| **Toplam** | | **136** | **7** |

**AYT kimya (11–12, blok 13):** Ön koşul havuzu (9–10: Gazlar, Çözeltiler, Orbital/Periyodik) **sabit 2 soru** alır, AYT'deki gerçek yeri budur; hangi ikisinin sorulacağı kitapta döndürülür. Kalan 11 soru 11–12 konularına dağıtılır.

| Konu | ÖÇ | Ağırlık | Tam AYT payı (11) |
|---|---|---|---|
| A1 Enerji | 11.1.1–4 | 24 | 0,96 |
| A2 Tepkimelerde Hız | 11.1.5–8 | 24 | 0,96 |
| A3 Denge | 11.2.1–5 | 25 | 1,00 |
| A4 Asit ve Baz Çözeltilerinde Denge | 11.2.6–12 | 35 | 1,39 |
| A5 Çözünürlük Dengesi | 11.2.13–14 | 10 | 0,40 |
| A6 Nanoteknoloji ve Sürd. | 11.3.1–3 | 20 | 0,80 |
| A7 Redoks Tepkimeleri | 12.1.1–2 | 10,7 | 0,43 |
| A8 Elektrokimyasal Hücreler | 12.1.3–9 | 37,3 | 1,49 |
| A9 Organik Kimyaya Giriş | 12.2.1–3 | 17,5 | 0,70 |
| A10 Organik Bileşikler | 12.2.4–12 | 52,5 | 2,09 |
| A11 Nanobilim, Yeşil Kimya, Sürd. | 12.3.1–3 | 20 | 0,80 |

**2. Uyarlama (GİS anı).**
- İşlenen konuların payları alınır. Yarım kalan konu, işlenen ÖÇ oranıyla girer (ör. K6'da 10.1.5'e gelindiyse 5/7).
- Paylar blok uzunluğuna ölçeklenir ve **en büyük kalan yöntemiyle** tam sayıya yuvarlanır. Hesapta yuvarlanmış pay değil ders saati ağırlığı kullanılır; kalanlar eşitse müfredatta önce gelen konu kazanır (ör. 10. sınıf K8 bitti anında K5 ile K8 eşit kalır → K5). Hesap aracı: `dagilim.py`.

**Örnek (TYT, 7 soru).** Senin "10 konunun 6.'sı" örneğinin kimyadaki karşılığı:

| GİS anı (kapsam) | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|
| 9. sınıf, K2 bitti | 2 | 5 | | | | | | | |
| 9. sınıf, K4 bitti | 1 | 2 | 2 | 2 | | | | | |
| 10. sınıf, K6'da 10.1.5'e kadar | 0 | 1 | 2 | 2 | 1 | 1 | | | |
| 10. sınıf, K8 bitti | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | |
| Yıl sonu = tam TYT | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |

**Örnek (AYT, 13 = 2 ön koşul + 11):**

| GİS anı | Ön k. | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11. sınıf, A2 bitti | 2 | 6 | 5 | | | | | | | | | |
| 11. sınıf, A5 bitti | 2 | 2 | 2 | 3 | 3 | 1 | | | | | | |
| 12. sınıf, A8 bitti | 2 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 2 | | | |
| Yıl sonu = tam AYT | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 2 | 1 | 2 | 1 |

**3. Kitap içi rotasyon.**
- Payı 0,5'in altında kalan konular (K1, K5, A5, A7) tek denemede 0 alabilir; YKS'de de böyledir.
- Kitap genelinde paylar korunur: N denemelik kitapta toplam soru sayısı (N × blok) aynı yöntemle dağıtılır, sonra denemelere döndürülerek yerleştirilir.
- Ör. 4 denemelik 10. sınıf GİS-1 kitabı (28 soru): K1 2 · K2 5 · K3 6 · K4 7 · K5 3 · K6 5. Böylece K1 iki denemede 1'er soru alır.

**4. Diğer kurallar.**
- **Başlangıç:** ilk GİS en az 2 konu ya da 5 ÖÇ (11. sınıfta 6) işlendikten sonra yapılır. Bir konunun payı ÖÇ sayısını aşarsa ÖÇ başına en çok 2 soru (D5).
- **Takvim:** GİS-1 1D-1Y öncesi, GİS-2 dönem sonu, GİS-3 2D-1Y öncesi, GİS-4 yıl sonu (10 ve 12. sınıfta tam TYT/AYT dağılımı; 9 ve 11'de yalnız işlenen konular).
- **Karne:** bir önceki GİS'e göre konu ve ÖÇ gelişimi gösterilir.

### DTür3 · OYSS Hazırlık
- **Kaynak** MEB'in o yıl yayımladığı konu-soru dağılım tablosudur. Her senaryo için bir prova yazılı yazılır.
- **Kitapçık** her yazılı için ayrı (1D-1Y, 1D-2Y, 2D-1Y, 2D-2Y) ve tüm senaryoları içerir. 2. dönem tabloları MEB yayımlayınca eklenir.
- **Soru sayısı** senaryodaki toplamla aynıdır (kimyada 5–9). Bir ÖÇ'ye 2–3 soru düşüyorsa sorular farklı Tip ve bağlamda yazılır.
- **Yazım:** Soru Sınıf5 (Yazılı) kurallarıyla yazılır: ÖÇ–Soru–Beceri tablosu, puanlama anahtarı, 100 puan, kısmi puan ölçütü.
- **12. sınıf:** 2026-2027 tablosu eski programın kazanım kodlarıyla (12.1.1.1 …) yayımlandı. O kodlar aynen kullanılır.

### DTür4 · ÖSYM / Merkezî Sınav Denemesi
- **Dağılım** §1b tablosuyla birebir aynıdır. Branş denemesinde yalnız ilgili bölüm verilir (kimya TYT 7 / AYT 13).
- **Kapsam:**
  - 9–11. sınıf: o tarihe kadar işlenen ÖÇ'ler (dağılım `dagilim.py` ile).
  - 12. sınıf ve mezun: tam müfredat.
- **TYT kimya şablonu (7)** = DTür2 tablosunun "yıl sonu" satırı: K2 1 · K3 1 · K4 1 · K6 1 · K7 1 · K8 1 · K9 1. K1 ve K5 kitap içi rotasyonla girer.
- **AYT kimya şablonu (13; 12. sınıf ve mezun)** = DTür2 AYT tablosunun "yıl sonu" satırı: Ön koşul 2 · A1 1 · A2 1 · A3 1 · A4 1 · A6 1 · A8 2 · A9 1 · A10 2 · A11 1. A5 ve A7 rotasyonla girer.
- **Biçim:** sorular iki sütun. Kapak istenirse ayrı sayfadır ve ÖSYM sırasını izler (test adı, soru sayısı, süre, "4 yanlış 1 doğruyu götürür"); optik form da istenirse ayrı sayfadır.

---

## 4. Demolar (kimya)

### Demo 1 — DTür2 · P-TYT · **10. Sınıf GİS-1** (1D-1Y öncesi) · 7 soru · 10 dk
**Kapsam:** K1–K5 (9. sınıfın tamamı) ve K6'nın KİM.10.1.1–10.1.5 kısmı (5/7).
**YKS uyarlamalı dağılım:**

| Konu | K1 | K2 | K3 | K4 | K5 | K6 |
|---|---|---|---|---|---|---|
| Soru | 0 | 1 | 2 | 2 | 1 | 1 |

K1 kitabın diğer denemelerine rotasyonla girer.

**1.** Aşağıda X, Y ve Z atomlarının elektron dizilimleri verilmiştir.
X: 1s² 2s² 2p⁶ 3s¹  Y: 1s² 2s² 2p⁶ 3s² 3p⁵  Z: 1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹
**Buna göre**
I. Z, 4. periyot 1A grubundadır.
II. X ile Z aynı gruptadır.
III. Y, 3. periyot 7A grubunda yer alan bir metaldir.
**yargılarından hangileri doğrudur?**
A) Yalnız I  B) I ve II  C) I ve III  D) II ve III  E) I, II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

**2.** Aşağıdaki formül–ad eşleştirmelerinden hangisi doğrudur?
A) FeCl₃ – Demir(II) klorür
B) CaF₂ – Kalsiyum diflorür
C) N₂O₅ – Diazot pentaoksit
D) NH₄NO₃ – Amonyum nitrit
E) CuSO₄ – Bakır(II) sülfür

**3.** CO₂, H₂O, CCl₄, NH₃ ve BF₃ moleküllerinden kaç tanesi polardır? (₁H, ₅B, ₆C, ₇N, ₈O, ₉F, ₁₇Cl)
A) 1  B) 2  C) 3  D) 4  E) 5

**4.** 1 atm basınçta CH₄, NH₃, H₂O ve H₂S'nin normal kaynama sıcaklıklarının karşılaştırılması aşağıdakilerin hangisinde doğru verilmiştir? (₁H, ₆C, ₇N, ₈O, ₁₆S)
A) H₂S < CH₄ < NH₃ < H₂O
B) CH₄ < NH₃ < H₂S < H₂O
C) CH₄ < H₂S < H₂O < NH₃
D) CH₄ < H₂S < NH₃ < H₂O
E) CH₄ = H₂S < NH₃ < H₂O

**5.** 20 °C'de iki ayrı kapalı kapta saf su ve saf etil alkol, sıvı–buhar dengesindedir. Etil alkolün normal kaynama sıcaklığı (78 °C) suyunkinden (100 °C) düşüktür.
**Buna göre**
I. 20 °C'de etil alkolün buhar basıncı suyunkinden büyüktür.
II. Kaptaki su miktarı artırılırsa suyun buhar basıncı artar.
III. Sıcaklık sabitken etil alkol kabının hacmi artırılırsa, dengeye yeniden ulaşıldığında buhar basıncı azalmış olur.
**yargılarından hangileri doğrudur?**
A) Yalnız I  B) Yalnız II  C) I ve II  D) I ve III  E) II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

**6.** Antibakteriyel olarak satılan bazı çoraplara gümüş nanoparçacıklar eklenmektedir. Araştırmalar, bu parçacıkların yıkama sırasında atık suya geçtiğini ve arıtma tesislerinde suyu temizleyen yararlı bakterilere zarar verebildiğini göstermektedir.
Bu problemin çözümüne yönelik aşağıdaki önerilerden hangisi **en uygundur**?
A) Parçacıkları daha da küçülterek antibakteriyel etkiyi artırmak
B) Çorapları daha sık ve daha sıcak suyla yıkamayı önermek
C) Gümüş yerine kurşun nanoparçacıklar kullanmak
D) Atık suyu arıtmadan doğrudan akarsuya vererek seyreltmek
E) Parçacıkları kumaşa kalıcı biçimde bağlayarak üretmek

**7.** 0,2 mol C₃H₈ ile aynı sayıda hidrojen atomu içeren CH₄ gazı kaç gramdır? (H: 1, C: 12)
A) 6,4  B) 8,8  C) 12,8  D) 16  E) 25,6

**Cevap anahtarı ve kazanım dağılım tablosu (D10):**

| S | Konu | ÖÇ | FBAB / KB | Tip | Zorluk | Cevap | Kısa çözüm |
|---|---|---|---|---|---|---|---|
| 1 | K2 Atomdan Periyodik Tabloya | KİM.9.1.6 | FBAB10 Tümevarım | Tip3g öncüllü | Orta | **B** | Z 4s¹ → 4. periyot 1A; X 3s¹ → 1A; Y 7A ametal |
| 2 | K3 Etkileşimler | KİM.9.2.6 | FBAB11 Tümdengelim | Tip3h kavram/örnek | Kolay | **C** | Fe(III); iyonik bileşikte ön ek yok; nitrat; sülfat |
| 3 | K3 Etkileşimler | KİM.9.2.5 | FBAB2 Sınıflandırma | Tip3h kavram/örnek | Orta | **B** | Polar: H₂O, NH₃. Simetrik CO₂, CCl₄, BF₃ apolar |
| 4 | K4 Etkileşimden Maddeye | KİM.9.2.10 | FBAB12 Kanıt | Tip3i sıralama | Kolay | **D** | London (CH₄) < dipol (H₂S) < H bağı; H₂O > NH₃ |
| 5 | K4 Etkileşimden Maddeye | KİM.9.2.9 | FBAB6 Hipotez | Tip3g öncüllü | Orta | **A** | Buhar basıncı miktar ve hacimden bağımsız, yalnız T ve cinse bağlı |
| 6 | K5 Nanoparçacıklar ve Ekolojik Sürd. | KİM.9.3.2 | KB3.2 Problem Çözme | Tip3k karar | Orta | **E** | Kaynakta önleme: kalıcı bağlanan parçacık suya geçmez; diğerleri problemi büyütür |
| 7 | K6 Kimyasal Tepkimeler | KİM.10.1.5 | FBAB11 Tümdengelim | Tip3f problem | Zor | **A** | 0,2·8 = 1,6 mol H → 0,4 mol CH₄ → 6,4 g |

**Denetim:**
- Harf dağılımı: A2, B2, C1, D1, E1; art arda aynı harf yok ✓
- Olumsuz kök 0 ✓
- Öncüllü 2/7 ✓
- 5 farklı Tip ✓
- Zorluk 2 kolay / 4 orta / 1 zor ≈ 30/45/25 ✓
- Sıra konu sırasıyla ✓
- Hesap 1/7 (%14): A8 (≥%15) GİS'te **kitap genelinde** denetlenir (onaylı istisna, D13) ✓

### Demo 2 — DTür1 · P-TYT · **10. Sınıf "Gazlar" Konu Denemesi** (plan)

| S | ÖÇ | Odak | Tip |
|---|---|---|---|
| 1 | KİM.10.1.8 | Gazların özellikleri (sıkıştırılabilirlik, karışabilirlik) | Tip2c |
| 2 | KİM.10.1.8 | Gaz basıncı, tanecik modeli | Tip4a |
| 3 | KİM.10.1.9 | Boyle (P–V grafiği) | Tip5d |
| 4 | KİM.10.1.9 | Charles / Gay-Lussac karar | Tip3k |
| 5 | KİM.10.1.10 | Örüntü tablosundan ideal gaz denklemine ulaşma (hesapsız) | Tip5a |
| 6 | KİM.10.1.10 | Değişkenler arası ilişkiler | Tip3l |
| 7 | KİM.10.1.11 | Efüzyon deneyi: hipotez ve değişkenler (nitel) | Tip6e |

Kitap: Gazlar 1, Gazlar 2, Gazlar 3 ve Konu Tarama.

### Demo 3 — DTür3 · P-OYSS · **9. Sınıf 1D-1Y Hazırlık Kitapçığı**
- MEB tablosunda 5 senaryo var. Kitapçığa 5 prova yazılı girer; her biri 1 ders saati ve 100 puan.

| Prova | Senaryo | ÖÇ dağılımı | Soru |
|---|---|---|---|
| 1 | Senaryo 1 | 9.1.2 ×1 · 9.1.3 ×2 · 9.1.4 ×2 · 9.1.5 ×1 | 6 |
| 2 | Senaryo 2 | 9.1.1 ×1 · 9.1.3 ×2 · 9.1.4 ×2 · 9.1.5 ×1 | 6 |
| 3 | Senaryo 3 | 9.1.1 ×1 · 9.1.2 ×1 · 9.1.3 ×2 · 9.1.4 ×2 | 6 |
| 4 | Senaryo 4 | 9.1.1 ×1 · 9.1.2 ×1 · 9.1.3 ×2 · 9.1.4 ×1 | 5 |
| 5 | Senaryo 5 | 9.1.1 ×1 · 9.1.2 ×1 · 9.1.3 ×2 · 9.1.4 ×2 · 9.1.5 ×1 | 7 |

- Prova 1'in puanlaması: 15 · 15 · 20 · 20 · 15 · 15.
- Her sorunun kısmi puan ölçütü var.
- Senaryodaki "×2" bir ÖÇ için 2 soru demektir: biri görselli, biri neden/açıklama sorusu olarak yazılır.

### Demo 4 — DTür4 · P-TYT · **10. Sınıf TYT Denemesi** (2. dönem, tam format)
- 120 soru, 165 dk; tam dağılım §1b'deki gibi.
- Kimya bölümü (7), YKS uyarlamasıyla (kapsam K1–K8): K2 1 · K3 1 · K4 1 · K5 1 · K6 1 · K7 1 · K8 1. K1 rotasyonla girer; K9 henüz işlenmedi.
- Diğer dersler aynı kuralla kendi programlarından o tarihe kadar işlenen ÖÇ'lerle doldurulur (ders bağımsız şablon).

---

## 5. Üretim parametreleri

```
deneme_turu   : konu | gis | oyss | osym
profil        : TYT | AYT | LGS | OYSS
sinif         : 5–12 | mezun
kapsam_bitis  : son işlenen ÖÇ kodu (ör. KİM.10.1.5)
konu          : (DTür1) içerik çerçevesi
yazili        : (DTür3) 1D1Y | 1D2Y | 2D1Y | 2D2Y ; senaryo: 1..n | hepsi
bicim         : brans (varsayılan) | tam   (DTür4)
adet          : kitaptaki deneme sayısı
```

Örnek istekler:
- "10. sınıf GİS-1, kapsam KİM.10.1.5, 4 deneme"
- "9. sınıf 1D-1Y OYSS kitapçığı, tüm senaryolar"
- "11. sınıf AYT kimya branş denemesi, A2 bitti, 10 adet"
- "Gazlar konu denemesi, 3 + tarama"

## 6. Deneme kontrol listesi
- [ ] D1 soru sayısı profille aynı (sığmazsa sayfa eklenir) · D2 süre öğretmen bölümünde
- [ ] D4 kapsam dışı ÖÇ yok · GİS dağılımı YKS payının yeniden ölçeklenmiş hâli (en büyük kalan + kitap rotasyonu)
- [ ] D5 ÖÇ tekrarı sınırda (konu denemesi hariç)
- [ ] D6 harf dengesi, seri yok · A1–A10 geçti
- [ ] D7 müfredat sırası · D8 zorluk 30/45/25
- [ ] D9 kitapta bağlam tekrarı yok, ÖÇ kapsamı %100
- [ ] D10 cevap anahtarı + kazanım dağılım tablosu öğretmen sayfasında; kapak ve optik istenirse ayrı sayfa
- [ ] D11 en çok 1 set · D12 karne alanları · D13 GİS'te hesap oranı kitap genelinde ≥ %15

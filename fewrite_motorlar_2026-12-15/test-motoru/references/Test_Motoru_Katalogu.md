# Test Motoru Kataloğu

**Durum:** ✅ Onaylandı (06.12.2026) · Eksenler (TTür1–5, KP), kitap akışı, TK1–TK10, iki dağılım modu (Mod-O / Mod-S) ve demolar. Makine okunur hâli: [soru_tipleri.json](soru_tipleri.json) → `test_motoru`. Kart sayfası: [Soru_Tipi_Kartlari.html](Soru_Tipi_Kartlari.html) → Test Motoru. Planlayıcı: `test_plan.py`.

**Amaç:** Tek bir testi ve bütün bir **test kitabını (soru bankasını)** kurmak. Soru motoru soruyu yazar, deneme motoru denemeyi kurar; test motoru ise hangi testin, hangi sırayla, kaç soruyla ve kitabın neresinde yer alacağını belirler.

**Dayanak:**
- Onaylı [Test_Yapisi_Standardi.md](Test_Yapisi_Standardi.md): A1–A10 ve test türleri. Bu katalog onları **değiştirmez**, üzerine kitap katmanı ekler.
- [Soru_Bankasi_Analizi.md](Soru_Bankasi_Analizi.md): 6 piyasa kitabı, 5.082 soru, bölüm yapıları (s/p/d testleri, Öğrenme/Tema/Sarmal testleri, Konu Tarama, Fark Attıran).
- Kimya programı tema ders saatleri ve ÖÇ'ler.

**Sınır:** Deneme ve yazılı hazırlık **deneme motorunda** kalır. Test kitabı onlara yalnızca bağlantı verir.

---

## 1. Eksenler

### 1a. Test Türleri (TTür)

| Kod | Ad | Soru Sınıfı | Soru | Kapsam | Durum |
|---|---|---|---|---|---|
| **TTür1** | Öğrenme Testi (ÖÇ testi) | Sınıf1 | 10–12 | Tek ÖÇ; sonda isteğe bağlı mini set (2 soru) | ✅ Test Yapısı B'de onaylı ("Konu testi") |
| **TTür2** | Beceri / Bağlam Testi | Sınıf3 / Sınıf4 | 4–6 (tek set) ya da 8 (2 set × 4) | 1. set otantik bağlam (3a), 2. set veri uyaranı (3b) ya da 4a/4b | ✅ onaylı |
| **TTür3** | Bölüm / Tema Testi | Sınıf2 | 10–12 | Bölümün ya da temanın her ÖÇ'si en az 1 kez; birleştirici soru ≥ %50; en az 1 set | ✅ onaylı |
| **TTür4** | Sarmal Test | Sınıf1 + Sınıf2 | 8–10 | %60 güncel tema, %40 önceki temalar; önceki her temadan en az 1 soru | ✅ onaylı |
| **TTür5** | Üst Düzey Test ("fark yaratan") | Sınıf4 + Sınıf2 | 6–8 | Bölüm ya da tema; disiplinler arası bağlam, karar, deney tasarımı | ✅ onaylı (06.12.2026) |

**TTür5 kuralları:**
- **Zorluk** 0/40/60 (kolay yok). Bu, A7'nin 30/45/25 kuralının bu türe özgü istisnasıdır.
- **Tip ağırlığı:** en az %50 Tip3k Karar, Tip6 Deney ya da Tip4/5 çoklu uyaran.
- **Yer:** her tema sonunda 1 test.
- **Piyasa karşılığı:** b1 "Fark Attıran Sorular", b4 "Beceri Temelli".

### 1b. Kitap Profilleri (KP)

| Kod | Kime | Seçenek | Soru başına süre | Not |
|---|---|---|---|---|
| **KP-Okul** | 9–12. sınıf okul kitabı (Maarif sınıf düzeyi) | 5 (A–E) | ≈1,5 dk | Sınıf5 açık uçlu "yazılıya hazırlık" sayfası isteğe bağlı |
| **KP-TYT** | 9–10 ÖÇ'leri, TYT/1. aşama hazırlık | 5 | ≈1,4 dk | Sorular TYT diliyle; kitap sonunda deneme motoruna bağlantı |
| **KP-AYT** | 11–12 ÖÇ'leri + 9–10 ön koşul | 5 | ≈1,1 dk | Ön koşul konuları için kitap sonunda "Ön koşul tarama" (TTür4 biçiminde) |
| **KP-LGS** | 5–8. sınıf | 4 (A–D) | ≈2 dk | Harf dengesi %25 ± 2 |

---

## 2. Kitap akışı (iskelet)

Kitap, programın **tema → bölüm → ÖÇ** sırasını izler. Her düzeyin sonunda belirli testler gelir:

```
Tema
 └─ Bölüm
     ├─ [isteğe bağlı] Bilgi kutusu / konu özeti   (test değil, ½ sayfa)
     ├─ ÖÇ₁ → TTür1 × k₁
     ├─ ÖÇ₂ → TTür1 × k₂
     ├─ …
     ├─ TTür2 Beceri/Bağlam testi × 1
     └─ TTür3 Bölüm testi × 1
 ├─ TTür3 Tema testi × 1          (tema tek bölümse bölüm testi yerine geçer)
 ├─ TTür5 Üst düzey test × 1
 └─ TTür4 Sarmal test × 1         (kitabın 2. temasından itibaren)
Kitap sonu → deneme motoru: Konu denemesi / GİS / branş denemesi (DTür1–4)
```

**ÖÇ başına öğrenme testi sayısı (kᵢ).** Ders saati ağırlığından hesaplanır. Böylece kitap hacmi programdaki süreyle orantılı olur; YKS payı mantığının kitaptaki karşılığıdır.
- ÖÇ ders saati ≈ tema ders saati / temadaki ÖÇ sayısı (programda ÖÇ bazında saat yok).
- **kᵢ = max(1, round(ÖÇ saati / 3)).** Yaklaşık her 3 ders saatine 1 öğrenme testi düşer.
- Hesap ya da çok yasa içeren ÖÇ'lere +1 eklenir (ör. gaz yasaları, stokiyometri, pH). Bu bir yazar kararıdır ve kitap planında gerekçesiyle yazılır.

---

## 2b. Testteki soru dağılımı: iki mod

Her test iki yoldan biriyle kurulur. Hesabı betik yapar: `test_plan.py`.

| Mod | Öğretmen ne girer? | Motor ne yapar? |
|---|---|---|
| **Mod-O · Otomatik** (varsayılan) | Yalnız **soru sayısı** (ve test türü, ÖÇ) | Set (bağlam), Soru Sınıfı, uyaran (görselli, tablolu, grafikli…), kök biçimi (öncüllü, olumsuz, hesap), Tip ve zorluk dağılımını öğrenilmiş oranlardan kendisi hesaplar |
| **Mod-S · Öğretmen seçimli** | Her Tip'ten, sınıftan, uyarandan ya da biçimden **kaç soru** istediğini (hepsini ya da bir kısmını) | Öğretmenin sayılarını aynen uygular; verilmeyenleri Mod-O ile doldurur; kurala uymayan seçimi uyarıyla bildirir |

### Mod-O · Otomatik dağılım

**Öğrenilmiş oranlar.** Kaynak, piyasa soru bankası analizidir (6 kitap, 5.082 soru). Bu oranlar onaylı sınırlara (A3, A4, A6, A8, TK6) çekildi:

| Eksen | Piyasada | Mod-O varsayılanı (TTür1 Öğrenme) | Sınır |
|---|---|---|---|
| Bağlam seti (Sınıf3/4) | %0–26 | **%25**; 8 sorudan kısa testte set yok; set 2 soru (tam sayfada 4–6) | Sınıf3/4 kuralları |
| Bağlamsız | %23 | %20 | A6 ≤ %25 |
| Metin/günlük hayat | %21 | %25 | |
| Görsel/model | %15 | %15 | A6 görsel ya da deney ≥ 1 |
| Deney | %16 | %15 | TK6 görsel + deney ≥ %15 |
| Grafik | %12 | %12,5 | A6 grafik ya da tablo ≥ 1 |
| Tablo | %12 | %12,5 | TK6 grafik + tablo ≥ %20 |
| Öncüllü (I-II-III) | %50–57 | **%30** | A4 ≤ %40 |
| Olumsuz kök | %13–24 | %15 | Testte ≤ %25 (A3), kitapta ≤ %15 (TK3) |
| Hesap | %5–17 | %20 (program istemiyorsa 0) | A8 ≥ %15 |
| Zorluk K/O/Z | — | 30/45/25 | A7 |

**Diğer türlerin farkı:**

| Tür | Set payı | Soru Sınıfı | Fark |
|---|---|---|---|
| TTür2 Beceri/Bağlam | %100 (4–6 soruluk tek set ya da 4 + 4) | Sınıf3a + Sınıf3b | 1. set metin, 2. set veri tablosu |
| TTür3 Bölüm/Tema | %25 (Sınıf4, ikişer soru) | Sınıf4 set + Sınıf2 tekil, birleştirici ≥ %50; kalan Sınıf1 | |
| TTür4 Sarmal | yok | Sınıf1 %70 · Sınıf2 %30 | Kapsam %60 güncel tema, %40 önceki temalar |
| TTür5 Üst Düzey | ≈ %50 (Sınıf4, 4 soruluk 1 set) | Sınıf4 + Sınıf2 | Bağlamsız yok; metin içi Tip3k Karar önce; zorluk 0/40/60; karar, deney ya da set ≥ %50 |

**Hesap sırası (betik):**
1. **Set:** set soru sayısı = soru sayısı × set payı. Set 2 soruluktur (sağ sütun); beceri ve üst düzey testte 4–6 soruluktur (tam sayfa). Artan soru tekil olur. Uyaranlar sırayla değişir: metin ya da deney (3a/4a) → tablo ya da grafik (3b/4b).
2. **Uyaran:** kalan tekil sorular uyaran kovalarına en büyük kalan yöntemiyle dağıtılır. Setin uyaranı kendi kovasından düşülür. Bağlamsız payı en çok %25'tir.
3. **Kök biçimi:** öncüllü, olumsuz ve hesap soruları uygun kovalara dağıtılır.
   - Hesap sırasıyla deney, grafik, tablo, metne gider.
   - Öncüllü sırasıyla metin (Tip1), bağlamsız (Tip3g), görsel (4a), deneye (6c/6d) gider.
   - Olumsuz sırasıyla bağlamsız (3a), görsel (4c), grafiğe (5c) gider.
   - Bir sette en çok 1 öncüllü ve 1 hesap sorusu olur.
4. **Tip:** uyaran ve biçimden çıkar; çeşitlilik için döndürülür.

   | Uyaran | Öncüllü | Olumsuz | Hesap | Tek seçenek |
   |---|---|---|---|---|
   | Bağlamsız | Tip3g | Tip3a | Tip3f | Tip3e · 3i · 2c · 3h · 3l |
   | Metin | Tip1 | Tip3a | Tip3f | Tip3j · 3b · 3k · 3c |
   | Görsel | Tip4a | Tip4c | — | Tip4d · 4b |
   | Deney | Tip6c · 6d | Tip6c | Tip6b | Tip6a · 6e |
   | Grafik | Tip5a | Tip5c | Tip5d | Tip5d · 5b |
   | Tablo | Tip5a | Tip5c | Tip5d | Tip2b · 5b |

   Hiçbir Tip testin %40'ını geçmez (A5).
5. **Sıra ve zorluk:**
   - Tekil sorular uyaranları karışacak biçimde dizilir.
   - Set yerleri: Öğrenme testinde set sonda, bölüm ve tema testinde ortada, beceri ve üst düzey testte baştadır. İki soruluk setten önce onu sağ sütuna getirecek tekil sorular bulunur; iki set art arda gelmez (DZ8).
   - Tekil sorular kolaydan zora gider. Her set kendi içinde kolayla başlar, zorla biter (üst düzey testte ortayla başlar).
   - İlk soru olumsuz olmaz; iki olumsuz art arda gelmez.
6. **Büyük sayılar:** 24 soruya (beceri testinde 8 soruya) kadar tek test kurulur ve A kuralları oransal uygulanır. Daha çok soru, türün aralığındaki testlere bölünür (öğrenme testinde 10–12).
   - Her test A1–A10'u ayrı ayrı sağlar.
   - Uyaran, biçim ve zorluk açıkları bir sonraki teste aktarılır; böylece kitap toplamı oranları birebir tutar.
   - Set uyaranları ve Tip'ler testten teste döndürülür; fasikül tekdüzeleşmez.
   - Öğretmen "tek blok" derse bölme yapılmaz.

**Örnek: "KİM.10.1.9 öğrenme testi, 10 soru"** (yalnız sayı girildi)

| No | Sınıf | Uyaran | Biçim | Tip | Zorluk |
|---|---|---|---|---|---|
| 1 | Sınıf1 | Bağlamsız | öncüllü | Tip3g | K |
| 2 | Sınıf1 | Görsel | öncüllü | Tip4a | K |
| 3 | Sınıf1 | Metin (günlük hayat) | tek seçenek | Tip3j | O |
| 4 | Sınıf1 | Deney | tek seçenek | Tip6a | O |
| 5 | Sınıf1 | Grafik | tek seçenek | Tip5d | O |
| 6 | Sınıf1 | Tablo | tek seçenek | Tip2b | O |
| 7 | Sınıf1 | Bağlamsız | olumsuz | Tip3a | O |
| 8 | Sınıf1 | Görsel | tek seçenek | Tip4d | Z |
| 9 | **Sınıf3a set** | Metin (günlük hayat) | öncüllü | Tip1 | K |
| 10 | **Sınıf3a set** | Metin (günlük hayat) | tek seçenek | Tip3c | Z |

Denetim: 1 bağlam seti (2 soru) + 8 tekil · öncüllü 3 · olumsuz 1 · hesap 0 (program 10.1.9'da hesabı yasaklar; planlayıcıya `--oc KİM.10.1.9` yazılınca hesap sorusu konmaz) · 10 farklı Tip · K/O/Z 3/5/2 · A3–A7 ✓.

**Soru sayısı büyüdükçe:**

| Soru | Yapı | Set | Sınıf1 / set | Bağlamsız · Metin · Görsel · Deney · Grafik · Tablo | Öncüllü · Olumsuz · Hesap | K/O/Z |
|---|---|---|---|---|---|---|
| 10 | 1 test | 1 set | 8 / 2 | 2 · 3 · 2 · 1 · 1 · 1 | 3 · 1 · 2 | 3/5/2 |
| 20 | 1 test | 2 set | 16 / 4 | 4 · 5 · 3 · 3 · 3 · 2 | 6 · 3 · 4 | 6/9/5 |
| 50 | 5 test × 10 | 5 set | 40 / 10 | 10 · 13 · 8 · 7 · 6 · 6 | 15 · 7 · 10 | 15/23/12 |
| 100 | 9 test (12 + 8 × 11) | 9 set | 82 / 18 | 18 · 26 · 15 · 15 · 13 · 13 | 30 · 15 · 20 | 30/45/25 |
| 100 (tek blok) | 1 blok | 12 set | 76 / 24 | 20 · 25 · 15 · 15 · 13 · 12 | 30 · 15 · 20 | 30/45/25 |

Bütün setler ikişer sorudur; tablo, programın hesap istediği bir ÖÇ içindir. 100 soruda kitap genelinde en sık Tip %14'tür; TK3 sınırı %30 ✓. Bütün örneklerde A3–A8 ✓.

### Mod-S · Öğretmen seçimli dağılım

**Öğretmen şunlardan istediği kadarını sayıyla seçer:**
- **Soru Sınıfı ve set:** set soru sayısı, Sınıf1 ya da Sınıf2 tekil sayısı
- **Tip:** Tip1 … Tip6e (ör. Tip5a: 3, Tip6b: 2)
- **Uyaran:** bağlamsız, metin, görsel, deney, grafik, tablo
- **Kök biçimi:** öncüllü, olumsuz, hesap
- **Zorluk:** K / O / Z

**Kurallar:**
1. **Seçilen sayı aynen uygulanır.** Seçilmeyen eksenler Mod-O ile doldurulur. Her şeyi seçmek zorunlu değildir; bu "yarı otomatik" kullanımdır.
2. **Toplam tutmazsa** (ör. 10 soruluk teste 12 soruluk seçim) motor soruyu üretmeden önce sorar: planlayıcı "? …" satırı yazıp durur, cevap gelmeden soru yazılmaz. Eksik kalan kısmı Mod-O doldurur.
3. **Öğretmen tercihi oran kurallarının önüne geçer:** A2 Tip serisi, A3 olumsuz oranı, A4 öncüllü, A5 Tip, A6 uyaran, A7 zorluk, A8 hesap ve TK6. Motor ihlali gizlemez; denetim satırında **"⚠ öğretmen tercihi"** olarak gösterir.
4. **Hiçbir seçim şu kuralları kaldıramaz:** kapsam (sonraki ÖÇ sorulmaz), program sınırı (M1–M4: programın yasakladığı hesap yazılmaz, hesapsız benzeri önerilir), A1–A2 harf dengesi ve harf serisi, A3 sıra kuralı (ilk soru olumsuz olmaz, iki olumsuz art arda gelmez), A9–A10 etiket ve cevap anahtarı, TK4 tekrar yasağı, bilimsel doğruluk.
5. **Uygulanamayan seçim** (ör. görsel uyaranlı hesap sorusu Tip'i yok) uyarıyla bildirilir ve en yakın Tip önerilir.

**Örnek: "KİM.10.1.7 öğrenme testi, 10 soru: set olmasın, 4 grafik, 4 öncüllü, 2 Tip6b"**
- **Sonuç:** 10 tekil Sınıf1 soru.
  - Uyaran: grafik 4 · deney 2 · bağlamsız 1 · metin 1 · görsel 1 · tablo 1
  - Biçim: öncüllü 4 · olumsuz 1 · hesap 2 · tek seçenek 3
  - Tip: Tip5d 2 · Tip6b 2 · Tip1 · Tip2b · Tip3g · Tip4a · Tip5a · Tip5c
- **Denetim:** A3–A8 ✓. Seçilmeyen uyaran, olumsuz ve zorluk sayıları otomatik dolduruldu.

**Örnek: "10 soru, 6 öncüllü"**
- Motor 6 öncüllü soru kurar.
- Denetimde "⚠ (öğretmen tercihi) A4 öncüllü ≤ %40" görünür.
- Testteki diğer kurallar korunur.

**Site arayüzü önerisi.** Test formunda bir soru sayısı alanı ve **"Dağılımı ben seçeceğim"** anahtarı olur.
- Anahtar kapalıysa Mod-O çalışır ve dağılım önizlemesi gösterilir.
- Anahtar açılınca Tip, uyaran, biçim ve sınıf sayaçları açılır. Sayaçlar Mod-O önerisiyle dolu gelir ve öğretmen bunları değiştirir.
- Canlı toplam ile ⚠ uyarıları sayaçların yanında görünür.

---

## 3. Kitap kuralları (TK1–TK10)

| Kod | Kural |
|---|---|
| **TK1** | **Kapsam:** Kitaptaki ÖÇ'lerin %100'ü en az bir öğrenme testinde sorulur. Sonraki ÖÇ hiçbir testte sorulmaz; sarmal test yalnız geriye bakar. |
| **TK2** | **Test künyesi:** Basılı sayfada onaylı başlık (numara, konu, tür, ÖÇ kodu; DZ2). Soru sayısı, önerilen süre (profil × soru) ve zorluk dağılımı öğretmen bölümündedir. |
| **TK3** | **Her test A1–A10'a uyar.** Ek olarak kitap genelinde: harf dağılımı %20 ± 2 (LGS %25 ± 2) ve A en az %18; hiçbir Tip %30'u geçmez; öncüllü ≤ %40; olumsuz kök ≤ %15. |
| **TK4** | **Tekrar yok:** Aynı bağlam, aynı veri seti ya da aynı kök–sayı kombinasyonu kitapta ikinci kez kullanılmaz. Etkinlik ve deneme demolarıyla da çakışmaz. |
| **TK5** | **Zorluk eğrisi:** Bir ÖÇ'nün öğrenme testlerinde test 1 kolay ağırlıklı (40/45/15), son test zor ağırlıklı (20/45/35). Kitap ortalaması 30/45/25'te kalır. A7'nin istisnasıdır; tek testi olan ÖÇ'de uygulanmaz. |
| **TK6** | **Uyaran çeşitliliği** kitap genelinde: grafik/tablo ≥ %20, görsel/deney ≥ %15, bağlamsız ≤ %25. |
| **TK7** | **Sayfa düzeni:** 9–12 soruluk test 2 sayfa, 4–8 soruluk test 1 sayfa. İki sütun. Set ya sayfanın sağ sütununun tamamıdır ya da tam sayfadır; soru sayısı buna göre 1–2 değişebilir (Dizgi Standardı DZ8, DZ10). Tam sayfa set kendi sayfasını alır: 2 setli beceri testi ile üst düzey test 2 sayfadır. |
| **TK8** | **Cevap anahtarı** her testin altında (KP-Okul) ya da kitap sonunda (KP-TYT/AYT; deneme alışkanlığı için). Kitap sonunda kazanım dağılım tablosu: Test – ÖÇ – soru sayısı – Tip dağılımı. |
| **TK9** | **Çözüm:** Her soru için çözüm notu ve çeldirici gerekçesi havuzda tutulur. Kitapta karekod/bağlantı alanı bırakılır. |
| **TK10** | **Karne:** ÖÇ bazında doğru/yanlış/boş; sarmal testte eski ÖÇ'lerde düşüş varsa "tekrar et" listesi. |

---

## 4. Demolar (kimya)

### Demo 1 — TTür2 · KP-Okul · **Beceri/Bağlam Testi, tek set** (Sınıf3a) · KİM.10.1.9 · 4 soru · 6 dk

> **1–4. soruları aşağıdaki bilgilere göre cevaplayınız.**
>
> Sıcak hava balonunun zarfı esnemeyen bir kumaştan yapılmıştır ve alt ağzı açıktır. Bu yüzden zarfın hacmi sabittir ve içerideki havanın basıncı her an dış hava basıncına eşittir. Brülör zarftaki havayı ısıttıkça havanın bir kısmı alt ağızdan dışarı çıkar.

**1.** Balonun yükselmesinin temel nedeni aşağıdakilerden hangisidir?
A) Isınan havanın basıncının dış hava basıncından büyük olması
B) Zarftaki havanın yoğunluğunun dış havadan küçük olması
C) Isınan hava moleküllerinin kütlesinin azalması
D) Brülörün ürettiği gazların zarfı yukarı itmesi
E) Zarf hacminin ısınmayla artması

**2.** Zarftaki havanın mutlak sıcaklığı (T) ile mol sayısı (n) arasındaki matematiksel model aşağıdakilerden hangisidir? (k: sabit)
A) n/T = k  B) n + T = k  C) n·T = k  D) n − T = k  E) n/T² = k

**3.** **Brülör çalışırken zarftaki hava ile ilgili**
I. Basıncı artar.
II. Kütlesi azalır.
III. Brülör kapatılıp hava soğudukça zarfa dışarıdan hava girer.
**yargılarından hangileri doğrudur?**
A) Yalnız I  B) Yalnız II  C) I ve II  D) II ve III  E) I, II ve III

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

**4.** Zarfın alt ağzı tamamen kapatılsaydı ve zarf yine esnemeseydi, içerideki hava ısıtıldığında aşağıdakilerden hangisi gözlenirdi?
A) Zarftaki havanın basıncı artar, yoğunluğu değişmez.
B) Zarftaki havanın basıncı değişmez, yoğunluğu azalır.
C) Zarftaki havanın hem basıncı hem yoğunluğu artar.
D) Zarftaki havanın mol sayısı azalır, basıncı değişmez.
E) Zarftaki havanın hacmi artar, basıncı değişmez.

| S | ÖÇ / süreç bileşeni | FBAB | Tip | Zorluk | Cevap | Çözüm ve çeldiriciler |
|---|---|---|---|---|---|---|
| 1 | KİM.10.1.9 | FBAB13 Sorgulama | Tip3j neden | K | **B** | Kaldırma, yoğunluk farkından doğar. A: ağız açık olduğu için P = P_dış (kapsam hatası). C: molekül kütlesi değişmez (yanılgı). E: zarf esnemez. |
| 2 | KİM.10.1.9 | FBAB13 | Tip3h model | O | **C** | P ve V sabitken T arttıkça n azalır (ters orantı) → n·T = k. A: doğru orantı sanma. B: azalmayı sabit toplam sanma. D ve E: orantı türünü karıştırma. |
| 3 | KİM.10.1.9 | FBAB13 | Tip1 öncüllü | O | **D** | I yanlış (P = P_dış). II doğru (n azalır). III doğru (T düşer, P ve V sabit → n artar). |
| 4 | KİM.10.1.9 | FBAB6 Hipotez | Tip3c varsayım | Z | **A** | Kapalı ve sabit hacimde n sabit → P ∝ T; m/V sabit → yoğunluk değişmez. D: açık durumdaki davranış (karıştırılan koşul). |

**Set denetimi:**
- Cevap harfleri B · C · D · A, art arda aynı harf yok ✓
- Zorluk kademeli: K → O → O → Z ✓
- Tek ÖÇ (Sınıf3) ✓
- Tam sayfa, 4 soru (DZ8) ✓
- 4 farklı Tip ✓
- Hesap yok (program yasağı, M2) ✓
- Bağlam işlevsel; metin okunmadan çözülemez ✓

### Demo 2 — **10. sınıf "Gazlar" bölümü kitap planı** (KP-Okul)

Tema 1 Etkileşim = 32 saat / 11 ÖÇ ≈ 2,9 saat/ÖÇ → kᵢ = 1. Gaz yasaları (10.1.9) ve ideal gaz denklemi (10.1.10) için +1.

| Sıra | Test | Kapsam | Soru | Sayfa |
|---|---|---|---|---|
| 1 | Öğrenme Testi 1 | KİM.10.1.8 Gazların özellikleri | 10 | 2 |
| 2 | Öğrenme Testi 2 | KİM.10.1.9 (P–V, P–T) | 12 | 2 |
| 3 | Öğrenme Testi 3 | KİM.10.1.9 (V–T, V–n, tanecik modeli) | 12 | 2 |
| 4 | Öğrenme Testi 4 | KİM.10.1.10 İdeal gaz denklemi | 12 | 2 |
| 5 | Öğrenme Testi 5 | KİM.10.1.10 (değişkenler arası ilişkiler) | 10 | 2 |
| 6 | Öğrenme Testi 6 | KİM.10.1.11 Yayılma | 10 | 2 |
| 7 | Beceri/Bağlam Testi | Set 1: 10.1.9 (Demo 1) · Set 2: 10.1.10 + 10.1.11 veri tablosu (Sınıf4b) | 8 | 2 |
| 8 | Bölüm Testi: Gazlar | 10.1.8–11, birleştirici ≥ %50 | 12 | 2 |
| 9 | Tema Testi: Etkileşim | 10.1.1–11 (Kimyasal Tepkimeler + Gazlar) | 12 | 2 |
| 10 | Üst Düzey Test | Tema 1 | 7 | 2 |

**Bölüm toplamı:** 105 soru, 20 sayfa. Sarmal test 2. temanın (Çözeltiler) sonunda başlar.

### Demo 3 — **9. sınıf kitap iskeleti** (KP-Okul, sayım)

Ortalama uzunluklarla: öğrenme 11 · beceri 8 · bölüm/tema 11 · üst düzey 7 · sarmal 9 soru.

| Tema | ÖÇ | Saat/ÖÇ | Öğrenme testi | Beceri | Bölüm | Tema | Üst düzey | Sarmal | ≈ Soru |
|---|---|---|---|---|---|---|---|---|---|
| 1 Etkileşim (2 bölüm) | 8 | 2,75 | 8 (+1 elektron dizilimi) = 9 | 2 | 2 | 1 | 1 | — | ≈ 155 |
| 2 Çeşitlilik (2 bölüm) | 13 | 2,9 | 13 (+1 adlandırma) = 14 | 2 | 2 | 1 | 1 | 1 | ≈ 219 |
| 3 Sürdürülebilirlik (1 bölüm) | 2 | 4,0 | 2 (k = 1) | 1 | — (tema testi yerine geçer) | 1 | 1 | 1 | ≈ 57 |
| **Toplam** | **23** | | **25** | **5** | **4** | **3** | **3** | **2** | **≈ 431 soru, ≈ 84 sayfa** |

---

## 5. Üretim parametreleri

```
test_turu    : ogrenme | beceri | bolum | tema | sarmal | ust_duzey
kitap_profili: okul | tyt | ayt | lgs
sinif        : 5–12
kapsam       : ÖÇ kodu / bölüm / tema / "kitap"
soru_sayisi  : türün aralığında (boşsa: öğrenme 10, beceri 5, bölüm ve tema 12, sarmal 10, üst düzey 8)
mod          : tek_test | bolum_plani | kitap_plani | kitap
dagilim      : otomatik (Mod-O, varsayılan) | ogretmen (Mod-S)
secim        : Mod-S sayıları, ör. "set:0, grafik:4, onculu:4, Tip6b:2" (kısmi olabilir)
bolme        : var (25+ soru, beceride 9+ soru testlere bölünür) | yok (tek blok)
```

**Örnek istekler:**
- "KİM.10.1.9 öğrenme testi, 12 soru"
- "Gazlar bölümünün kitap planını çıkar"
- "9. sınıf kimya soru bankası iskeleti, KP-Okul"
- "Tema 2 sarmal testi"
- "KİM.10.1.9'dan 100 soru" → Mod-O, 9 teste bölünür
- "KİM.10.1.9 öğrenme testi, 10 soru: 3 Tip5a, 2 Tip6e, 1 set" → Mod-S

## 6. Test kontrol listesi (Test Yapısı listesine ek)
- [ ] Dağılım modu yazıldı (Mod-O / Mod-S); Mod-S'de öğretmen sayıları aynen uygulandı, ihlaller "⚠ öğretmen tercihi" olarak gösterildi
- [ ] TK1 kapsam: sonraki ÖÇ yok; kitapta ÖÇ'lerin %100'ü var
- [ ] TK2 test künyesi tam
- [ ] TK3 kitap geneli harf, Tip ve öncüllü oranları
- [ ] TK4 bağlam ve veri tekrarı yok
- [ ] TK5 ÖÇ içi zorluk eğrisi
- [ ] TK6 uyaran oranları
- [ ] TK7 sayfa düzeni; set sağ sütun ya da tam sayfa (DZ8)
- [ ] TK8 cevap anahtarı yeri ve kazanım tablosu
- [ ] TK9 çözüm notu · TK10 karne alanları

## 7. Kayıt ve bağlantılar
- **Kayıt:** bu katalog · `soru_tipleri.json → test_motoru` · kart sayfası "Test Motoru" sekmesi.
- **Skill:** `test-motoru` (kitap planı, kitap, tek test; Mod-O/Mod-S planlayıcısı `scripts/test_plan.py`). soru-motoru tek soru ve kısa testte kalır, dağılım için aynı planlayıcıyı kullanır.
- **Test Yapısı Standardı:** "Konu testi" adı korunur ve **TTür1 Öğrenme Testi** ile eşlenir; içeriği değişmez.
- **Deneme motoru:** kitap sonundaki deneme, GİS ve yazılı hazırlık bağlantıları DTür1–4'e gider.

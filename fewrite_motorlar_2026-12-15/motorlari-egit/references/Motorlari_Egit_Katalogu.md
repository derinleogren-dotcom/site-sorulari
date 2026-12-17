# Motorları Eğit — Öğrenme ve Geliştirme Motoru

**Durum:** ✅ Onaylandı (06.12.2026). Makine okunur hâli: [soru_tipleri.json](soru_tipleri.json) → `motorlari_egit`. Günlük: [Ogrenme_Gunlugu.md](Ogrenme_Gunlugu.md). Branş profilleri: [brans/](brans/kimya.json). Kart sayfası: Motorları Eğit sekmesi.

**Amaç:** "Motorları Eğit" öğrenciye değil **motorlara** öğretir. Yüklenen her kaynaktan soru, etkinlik ve deneme motorlarını (ve onların skill'lerini) geliştirir. Bunu yaparken onaylı genel çerçeveyi bozmaz.

---

## 1. Üç öğrenme durumu

| Kod | Durum | Ne olur | Çıktı |
|---|---|---|---|
| **Ö1** | Kimyaya yeni doküman gelir | **Derinleştirme:** mevcut eksenlere eşlenir. Oranlar güncellenir; yeni alt biçim ya da kural eki çıkarsa önerilir. | Öğrenme raporu → onay → katalog ve JSON |
| **Ö2** | Başka bir branştan örnek kaynak gelir | **Branş uyarlaması:** kimya çerçevesi şablon olur. Branşa özgü farklar (beceri kodları, uyaran türleri, oranlar) kaynaktan öğrenilir. | Branş profili (🟡 → 🟢) |
| **Ö3** | Branşın hiç örneği yok | **Aktarım:** kimyadan öğrenilen beceriler, o branşın programına (ÖÇ, beceri, ders saati) uygulanır. Üretilen her şey "aktarım" etiketi taşır. | Branş profili (🟡) |

**Güven etiketi** (her branş profilinde ve her üretimde görünür):
- 🟢 **Doğrulandı:** o branşın örnek kaynağıyla sınanmış kural.
- 🟡 **Aktarım:** kimyadan taşındı, branş örneğiyle henüz sınanmadı.
- ⚪ **Taslak:** önerildi, onay bekliyor.

---

## 2. Çerçeve koruma — 4 katman

Öğrenme her zaman **en alttaki uygun katmanda** çözülür. Bir üst katmana dokunmak gerekirse bu ayrıca işaretlenir ve tek tek onaylanır.

| Katman | İçerik | Kim değiştirir |
|---|---|---|
| **K0 Çekirdek** | Eksenler: Sınıf1–5 × Tip1–6, ESınıf × ETip, DTür × Profil. Kodlama düzeni. Anatomiler. Onay akışı. "Etkinlikte çoktan seçmeli yok" gibi temel yasaklar. | Yalnız açık onayla, "⚠ Çekirdek değişikliği" başlığıyla |
| **K1 Parametre** | Oranlar ve sınırlar: harf %, olumsuz ≤%25, öncüllü ≤%40, zorluk 30/45/25, hesap ≥%15, konu payları, süreler, piyasa sütunları | Veriyle ayarlanır, raporda önce/sonra gösterilir, toplu onay |
| **K2 Uzantı** | Yeni alt biçim (Tip3m…), uyaran çeşidi (G-k, TB-f…), kural eki, ETip alt biçimi, yeni demo | Eklenir, eskisi silinmez; toplu onay |
| **K3 Branş profili** | Branşın ÖÇ listesi, beceri kodları, konu ağırlıkları, sınav payı, branşa özgü uyarlamalar | Branş kaynağı geldikçe büyür |

**Koruma kuralları:**
- **KK1:** Onaylı bir kural sessizce değişmez. Her değişiklik bir öğrenme raporunda yer alır.
- **KK2:** Eklenen hiçbir şey eskiyi silmez. Eski kural "yerini aldı → …" notuyla arşive iner.
- **KK3:** Her kuralın ve her oranın **kaynak izi** vardır (hangi doküman, kaç örnek).
- **KK4:** Kaynaklar çelişirse öncelik sırası: **resmî (MEB/ÖSYM) > onaylı standardımız > piyasa çoğunluğu > tek piyasa kaynağı.**
- **KK5:** Piyasa kaynağındaki hata kurala dönüşmez, **tashih listesine** girer (ör. Ulti 9'da Hg₂Cl₂ yerine HgCl yazılması).

---

## 3. Akış — 6 adım

1. **Yükle ve künye çıkar.**
   - Ders, sınıf, yıl.
   - Kaynak türü: program · ders kitabı · soru bankası · etkinlik kitabı · deneme · ölçme tablosu (MEB senaryo) · sınav kitapçığı (ÖSYM/LGS) · yazım kılavuzu.
   - Güven: resmî ya da piyasa.
2. **Ayrıştır.** Metin ve görsel çıkarılır; soru, etkinlik, deneme ya da anlatım parçalarına bölünür; tekrarlar ayıklanır (NFC normalizasyonu dahil).
3. **Eşle.** Her parça eksenlerimize sınıflanır (Sınıf/Tip, ESınıf/ETip, DTür/Profil). Eşlenemeyenler **aday** havuzuna gider.
4. **Karşılaştır.**
   - Kaynağın dağılımı standardımızla karşılaştırılır (sapma tablosu).
   - Boşluklar bulunur: standartta olup kaynakta olmayan, ya da kaynakta olup bizde olmayan.
   - Tashih adayları çıkarılır.
5. **Öğrenme raporu yazılır** (şablon §5). Her öneri kanıt, örnek sayısı, katman ve etki içerir.
6. **Onay → işle.**
   - Katalog, JSON ve kart sayfası güncellenir.
   - Sürüm numarası artar, değişiklik günlüğüne kayıt düşülür.
   - İlgili skill'in kural dosyası yenilenir.

**Bağlamlar kural değildir.** Kaynaktaki bilim hikâyesi, gündelik hayat örneği, deney ve gerçek veri öneri eşiklerine girmez; Bağlam Bankası'na aday olur (`soru-havuzu/baglam-bankasi/`, K2). Adaylar `baglam-motoru` skill'inin Ekle adımlarıyla yazılır, tek onayla eklenir.

**Öneri eşikleri:**

| Öneri | Eşik |
|---|---|
| Yeni alt biçim / uyaran (K2) | ≥ 2 farklı kaynakta, toplam ≥ 5 örnek; ya da 1 resmî kaynak |
| Oran değişikliği (K1) | ≥ 3 kaynak ortalaması standarttan anlamlı sapıyor (ör. ±5 puan) ve resmî kaynakla çelişmiyor |
| Çekirdek değişikliği (K0) | Resmî kaynak gerektiriyorsa (ör. ÖSYM formatı değişti) ya da kullanıcı açıkça isterse; ikisinde de ayrıca onay sorulur |
| Tashih | Tek örnek yeter; kimyasal ya da akademik doğrulama zorunlu |

---

## 4. Branş aktarımı (Ö3) — kimyadan ne taşınır?

Örneksiz bir branşta motor önce o branşın **programını** okur (ÖÇ, alan becerisi kodları, tema ders saatleri). Ardından aşağıdaki aktarım matrisini uygular.

| Kimyadaki kural | Aktarım | Not |
|---|---|---|
| Sınıf1–5, Tip1–6, ESınıf, ETip, DTür eksenleri | **Aynen** | Ders bağımsız tasarlandı |
| A1–A3 harf dengesi, olumsuz/öncüllü sınırları, A9–A10 | **Aynen** | |
| A8 hesap ≥ %15 | **Uyarla** | Matematik/fizikte "işlem" oranı branşa göre belirlenir. Türkçe/tarihte yerine "metin/belge uyaranı" oranı gelir. 🟡 |
| FBAB beceri kodları | **Uyarla** | Fizik ve biyolojide FBAB ortak. Diğer derslerde o dersin alan becerisi kodları programdan alınır. |
| Tip6 deney / ETip8 Deney föyü | **Uyarla** | Fen derslerinde aynen. Tarih/coğrafyada "kaynak/belge/harita inceleme föyü", Türkçede "metin inceleme föyü" olur. 🟡 |
| G/TB uyaran çeşitleri | **Uyarla** | Grafik ve tablo ortak. Branşa özgü uyaran adayları eklenir (harita, zaman çizelgesi, şiir/metin, geometrik şekil). 🟡 |
| GİS YKS oranı formülü | **Aynen** | Konu ağırlıkları o branşın programından hesaplanır |
| DTür4 dağılım | **Aynen** | `Deneme_Katalogu.md` §1b tablosundaki branş payı (ör. Fizik TYT 7, AYT 14) |
| OYSS senaryo kuralları | **Aynen** | Branşın MEB tablosu yüklenince |
| Kimyaya özgü tashih kontrolleri (formül, birim, izotop) | **Branşa göre yeniden** | Her branşın doğruluk kontrol listesi ayrı yazılır |

**Aktarım çıktısının işaretlenmesi:** 🟡 kural kullanılarak üretilen her soru, etkinlik ve denemenin künyesinde "aktarım" yazar. O branşın ilk örnek kaynağı geldiğinde Ö2 çalışır ve 🟡 kurallar 🟢'ye ya da düzeltmeye gider.

---

## 5. Öğrenme raporu şablonu

```
ÖĞRENME RAPORU · <tarih> · <ders/sınıf> · Durum: Ö1/Ö2/Ö3
Kaynaklar: <ad · tür · resmî/piyasa · sayfa/örnek sayısı>
1. Eşleme özeti      : parça sayısı, eksen dağılımı, eşlenemeyen (aday) sayısı
2. Sapma tablosu     : kural | standart | kaynak | fark | yorum
3. Öneriler          : # | tür (Ekle/Ayarla/Uyar/Tashih/Aktar) | katman K0–K3 | kanıt (örnek, sayfa) | etki
4. Tashih listesi    : kaynak | sayfa | hata | doğrusu | dayanak
5. Değişmeyenler     : kaynakta görüldüğü hâlde bilinçli olarak alınmayanlar ve gerekçesi
6. Onay sorusu       : tek onay (K0 maddeleri ayrı)
```

---

## 6. Demolar — bu oturumda gerçekte yaşanan öğrenme döngüleri

| # | Girdi | Durum | Öğrenilen (katman) | Sonuç |
|---|---|---|---|---|
| 1 | 6 piyasa soru bankası | Ö1 | Tip3h–3l alt biçimleri, G-i/G-j uyaranları, TB-e (K2) · Test Yapısı A1–A10 (K1) · Tashih: Ulti 9 F3 s.29 HgCl→Hg₂Cl₂, F2 s.39 ⁸Be (KK5) | ✅ İşlendi |
| 2 | ~127 PDF (1.998 etkinlik) | Ö1 (yeni motor) | ESınıf1–6, ETip1–11, anatomi (K0, ilk kurulum) | ✅ İşlendi |
| 3 | MEB senaryo tabloları + LGS belgesi + ÖSYM yapısı | Ö1 / resmî | DTür3 senaryo kuralı, P-LGS, tam dağılımlar (K0 kurulum) · GİS YKS oranı (kullanıcı kararı) | ✅ İşlendi |
| 4 | *Örnek:* Fizik 10, örneksiz | Ö3 | §4 matrisiyle Fizik profili: FBAB aynen, deney aynen, hesap oranı 🟡, konu ağırlıkları fizik programından, TYT 7 / AYT 14 | Fizik programı yüklenince üretilir |

**Demo 5 (hayalî Ö1 senaryosu):** Kimyaya yeni bir 11. sınıf soru bankası gelsin ve sorularının %9'u "grafikten hız denklemi türetme" olsun. Bu biçim bizde yalnız Tip5 genel kapsamında. Rapor şunları yazar:
- **Ekle K2:** Tip5e "Veriden yasa türetme" (kanıt: 34 örnek, 2 kaynak).
- **Ayarla K1 (aday):** Bu ÖÇ'de hesap oranı %15 → %25; öneri üç kaynak toplanınca yapılır.
- **Tashih:** s.112'deki birim hatası.

Çekirdeğe dokunulmaz; tek onayla işlenir.

---

## 7. Uygulama: skill'ler ve site

- **Skill düzeni:**
  - `soru-motoru`, `test-motoru`, `etkinlik-motoru`, `deneme-motoru`, `konu-motoru`: üretim skill'leri. Kuralları katalog ve JSON'dan okurlar. `baglam-motoru` onlara olayı verir.
  - `motorlari-egit`: öğrenme skill'i. Kaynağı alır, §3 akışını çalıştırır, öğrenme raporu üretir. Onaydan sonra katalog ve JSON'u günceller.
- **Branş profilleri:** `brans/<ders>.json` dosyalarında tutulur: ÖÇ'ler, beceri kodları, konu payları, uyarlamalar ve güven etiketleri. Kimya ilk 🟢 profil olur.
- **Değişiklik günlüğü:** `Ogrenme_Gunlugu.md` (tarih · kaynak · öneriler · onay · sürüm).
- **Kart sayfası:** yeni "Motorları Eğit" sekmesi. Katmanlar, akış, branş profilleri (🟢/🟡/⚪) ve son öğrenme raporları burada görünür.
- **Site:** yönetici için "Motorları Eğit" yükleme alanı (dosya + künye formu). Rapor ekranında öneriler tek tek ya da toplu onaylanır.

---

## 8. Kurulum durumu
- ✅ Katalog, JSON `motorlari_egit` bölümü ve kart sekmesi (06.12.2026)
- ✅ [Ogrenme_Gunlugu.md](Ogrenme_Gunlugu.md): döngü 1–3 geriye dönük kaydedildi
- ✅ [brans/kimya.json](brans/kimya.json): 🟢 ilk profil
- ✅ Skill dosyaları: soru-motoru, test-motoru, etkinlik-motoru, deneme-motoru, konu-motoru, baglam-motoru, motorlari-egit

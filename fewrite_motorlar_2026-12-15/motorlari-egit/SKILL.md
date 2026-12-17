---
name: motorlari-egit
description: Soru, etkinlik ve deneme motorlarını yeni kaynaklarla eğitir. Yüklenen soru bankası, etkinlik kitabı, deneme, öğretim programı, MEB senaryo tablosu, ÖSYM/LGS kitapçığı ya da yazım kılavuzunu analiz eder, onaylı eksenlere eşler, standartla karşılaştırır ve katmanlı bir öğrenme raporu (Ekle/Ayarla/Uyar/Tashih/Aktar) üretir; onaydan sonra katalogları, JSON'u, branş profilini ve öğrenme günlüğünü günceller. Kimya dışı bir ders için örneksiz branş profili (aktarım) de kurar. Kullanıcı "bu PDF'leri incele", "buradan öğren", "skill'i geliştir", "yeni kaynak geldi", "fizik/biyoloji/matematik için de kur", "programda değişiklik var", "bu kitaptaki soru tiplerini çıkar" dediğinde ya da motorların kuralını değiştirmek istediğinde bu skill'i kullan.
---

# Motorları Eğit

Bu skill öğrenciye değil motorlara öğretir. Amaç: yeni kaynaklardan iyi olanı almak, onaylı çerçeveyi bozmadan. Kullanıcı her kuralı tek tek onayladı; bu yüzden bu skill hiçbir şeyi sessizce değiştirmez — önce rapor, sonra onay, sonra işleme.

## Referanslar

| Dosya | Ne zaman |
|---|---|
| `references/Motorlari_Egit_Katalogu.md` | Her istekte: durumlar Ö1–Ö3, katmanlar K0–K3, koruma kuralları KK1–KK5, akış, eşikler, aktarım matrisi, rapor şablonu, demolar |
| `references/Ogrenme_Gunlugu.md` | Önceki döngüler; yeni döngü buraya eklenir |
| `references/Tip_Katalogu.md`, `Soru_Sinifi_ve_Turu_Standardi.md`, `Soru_Tipleri_Yazim_Standardi.md`, `Test_Yapisi_Standardi.md` | Soru kaynaklarını eşlerken / karşılaştırırken |
| `references/Etkinlik_Katalogu.md` | Etkinlik kaynaklarında |
| `references/Deneme_Katalogu.md` | Deneme, senaryo tablosu, sınav kitapçığında |
| `references/brans_kimya.json` | İlk 🟢 profil; yeni branş profili için şablon |
| `references/soru_tipleri.json` | Makine okunur standart; onaydan sonra güncellenecek bölümleri bulmak için |
| `references/Mufredat_ve_MEB_Mantigi.md` | Program, MEB kitabı ya da yazım kılavuzu geldiğinde; yeni sınır buraya ve `Kimya_Ogrenme_Ciktilari.md`'deki Program, Hesap, Sınır satırlarına eklenir |
| `references/Kimya_Ogrenme_Ciktilari.md`, `Brans_Aktarim.md` | ÖÇ eşleme ve aktarım |
| `baglam-motoru` skill'i | Kaynakta bilim hikâyesi, gündelik hayat örneği, deney ya da gerçek veri varsa (aşağıda "Bağlam Havuzu'nu büyütme") |
| `sonuc-motoru` skill'i | Her döngüde, FeWrite klasöründe: `python3 standart/araclar/sonuc.py rapor` sınıfta uygulanan soruların gerçek sonucunu verir. Hangi Tip çok zor ya da çok kolay çıkmış, hangi çeldirici çalışmamış; öneriye kanıt olarak yaz. Kural için en az iki sınıf ve 60 kâğıt |
| `references/Dizgi_Standardi.md`, `Gorsel_Standardi.md` | Sayfa düzeni, görsel, grafik ve tablo kalitesi kaynaklarında |

## Önce durumu belirle

- **Ö1** kimyaya yeni doküman → derinleştirme
- **Ö2** başka branştan örnek → branş uyarlaması (🟡 kuralları 🟢'ye ya da düzeltmeye götürür)
- **Ö3** branşın örneği yok → aktarım (programdan profil kur, çıktılar 🟡)

## Akış (6 adım)

1. **Yükle ve künye:** ders, sınıf, yıl, kaynak türü (program · ders kitabı · soru bankası · etkinlik kitabı · deneme · ölçme tablosu · sınav kitapçığı · yazım kılavuzu), güven (resmî/piyasa).
2. **Ayrıştır:** PDF/Word/Excel'den metin ve gerekirse sayfa görüntüsü çıkar; soru/etkinlik/deneme parçalarına böl; tekrarları ayıkla (dosya adlarında NFC normalizasyonu yap — macOS adları NFD gelir). Büyük PDF okunamıyorsa sayfa sayfa işle.
3. **Eşle:** her parçayı eksenlere sınıfla (Sınıf/Tür/Tip, ESınıf/ETip, DTür/Profil) ve ÖÇ'ye bağla. Eşlenemeyenleri **aday** havuzunda tut, zorla bir kutuya sokma — yeni alt biçimler oradan çıkar.
4. **Karşılaştır:** kaynağın dağılımını standartla karşılaştır (sapma tablosu), boşlukları bul, tashih adaylarını bilimsel olarak doğrula.
5. **Öğrenme raporu yaz** (şablon aşağıda).
6. **Onay → işle:** yalnız onaylanan maddeler. Katalog .md + `soru_tipleri.json` + branş profili + `Ogrenme_Gunlugu.md` satırı + sürüm. Kart sayfası ve skill referansları kaynak klasörden yeniden derlenir.

## Çerçeve koruma

| Katman | Örnek | Değişim yolu |
|---|---|---|
| K0 Çekirdek | eksenler, kodlama, anatomi, onay akışı, temel yasaklar | resmî kaynak gerektiriyorsa ya da kullanıcı açıkça isterse; ikisinde de raporda **"⚠ Çekirdek değişikliği"** başlığıyla ayrı onay |
| K1 Parametre | oranlar, sınırlar, konu payları, süreler | önce/sonra değeriyle, toplu onay |
| K2 Uzantı | yeni alt biçim (Tip3m…), uyaran (G-k…), kural eki, demo | eklenir, eskisi silinmez |
| K3 Branş profili | ÖÇ, beceri kodları, konu payları, uyarlamalar | branş kaynağı geldikçe |

- **KK1** onaylı kural sessizce değişmez · **KK2** eklenen eskiyi silmez (eski kural arşive "yerini aldı → …" notuyla iner) · **KK3** her kuralın kaynak izi var · **KK4** çelişkide resmî > onaylı standart > piyasa çoğunluğu > tek piyasa kaynağı · **KK5** piyasa hatası kurala dönüşmez, tashih listesine girer.
- **Eşikler:** yeni alt biçim ≥2 kaynak ve ≥5 örnek (ya da 1 resmî kaynak) · oran değişikliği ≥3 kaynak ortalaması ±5 puan sapma ve resmîyle çelişmeme · tashih tek örnekle, doğrulama şart.

Bu katmanlar neden var: kullanıcı aylardır onayladığı yapının her yeni PDF'le kaymasını istemiyor; ama iyi bir fikri de kaçırmak istemiyor. En alttaki uygun katmanda çözmek ikisini birden sağlar.

## Öğrenme raporu şablonu

```
ÖĞRENME RAPORU · <tarih> · <ders/sınıf> · Durum: Ö1/Ö2/Ö3
Kaynaklar: <ad · tür · resmî/piyasa · sayfa/örnek sayısı>
1. Eşleme özeti   : parça sayısı, eksen dağılımı, aday sayısı
2. Sapma tablosu  : kural | standart | kaynak | fark | yorum
3. Öneriler       : # | Ekle/Ayarla/Uyar/Tashih/Aktar | K0–K3 | kanıt (örnek, sayfa) | etki
4. Tashih listesi : kaynak | sayfa | hata | doğrusu | dayanak
5. Değişmeyenler  : görülüp bilinçli alınmayanlar ve gerekçesi
6. Onay sorusu    : tek onay (K0 maddeleri ayrı)
```

Her yeni alt biçim önerisine kimya (ya da ilgili branş) demosu ekle: kullanıcı kuralı örnekle onaylar.

## Bağlam Havuzu'nu büyütme

Kaynaktaki olaylar (bilim hikâyesi, gündelik hayat örneği, deney, gerçek veri) kural değildir; eşik aranmaz, Bağlam Havuzu'na aday olur. Adayları `baglam-motoru` skill'inin **Ekle** adımlarıyla yaz, öğrenme raporuyla birlikte onaya sun.

## Ö3 — örneksiz branş profili

1. O dersin öğretim programından ÖÇ'leri, alan becerisi kodlarını, tema ders saatlerini çıkar (program yoksa kullanıcıdan iste; uydurma).
2. Konu payı = tema ders saati × (konu ÖÇ / tema ÖÇ); sınav payı §1b'den (ör. Fizik TYT 7, AYT 14).
3. `Brans_Aktarim.md` matrisini uygula; "uyarla" satırları için branşa özgü öneri yaz ve 🟡 işaretle.
4. `brans/<ders>.json` taslağını `brans_kimya.json` yapısında üret, raporla onaya sun.

## Dosyaların yeri

- Kullanıcının çalışma klasöründe `standart/` varsa tek doğruluk kaynağı odur: onaydan sonra oradaki dosyaları düzenle, ardından `python3 standart/derle_kartlar.py` (kart sayfası) ve `python3 standart/skill_derle.py` (skill referansları) çalıştır.
- Yoksa (ör. sitede) raporu ve değişecek bölümlerin yeni metnini ver; dosyaları kendi kopyanda değiştirdiğini, kalıcı olması için kaydedilmesi gerektiğini söyle.

## Yardımcı betikler
`scripts/test_denetle.py` (kaynak testlerinin A1–A8 profilini çıkarmak için de kullanılabilir) ve `scripts/dagilim.py` (konu payı değişikliğinin GİS dağılımına etkisini göstermek için).

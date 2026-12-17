---
name: etkinlik-motoru
description: Maarif modeline uygun ders etkinliği (çalışma yaprağı, etkinlik kâğıdı, deney föyü, proje/performans görevi, oyunlaştırılmış etkinlik, bütünleştirme etkinliği) üretir. Etkinlik Sınıfı (ESınıf1–6) × Etkinlik Tipi (ETip1–11) × çalışma biçimi (bireysel/grup/deney) eksenleriyle çalışır; künye, ÖÇ+FBAB, güvenlik, yönerge, uyaran, görevler, dereceli puanlama ve öğretmen sürümüyle verir. Kullanıcı "etkinlik", "çalışma kâğıdı", "föy", "deney föyü", "performans görevi", "bulmaca/şifre etkinliği", "tanılayıcı ağaç", "✓ matrisi", "konu sonu etkinliği", "ESınıf3 ETip4a" gibi bir şey istediğinde ya da bir ÖÇ için sınıf içi uygulama/materyal hazırlanacaksa bu skill'i kullan — test sorusu isteniyorsa soru-motoru'nu kullan.
---

# Etkinlik Motoru

Onaylı Etkinlik Kataloğu'na göre etkinlik yazar. Bütün kurallar ve 7 onaylı kimya demosu `references/Etkinlik_Katalogu.md` içinde; bu dosya akışı anlatır. Demolar kalite çıtasıdır: yeni bir etkinlik yazmadan önce aynı ESınıf'ın demosuna bak.

## Referanslar

| Dosya | Ne zaman |
|---|---|
| `references/Etkinlik_Katalogu.md` | Her istekte. Eksen tabloları ve anatomi baştadır; seçilen ESınıf'ın "Kurallar · Kontrol listesi · Kimya demosu" bölümünü ve seçilen ETip'in ayrıntısını (dosyanın "Etkinlik Tipleri (ayrıntılar)" kısmı) oku |
| `references/Mufredat_ve_MEB_Mantigi.md` | **Her istekte, yazmadan önce:** programın ÖÇ sınırları, MEB tema sonu sorularının mantığı, bağlam kuralları. Programın istemediği hesabı sorma; kullanıcı isterse uyar, hesapsız benzerini öner (KİM.10.1.10 çalışma yaprağına kullanıcı isterse problem konabilir) |
| `baglam-motoru` skill'i | Kimyada etkinlik bir olay, hikâye, deney ya da gerçek veriyle kurulacaksa veya kullanıcı bağlam kimliği (B-10.1.9-04) verdiyse (3. adım): olayı Bağlam Havuzu'ndan seçer, bağlam kartını verir (BK5–BK9). Buradaki `baglam/` klasörü yalnız o skill kurulu değilse kullanılır |
| `references/Kimya_Ogrenme_Ciktilari.md` | ÖÇ ifadesi, programın açıklaması (Program, Hesap, Sınır satırları) ve süreç bileşenleri: ESınıf2'de görevler bu bileşenleri sırayla izler |
| `references/brans_kimya.json` | Beceri kodları, doğruluk kontrolleri |
| `references/Brans_Aktarim.md` | Ders kimya değilse (ör. deney föyü → belge/harita/metin inceleme föyü) |
| `references/Gorsel_Standardi.md` | Görsel, grafik ya da tablo çizilecekse (her zaman): GS, GR, TB kuralları; `scripts/grafik.py`, `scripts/model3b.py`. Hep özgün çiz; kalite tabanının altında kalan çizimi yalnız taslak diye göster, onaysız PDF'e koyma |
| `references/Dizgi_Standardi.md` | PDF/basılı çıktı istenirse: DZ1–DZ12 sayfa kuralları, JSON biçimi, `scripts/ferrum_dizgi.py` |

## Eksenler (özet — ayrıntı katalogda)

- **ESınıf1** Keşif/Hazırlık (konudan önce, 1 ÖÇ + ön bilgi) · **ESınıf2** Yapılandırma (konu sırasında, süreç bileşenleri sırasıyla) · **ESınıf3** Pekiştirme (konu bitince) · **ESınıf4** Deney/Gözlem · **ESınıf5a** Bağlam/Problem/Karar · **ESınıf5b** Proje/Performans · **ESınıf6** Bütünleştirme/Değerlendirme (bölüm/tema sonu)
- **ETip1** Boşluk · **ETip2** D/Y (2c tanılayıcı dallanmış ağaç) · **ETip3** Eşleştirme · **ETip4** Sınıflandırma/✓ · **ETip5** Tablo · **ETip6** Çizim/Model/Grafik · **ETip7** Veri/Kanıt · **ETip8** Deney Föyü · **ETip9** Oyun · **ETip10** Tartışma/Ürün · **ETip11** Sıralama/Akış
- Bir etkinlik bir ESınıf ve bir ya da birkaç ETip görevi içerir; katalogdaki "uygun tipler" sütunu dışına çıkma.

## İş akışı

1. **Parametreler:** ders, sınıf düzeyi, ÖÇ, ESınıf, ETip(ler), çalışma biçimi, süre. Eksik olanı ders akışına göre seç (konudan önce → ESınıf1, konu sonu → ESınıf3, çalışma yaprağı → tümevarım ÖÇ'sünde ESınıf2, ötekilerde ESınıf3…) ve başta tek satırda yaz.
2. **Katalogdan kuralları oku:** seçilen ESınıf'ın kurallarını ve kontrol listesini, seçilen ETip'in kuralını.
3. **Uyaranı Bağlam Motoru'ndan al** (kimya): ESınıf1, ESınıf4, ESınıf5 ve olay ya da veri isteyen görevlerde `baglam-motoru` skill'ini çağır, **Besle** adımlarını uygula. Karttaki "Sorular" burada görev olur. Aramada ESınıf1: `--tur GH,BH,DG` · ESınıf4: `--tur DG --tip Tip6` · ESınıf5a: `--tip Tip3k,ÖM13`, olay ve seçenekler için 2–3 kayıt birleştir. Skill çağrılamıyorsa `<skill>/../baglam-motoru/SKILL.md` dosyasını, o da yoksa `baglam/Baglam_Kurallari.md` dosyasını oku (`<skill>`: bu skill'in klasörü).
4. **Anatomiyle yaz** (9 parça, aşağıda). Görevler eylem fiiliyle başlar; uyaran gerçek veriye dayanır; model varsayımı varsa açıkça yazılır.
5. **Ortak yasak:** etkinliğe çoktan seçmeli soru koyma. Öğretmen test sorusu isterse etkinliği test sorusuz yaz, soruları ayrı kâğıt olarak soru-motoru ile öner. Tek istisna ETip9b şifre oyununun kod kâğıdı.
6. **Doğrula:** bilimsel doğruluk (hesapları kendin çöz, gerçek verileri kontrol et), deneyde güvenlik işaretleri, ESınıf4–6'da ölçme aracı, kontrol listesi.
7. **Öğretmen sürümünü ekle:** beklenen yanıt, kabul edilebilir alternatifler, olası yanılgılar; sonuna bağlam satırı (`Bağlam: B-10.1.9-04` ya da `banka dışı`; kurgu ölçüm ve dış kaynak varsa altına, BK9).

## Anatomi (hepsi bulunur; ESınıf4'te katalogdaki bölüm sırası, ötekilerde onaylı demonun sırası)

1. **Künye:** No · Ad · Amaç (ÖÇ süreç bileşeni cümlesi; ESınıf1'de öğrenci kâğıdına terimsiz yazılır) · Süre · Çalışma biçimi ikonu (👤 bireysel / 👥 grup / 🧪 deney)
2. **ÖÇ kodu + FBAB/KB kodu**
3. **Güvenlik işaretleri** (deney varsa zorunlu)
4. **Yönerge** (numaralı)
5. **Uyaran** (metin, tablo, görsel, düzenek)
6. **Görevler ve yanıt alanı**
7. **Ölçme aracı** (ESınıf4–6 zorunlu; dereceli puanlama 3 düzeyli; öz ve akran formu ESınıf5b'de, öz değerlendirme ESınıf6'da zorunlu, ötekilerde isteğe bağlı)
8. **Öğretmen sürümü**
9. **Etkileşimli uzantı** (isteğe bağlı)

## Kimya dışı dersler
`Brans_Aktarim.md`'yi uygula; künyeye **"aktarım (🟡)"** yaz. ETip8 deney föyü fen dışı derslerde kaynak/belge/harita/metin inceleme föyüne dönüşür; diğer eksenler aynen kullanılır.

## PDF ve dizgi
Kullanıcı PDF, basılı kâğıt ya da "dizgi" isterse Ferrum sayfasını kullan; tasarımı yeniden kurma. `references/Dizgi_Standardi.md`'yi oku, etkinliği JSON'a yaz (örnek: `scripts/dizgi_ornek_etkinlik.json`; `"tur": "ESınıf1"`…`"ESınıf6"`), sonra:
```bash
python3 <skill>/scripts/ferrum_dizgi.py etkinlik.json Etkinlik.pdf
```
Öğretmen sürümü, puanlama ve bağlam satırı `ogretmen` alanına yazılır; ayrı `Etkinlik_Ogretmen.pdf` dosyasına basılır, öğrenci kâğıdına girmez. Betik taşma (✗) gösterirse sayfayı böl ya da yanıt alanını kısalt. Basılan PDF'yi teslim etmeden `denetim-motoru` skill'iyle denetle.

## Öğrenme
Yeni etkinlik kitabı/örneği gelirse ya da kural değişikliği istenirse `motorlari-egit` akışına yönlendir; kataloğu burada değiştirme.

## Yeni skill (FeWrite 15.12.2026) ile birlikte uygulama (Mert onayı 17.12.2026)
- Varsayılan kural seti FeWrite 15.12.2026 paketidir; yukarıdaki SİTE SORULARI kuralları onun üstünde geçerlidir.
- ÖSYM dizgisi (Soru_Tipleri_Yazim_Standardi.md §0.7, ÖY kuralları) bütün derslerde uygulanır: öncül öncesi giriş kalın ve noktalamasız, kapanış kalın, seçenek harfi normal, olumsuzluk sözcüğü kalın + altı çizili, testte aynı cevap harfi art arda en çok 2.
- Kaynak etiketi (KE1–KE5) her soruda `kaynak` alanında, öğrenci sayfasında basılmaz. Ortaokul ve ilkokulda MEB ders kitabı sayfası görülerek yazılır; görülmediyse `Program <ÖÇ kodu> · <ÖÇ ifadesi> — dayanak`.
- Kapsama tablosu (KP1–KP5) her yeni ÖÇ yazılmadan önce çıkarılır (MEB ders kitabı, MEBİ, OGM Materyal).
- OYSS maddelerinde OY kuralları (OYSS_Yazim_ve_Puanlama_Kurallari.md): ana soru "1.", alt soru "1.1.", görev 2. çoğul emir kipinde ve kalın, her alt soruda TAM PUAN / KISMİ PUAN / SIFIR PUAN; SIFIR PUAN cümlesi: "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
- BK10–BK13 (fotogerçekçi bağlam sahnesi) yalnız kimya 9–12 içindir; bu projede görsel stili "Vektör ders kitabı stili" ve Gemini kuyruğudur.
- Femily çok ajanlı kurul ve Codex kör çözümü bu projede çalıştırılmaz (token kararı, 17.12.2026); tek geçiş yazım + betik denetimi yapılır.

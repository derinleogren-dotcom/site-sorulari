# LGS soru yapısı sayımı (MEB ÖDSGM, 2024 ve 2025)

## Kaynaklar (yalnız resmî MEB kopyaları)

| Yıl | Belge | URL |
|---|---|---|
| 2025 (15 Haziran) | MEB haberi | https://www.meb.gov.tr/lgs-kapsamindaki-merkezi-sinav-tamamlandi-soru-kitapciklari-yayimlandi/haber/37522/tr |
| 2025 | Sözel kitapçık (A), 33 s. | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/06/lgs/2025sozel.pdf |
| 2025 | Sayısal kitapçık (A), 33 s. | https://cdn.eba.gov.tr/yardimcikaynaklar/2025/06/lgss/2025sayisal.pdf |
| 2024 (2 Haziran) | MEB haberi | https://www.meb.gov.tr/lgs-kapsamindaki-merkezi-sinav-tamamlandi-soru-kitapciklari-yayimlandi/haber/33944/tr |
| 2024 | Sözel kitapçık (A), 25 s. | https://cdn.eba.gov.tr/yardimcikaynaklar/2024/06/lgs/2024sozel.pdf |
| 2024 | Sayısal kitapçık (A), 33 s. | https://cdn.eba.gov.tr/yardimcikaynaklar/2024/06/lgs/2024sayisal.pdf |

- **2023:** Kitapçığı aramadım, bu yüzden sayıma girmedi.
- **2026:** Sınav 13 Haziran 2026'da yapıldı ve kitapçıklar meb.gov.tr'de yayımlandı (haberlere göre). Bağlantıyı 2024–2025 düzenine göre tahmin ettim ama `cdn.eba.gov.tr/.../2026/06/...` adresi 404 döndü. Bu yıl da sayılmadı.

**Yöntem:**
- Dört PDF'nin 116 soru sayfasının tamamını görüntü olarak tek tek inceledim. Uyaran, kök, seçenek ve sayfa düzeni bu görüntülerden sayıldı.
- Kelime sayıları pypdf ile çıkarılan metinden makineyle sayıldı. Soru numarasından "A)" seçeneğine kadar olan kısım sayıldığı için **şekil ve tablo etiketleri de sayıya girer**.
- Seçenekler sayılmadı. Seçenek başına ortalama kelime ayrıca verildi.
- Sınav düzeni: Sözel bölümde 50 soru 75 dakikada çözülür (Türkçe 20, İnkılap 10, Din 10, İngilizce 10). Sayısal bölümde 40 soru 80 dakikada çözülür (Matematik 20, Fen 20).
- Seçenek sayısı sayıldı: **180 sorunun 180'inde 4 seçenek (A–D)** var.

Kısaltmalar:
- **M:** metin, paragraf, şiir ya da alıntı
- **Ş:** çizim, şekil, resim ya da fotoğraf
- **T:** tablo
- **G:** grafik
- **D:** diyagram, şema ya da harita
- **B:** gerçek hayat belgesi (diyalog, mesaj, afiş, ilan, kart, konuşma balonu)
- **K:** yalnız kök (uyaransız; öncüller kökün içinde olabilir)

"Görsel içeren" sayısı; kökte, öncülde ya da seçenekte Ş, T, G ya da D bulunan soruları kapsar.

---

## 1. Özet tablo: ana uyaran (tek etiket), ham sayı (2024 / 2025), iki yılın yüzdesi

| Ders (n/yıl) | M | Ş | T | G | D | B | K | Görsel içeren soru |
|---|---|---|---|---|---|---|---|---|
| Türkçe (20) | 15/16 → **%77,5** | 1/1 → %5 | 1/1 → %5 | 1/1 → %5 | 0/0 | 0/0 | 2/1 → %7,5 | 3/3 → **%15** |
| Matematik (20) | 0/0 | 12/13 → **%62,5** | 2/1 → %7,5 | 2/3 → %12,5 | 0/0 | 0/0 | 4/3 → %17,5 | 16/17 → **%82,5** |
| Fen (20) | 9/3 → %30 | 6/10 → **%40** | 0/2 → %5 | 1/1 → %5 | 3/4 → %17,5 | 0/0 | 1/0 → %2,5 | 13/17 → **%75** |
| İnkılap (10) | 9/8 → **%85** | 0/0 | 1/1 → %10 | 0/0 | 0/1 → %5 | 0/0 | 0/0 | 1/2 → %15 |
| İngilizce (10) | 3/3 → %30 | 1/0 → %5 | 0/1 → %5 | 0/0 | 0/2 → %10 | 5/4 → **%45** | 1/0 → %5 | 5/6 → **%55** |
| Din (10) | 8/6 → %70 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 2/4 → %30 | 0/0 → %0 |

Grafik türleri (sayıldı):
- **Türkçe:**
  - 2024: yığılmış sütun (yüzde) 1
  - 2025: gruplu sütun 1
  - Seçeneklerde de grafik var: 2024'te 4 çizgi grafik seçenek olarak verildi.
- **Matematik:**
  - Sütun: 2024'te 1, 2025'te 2 (biri kareli zeminde)
  - Doğrusal çizgi: 2024'te 1, 2025'te 1
  - Daire: 2024'te 0, 2025'te 1 (2025'in 20. sorusu sütun ve daireyi birlikte kullanır)
- **Fen:** Çizgi grafik 2024'te 1, 2025'te 1.

Süs mü, işlevsel mi (sayıldı; bu ayrım benim yargım):
- Matematik ve Fen'deki görsellerin çok büyük kısmı işlevsel, yani soru görselsiz çözülemez. Süsü ağır basanlar:
  - Matematik: 2024/13 (koşucu figürü), 2025/7 (uçak resimleri), 2025/14 (traktör)
  - İngilizce: 2024/7, 8, 10 (karakter yüzleri), 2025/6 (tanıtım fotoğrafı)
- Toplam süs: 7 soru. Kalan tüm görseller işlevsel.

## 2. Kök tipi, seçenek ve bağlam (ham sayı 2024 / 2025 → iki yılın yüzdesi)

| Ders | Olumsuz kök | Öncüllü (I–III/IV) | "Kesinlikle" | Görsel/belge seçenek | Bağlam (senaryo/durum) | Karakter adı | Ort. kelime (aralık) 2024 · 2025 | Seçenek başına ort. kelime 2024 · 2025 |
|---|---|---|---|---|---|---|---|---|
| Türkçe | 9/5 → **%35** | 1/1 → %5 | 0/1 | 2/2 → %10 | 4/6 → %25 | 0/2 | 62 (6–201) · 69 (10–157) | 13,8 · 11,1 |
| Matematik | 1/1 → %5 | 0/0 | 0/0 | 3/1 → %10 | 12/10 → **%55** | 3/1 | 53 (5–99) · 61 (11–119) | 3,5 · 2,5 |
| Fen | 1/2 → %7,5 | 10/8 → **%45** | 2/4 → %15 | 4/0 → %10 (ayrıca 2025'te 2 soruda görsel öncül) | deney/etkinlik 8/8 → %40 | — | 82 (18–142) · 85 (32–187) | 5,7 · 8,9 |
| İnkılap | 2/1 → %15 | 2/2 → %20 | 0/0 | 1/0 (tablo) | tarihsel metin; gündelik senaryo 0 | — | 67 (14–103) · 73 (30–105) | 7,8 · 6,0 |
| İngilizce | 4/7 → **%55** | 0/0 | 1/1 ("DEFINITELY NOT", "false") | 2/1 → %15 | 10/10 → **%100** (her soru bir durum içinde) | 7/5 → %60 | 47 (29–77) · 74 (30–103) | 9,7 · 4,7 |
| Din | 2/1 → %15 | 4/3 → **%35** | 0/0 | 0/0 | anekdot/olay 3/4 | — | 64 (33–98) · 58 (10–95) | 6,2 · 9,3 |

Diğer kök tipleri (sayıldı):
- **Eşleştirme:** Din 2024/4 (ayet–peygamber sıralı eşleştirme tablosu) 1; İngilizce 2025/4 (yer değiştirecek iki kelime) 1.
- **Sıralama:** Matematik 2024/12 (açıları sıralama) 1.
- **"Ulaşılabilir/ulaşılamaz/söylenebilir/söylenemez":**
  - İnkılap: 3/5, yani 20 soruda 8 (%40)
  - Türkçe: 2024/13 ve 2025/13, yani 2
  - Din: 2024/7–8, 2025/10, yani 3
- **"Olabilir" kökleri** (çok çözümlü durumda biri istenir) belirgin: Türkçe 15 (tablo/grafik seçme), Matematik 2024/5, Fen 2024/5, 9, 14, 15.

Seçenek uzunluğu (sayıldı, soru adedi 2024 / 2025):
- **Türkçe:**
  - kelime/öbek 2/2
  - I–IV numarası 4/4
  - sayı 0/1
  - cümle ya da dize 7/8
  - paragraf 5/3
  - görsel (tablo, grafik, şekil) 2/2
- **Matematik:**
  - Yaklaşık %80'i sayı: tam, ondalık, kesir, köklü, üslü.
  - cebirsel ifade 2/2
  - eşitsizlik 0/1
  - harf üçlüsü 0/1
  - sıralama ifadesi 1/0
  - görsel 3/1
- **Fen:**
  - cümle 8/10
  - öncül kombinasyonu 10/8
  - şekil 4/0
  - kısa terim/genotip 1/1
- **İngilizce:**
  - kişi adı 1/5
  - kelime/öbek 2/2
  - cümle 5/3
  - kart/ilan 2/0

**Sayfa düzeni** (sayıldı; sayfa başına soru = soru ÷ dersin sayfa sayısı):

| Ders | 2024 | 2025 | Düzen |
|---|---|---|---|
| Türkçe | 20/10 s. = 2,0 | 20/12 s. = 1,7 | İki sütun (2024: 6 s., 2025: 8 s.); tablo, grafik ve uzun paragraf soruları tam genişlik tek sütun (2024: 4 s., 2025: 4 s.) |
| İnkılap | 2,5 | 2,0 | Çoğu iki sütun; tablo ve diyagram tam sayfa |
| Din | 3,3 | 2,0 | İki sütun |
| İngilizce | 2,0 | 1,7 | Karışık; diyalog, harita ve tablo tam genişlik |
| Matematik | 1,3 | 1,4 | İlk sayfa iki sütun ve 4 kısa soru; kalan sayfalar tek sütunda 1–2 soru, bol boşluk |
| Fen | 1,5 | 1,4 | Karışık: düzenekli sorular tam genişlik, metin ağırlıklı sorular iki sütun |

## 3. Derse özgü sayımlar (madde 6)

**Türkçe** (2024 / 2025; toplam 40):
- Sözcük ve cümle anlamı: 6/3 = 9 (%22,5)
- Paragraf (ana düşünce, boşluk doldurma, düşünceyi geliştirme, metin türü, hikâye unsurları, şiir): 6/8 = 14 (%35)
- Söz sanatı: 0/1 = 1
- Dil bilgisi, yazım, noktalama ve anlatım bozukluğu: 5/5 = 10 (%25). Dağılım: anlatım bozukluğu 1/1, yazım 1/1, noktalama 1/1, fiilimsi/çatı 1/1, cümle türü 1/1.
- Sözel mantık ve görsel okuma (grafik, tablo, işlevsel çizim): 3/3 = 6 (%15). Bunların hepsi tam sayfa, 150–200 kelimelik sorulardır.
- Numaralı cümle ya da sözcük + "hangisinde/hangisi" kalıbı: 3/3

**Matematik:**
- Uyaransız kısa işlem sorusu: 4/3 (köklü ve üslü sayılar; sınavın ilk soruları)
- Kareli zemin: 1/2 (2024/6 kilim deseni ayrıca sayılmadı)
- Geometrik model kurma (kâğıt, çubuk, levha, silindir): 2024'te 7, 2025'te 8
- **İşlem yükü (TAHMİN, benim kodlamam):**

  | Yük | 2024 | 2025 |
  |---|---|---|
  | Kısa (1–2 adım) | 5 | 5 |
  | Orta (3–4 adım) | 8 | 7 |
  | Uzun (model kurma + çok adım) | 7 | 8 |

  Hesap küçük sayılarla yapılır. Yük, işlemde değil modeli kurmaktadır.

**Fen:**
- Deney/etkinlik senaryosu (öğrenci, deney, düzenek): 8/8 = 16 (%40)
- Deney düzeneği çizimi: 2024'te 4 (15, 18, 19, ayrıca 11 seçeneklerde), 2025'te 5 (5, 8, 14, 17, ayrıca 15 model)
- Açık değişken kontrolü ya da hipotez testi:
  - 2024'te 3 (10: hangi düzenek, 11: hipotezi destekleyen düzenek, 19: etkili değişkenler)
  - 2025'te 1 (8: bağımsız değişkeni değiştiren düzenek)
  - Değişken–sonuç ilişkisi de sayılırsa: 2024'te 4 (+6), 2025'te 3 (+3, 9, 12).
- Basit makine ve kuvvet düzeneği çizimi: 2/2
- Model ve şema (DNA, çaprazlama, besin ağı, azot döngüsü, periyodik tablo): 2024'te 4, 2025'te 5

**İngilizce** (2024 / 2025):

| Tür | 2024 | 2025 |
|---|---|---|
| Diyalog (iki ya da daha çok replik) | 2 | 1 |
| Konuşma balonu, görüş, mesaj, yorum | 2 | 3 |
| Afiş, ilan, davet kartı | 3 | 0 |
| Tablo | 0 | 1 |
| Harita, kavram haritası | 0 | 2 |
| Kısa metin (20–90 kelime) | 2 | 3 |
| Resimden ipucu | 1 | 0 |

Kökler tümüyle İngilizcedir ve %55'i "NOT / CANNOT / false" içerir.

**İnkılap:**
- Atatürk sözü, belge ya da edebî alıntıyla açılan soru: 5/4 = 9 (%45)
- Tablo: 1/1. 2024'teki tablo seçeneklerdedir (durum–sonuç).
- Akış şeması: 0/1

**Din:**
- Ayet ya da hadis alıntısı (kökte ya da seçenekte): 2024'te 5, 2025'te 4
- Uyaransız öncüllü bilgi sorusu: 2024'te 2, 2025'te 3

## 4. Tipik soru kalıpları (yapı; sorular kopyalanmadı)

**Türkçe**
1. **Paragraf + tek odaklı kök.** 40–90 kelimelik paragraf, ardından "anlatılmak istenen / boş bırakılan yere / kahramanın duygu durumu" kökü gelir. Seçenekler tam cümle ya da kısa paragraftır. Sınavın gövdesini bu kalıp oluşturur.
2. **Tam sayfa veri soruları (sözel mantık).** 100–200 kelimelik kural metni yanında tablo, grafik ya da işlevsel bir çizim (kilit, flüt, rüzgâr türbini) verilir. Kök "hangisi olabilir / getirilemez" diye sorar. Seçenekler çoğu kez tablo, grafik ya da şekildir.
3. **Numaralı metin.** Paragraftaki sözcük ya da cümleler I–IV ile işaretlenir. Kök "hangisinde yazım yanlışı yoktur / fiilimsi değildir / yüklemin yerine göre farklıdır" diye sorar. Seçenekler yalnız numaralardır.

**Matematik**
1. **Gerçek bağlamlı model.** Gündelik bir nesne ya da durum (bardak, terazi, tabure, tren vagonu, ilaçlama deposu) işlevsel bir çizimle verilir. Öğrenci sayısal ilişkiyi kendisi kurar. Soru tek sayıyla biter, kök çoğu kez "en az / en fazla" sorar.
2. **Kareli zemin ya da geometrik parça birleştirme.** Kâğıt, levha veya çubuklar uç uca ya da üst üste konur. Uzunluk, çevre, alan ya da cebirsel ifade bulunur. Köklü ve üslü sayılarla geometri birleştirilir.
3. **Grafikten tabloya ya da tablodan sonuca okuma.** Sütun, çizgi ya da daire grafiği verilir. Ya grafiğe uyan tablo seçilir (görsel seçenek) ya da iki grafik birleştirilip hesap yapılır.

**Fen**
1. **Deney düzeneği + öncül.** Düzenek çizimi ve 60–150 kelimelik deney anlatımı verilir. Ardından "I, II, III yargılarından hangileri doğrudur / kesinlikle doğrudur / doğru olabilir" diye sorulur.
2. **Değişken ve hipotez seçimi.** Bir hipotez ya da araştırma amacı verilir. Seçenekler farklı düzenek çizimleridir ve "hangisi hipotezi destekler / hangi düzenek kullanılmalı" diye sorulur.
3. **Model ya da şemadan çıkarım.** DNA, çaprazlama, besin ağı, azot döngüsü ya da periyodik tablo kesiti verilir. Kök "hangisi doğrudur" ya da olumsuz olarak "hangisine destek sağlayamaz" diye sorar. Seçenekler tam cümledir.

**İnkılap**
1. **Alıntı + ilke ya da kavram.** Atatürk sözü ya da belge alıntısı verilir, kök "hangi ilkenin / esasın önemini vurgulamıştır" diye sorar. Seçenekler 1–3 kelimelik kavramlardır.
2. **Olay metni + ulaşılabilirlik.** 50–100 kelimelik tarihsel anlatım verilir, kök "hangisine ulaşılabilir / hangisi söylenemez" diye sorar. Seçenekler cümledir.
3. **Tablo ya da akış şeması + öncül.** Kronolojik kutular ya da iki sütunlu karşılaştırma tablosu verilir, ardından I–III yargıları gelir.

**İngilizce**
1. **Dört kişilik görüş, mesaj ya da yorum kartları.** Her kartta bir isim ve tek cümle vardır. Kök "Who does NOT…?" diye sorar, seçenekler kişi adlarıdır.
2. **Gerçek hayat belgesi.** Afiş, ilan, davet kartı ya da rota haritası verilir, kök "which is NOT correct / false?" diye sorar. Bazı sorularda belgeler seçeneklere konur: koşulları veren kısa metin ile dört ilan.
3. **Boşluklu diyalog.** Telefon ya da mesajlaşma diyaloğunda 3 boşluk bırakılır. Kök "which does NOT fill any of the blanks / CANNOT be the answer" diye sorar.

**Din** (kısa)
- Ayet ya da hadis içeren 50–100 kelimelik metin verilir, kök "asıl anlatılmak istenen" diye sorar.
- Ayrıca "Zekât / Kader ile ilgili I–IV ifadelerinden hangileri doğrudur" kalıbında uyaransız öncüllü bilgi soruları vardır.

## 5. Sayılan, tahmin ve eksik

**Sayılan:**
- Kaynak: 2 yılın 180 sorusu, sayfa görüntüleriyle.
- Görsel ölçümleri: ana uyaran, görsel varlığı, grafik türü, görsel seçenek.
- Kök ölçümleri: olumsuz kök, öncül, "kesinlikle", seçenek sayısı ve türü, sayfa ve sütun düzeni.
- Metin ölçümleri: karakter adı, ders içi soru kategorisi ve kelime sayısı. Kelime sayısı makineyle sayıldı.

**Yoruma dayalı (kodlamayı ben yaptım, başkası birkaç soruda farklı etiketleyebilir):**
- Görsellerin süs ya da işlevsel ayrımı
- "Bağlam (senaryo)" etiketi, özellikle Matematikte gündelik bağlam ile yalnız şekil arasındaki sınır
- Türkçede "paragraf" ile "cümle anlamı" arasındaki sınır
- Fende "değişken kontrolü" için dar ve geniş sayım

**Tahmin:** Matematikte işlem yükü dağılımı.

**Kelime sayısı uyarısı:** Kelime sayısına şekil ve tablo etiketleri karışır. Ölçülen değerler:
- Türkçe 15–16, Fen 12–14 ve İngilizce 5–7 numaralı sorular gerçekte birkaç kelime daha kısadır.
- 2025 Fen 1. sorunun seçenekleri metin sırası yüzünden ayrılamadı. Bu soru için kök ve seçenek ayrımı güvenilir değil.

**Eksik:**
- 2023 ve 2026 kitapçıkları sayılmadı.
- Cevap anahtarı ve madde güçlük istatistikleri kullanılmadı.
- B, C, D kitapçıkları incelenmedi; aynı sorular sırası değişmiş olarak yer aldığı için yapı değişmez.

**FeWrite için kısa çıkarım (yorum):**
- **Sayısal dersler:** Görsel payı yüksektir (Matematik ~%80, Fen ~%75) ve görseller neredeyse tamamen işlevseldir.
- **Sözel dersler:** Görsel düşüktür (Türkçe ve İnkılap ~%15, Din %0). İngilizce bunun dışındadır: belge ve kart ağırlıklıdır, %55 görsel içerir.
- **Fen:** Öncüllü kök %45 ile çok baskındır, olumsuz kök az kullanılır (%7,5).
- **Türkçe ve İngilizce:** Olumsuz kök belirgindir (%35 ve %55).

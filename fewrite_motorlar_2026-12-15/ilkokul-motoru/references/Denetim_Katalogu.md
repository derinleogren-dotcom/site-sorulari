# Denetim Kataloğu

Soru ve sayfa baskıdan önce üç kapıdan geçer: **soru, görsel, sayfa.** ✗ olan basılmaz. ⚠ olana bakılır; gerekçesi varsa geçer.

## 1. Soru kapısı

| Kod | Kural |
|---|---|
| **S1 Yazan çözmez** | Soruyu yazan Claude'dur; cevaba bakmadan Codex ya da temiz bir alt ajan çözer. |
| **S2 Mühür** | Cevabı anahtarla tutan ve kusuru olmayan soru mühürlenir (`denetim/muhurler.json`). |
| **S3 Değişen soru** | Mühürden sonra metni, tablosu, çizimi ya da cevabı değişen sorunun mührü düşer; yeniden çözülür. |
| **S4 Yalnız basılacak soru** | Bütün havuz değil, o baskıya giren sorular çözülür (kredi). |
| **S5 Kapsam** | Çözene konunun kartı ve ders notu da verilir; öğretilmemiş bilgi isteyen soru kalır. |
| **S6 Kimya ölçer** | Kimya bilmeyen ama okuduğunu anlayıp dört işlem yapabilen biri doğru seçeneği kesin buluyorsa soru basılmaz (yazım kuralı: Soru Tipleri Yazım Standardı 0.6). Kör çözen bunu `sorun` alanına "K: …" diye, nasıl çözüldüğüyle yazar; soru mühürlenmez. Eleştiri tartışmalıysa üç denetçi ayrı ayrı oylar: kimya bilmeyen çözücü, kimya öğretmeni ve MEB'deki karşılığını arayan. En az ikisi haklı derse soru yeniden yazılır. Eleştiri çürürse `sorun` alanı boşaltılır, gerekçe günlüğe yazılır ve `isle` yeniden çalıştırılır. |

**Çözenin aradığı kusurlar**

| Kusur | Yaşanmış örnek |
|---|---|
| Kesin doğru yok ya da iki doğru var | Birkaç damla NaOH'nin rengi değiştirmeye yeteceği yazılmamıştı (10-1-6/613). |
| Koşul eksik | "Sıcaklık yükselir" deniyordu, eklenen çözeltinin sıcaklığı verilmemişti (10-1-6/639). |
| Dayanak yok | Grafikteki tepe, asidin bittiğini tek başına kanıtlamıyordu (10-1-6/647). |
| Belirsiz an ya da kap | "L kabındaki iyon daha fazladır": başta mı, sonda mı? (10-1-4/445) |
| İhmal yazılmamış | Az çözünen çökelek "hiç iyon kalmaz" sayılmıştı (10-1-4/448). |
| Kapsam dışı | Hesap yok denen konuda ısı farkı hesaplatılıyordu (10-1-2/235). |
| Kimyasız çözüm (K) | 100 mL bubble tea'deki kafein yalnız orantıyla, pipetle kaç kez aktarılacağı yalnız bölmeyle bulunuyordu (9-1/88 ve 9-1/89'un ilk hâlleri). 9-1/88'in yerine konan "kafeini en çok olan içecek" sorusu da yalnız tablo okutuyordu. |

**Makinenin baktıkları:** beş farklı seçenek, geçerli cevap harfi, çözüm var mı, sözü edilen grafik ya da tablo var mı, kapanmamış formül, altı çizilmemiş olumsuz kök, programın yasakladığı hesap, aynı sorunun iki yerde kullanılması.

## 2. Görsel kapısı

Görsel Motoru'nun ölçümü (`gorsel_olc.py`) ✗ vermez ve çizime büyütülmüş baskı provasında **gözle** bakılır. Gözle görmeden "bitti" yazılmaz: daha önce "bitti" denen 203 görselin 141'i bitmemişti.

## 3. Sayfa kapısı

| Kod | Kural | Kim bakar |
|---|---|---|
| P1 | Bütün sayfalar A4 | makine |
| P2 | Sayfa numaraları kesintisiz | makine |
| P3 | Test, Deneme, Etkinlik numaraları sırayla; soru numaraları eksiksiz | makine |
| P4 | Öğrenci baskısında cevap, çözüm, puanlama ve öğretmen notu yok | makine |
| P5 | Çöp yazı yok (`undefined`, `NaN`, `{`, `<br`…) | makine |
| P6 | Yazı taşmıyor, üst üste binmiyor | makine |
| P7 | Denklem ve sayı–birim satır sonunda bölünmüyor | makine (⚠) |
| P8 | Listedeki bütün sorular sayfada; grafikler parçalanmamış | makine |
| P9 | Alt yarısı boş sayfa yok (testin son sayfası hariç) | makine (⚠) |
| P10 | Çizimlerde gri kutu, beyaz kare, kayıp eğri ya da kaymış etiket yok | göz |
| P11 | Etkinlik ve yazılıda yazacak yer var | göz |
| P12 | Soru numarası metne değmiyor; seçenekler hizalı | göz |

Göz kontrolü: `--levha` ile çıkan küçük resim levhalarının **hepsine** bakılır, şüpheli sayfa büyütülür.

## 4. Kusur defteri

Baskıda yeni tür bir kusur çıkınca buraya bir satır eklenir. Makine yakalayabiliyorsa `denetim.py`'ye kontrol yazılır; aynı kusur ikinci kez elle aranmaz.

| Tarih | Kusur | Nedeni | Yakalayan |
|---|---|---|---|
| 8 Aralık 2026 | Grafiğin eğrileri basılmadı, eksen adı kutuya düştü (10-1, yedi grafik) | Dizgi, SVG yazısındaki "(g)"yi HTML etiketiyle sardı; tarayıcı çizimi orada kapattı | P8 |
| 8 Aralık 2026 | Test ve deneme numaraları baştan başlıyordu | Her konu ayrı dizilmişti | P3 |
| 8 Aralık 2026 | Çizimlerin arkasında gri kutu | `<mask>` ve geçişli şekilde `opacity` | P10, `gorsel_olc.py` |
| 8 Aralık 2026 | 100 ve üstü soru numarası metne değiyordu | Numara sütunu dardı | P12 |
| 8 Aralık 2026 | Etkinlikte ve OYSS'de yazacak yer yoktu | Tarif, dizgiye aktarılmamıştı | P11 |
| 9 Aralık 2026 | Kimya ölçmeyen 772 soru havuzdaydı; ilk görülenler 9-1/88 ve 9-1/89 (liste: `denetim/tarama/DEGISEN.md`) | Kör çözüm yalnız anahtarı sınıyordu; sorunun kimya ölçüp ölçmediğine bakılmıyordu | S6, kör çözenin K eleştirisi |

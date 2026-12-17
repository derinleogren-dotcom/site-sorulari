> Kaynak: 207 Ferrum OYSS sorusu (722 alt soru) ve MEB/OGM Yazılıya Hazırlanıyorum kitapçıkları (88 alt soru) taraması; Argon-Denetim doğruladı (14.12.2026). Ham veri ve sayım betiği: soru-havuzu/revizyon/oyss/uyaran/.

# OYSS Kök ve Uyaran Kataloğu (Kimya 9–11)

**Terimler.** *Kök*: alt sorudaki kalın görev cümlesi (ör. "…gerekçelendiriniz"). *Uyaran*: öğrenciye verilen ve üzerinde iş yapılan malzeme (önerme, genelleme, hipotez, iddia, tahmin, model, veri tablosu, grafik, deney basamakları, gözlem kaydı, metin, denklem vb.). Bir alt soruda birden çok uyaran bulunabilir.

**Kaynaklar ve sayım birimi**

| Kaynak | Dosya | Birim | n |
|---|---|---|---|
| MEB/OGM "Yazılıya Hazırlanıyorum" Kimya 9-10-11, 1. dönem 1. yazılı | `meb_siniflama.json` (üretici `_meb_siniflama.py`; görüntüler `/home/user/femily/oyss/meb{9,10,11}/g-NN.png`) | yaprak alt soru | 88 (meb9 45, meb10 21, meb11 22) |
| Ferrum OYSS havuzu | `ferrum_siniflama.json` (üretici `_siniflama.py`) | alt soru kaydı | 722 (207 soru; 9. sınıf 251, 10. sınıf 212, 11. sınıf 259) |

- İki sınıflama farklı kod sözlükleri kullanıyor. Bu katalogda ikisi ortak U (uyaran) ve K (kök) kodlarına eşlendi. Eşleme ve bütün sayılar `_katalog_sayim.py` ile yeniden üretilebilir (salt okur; `python3 _katalog_sayim.py`). Betiğin sondaki "tur 1 ekleri" bölümü güncel havuzu (`taslak/oyss/*/oyss.json`, 207 soru) da okur: yönerge ve sabit alanları, alt soru başına uyaran (U koduyla), bağlayıcı ifadeler, emir fiili sayımı, K2 dökümü, örtük tablo ve U8 anahtar sözcük araması oradan gelir. Katalogdaki Ferrum sayılarının hepsi bu 207 soruluk havuza aittir; eski 36 soruluk tespitler kaldırıldı.
- Yüzdeler kendi kaynağının alt soru sayısına bölünerek hesaplandı (MEB /88, Ferrum /722). "Fark (pp)" = Ferrum % − MEB %.
- Bir alt soru birden çok uyaran ya da kök taşıyabildiği için sütun toplamları 100'ü geçer.
- Ferrum sınıflaması kural tabanlıdır (düzenli ifade + elle kontrol). MEB sınıflaması elle yapıldı. Ferrum'da kodu olmayan türler (U8, U17, U21, U22) için görev metninde anahtar sözcük araması yapıldı; bu sayılar "≈" ile verildi.
- Kitapçık sayfa ve soru numaraları `meb9 s.11 5.2` biçimindedir. Ferrum örnekleri `id no` biçimindedir (ör. `2462 12.4`).

---

## 1. Uyaran türleri kataloğu

### 1.1 Sıklık özeti

| Kod | Uyaran | MEB n | MEB % | Ferrum n | Ferrum soru | Ferrum % | Fark (pp) |
|---|---|---|---|---|---|---|---|
| U1 | Önerme (verilen) | 6 | 6,8 | 33 | 29 | 4,6 | −2,2 |
| U2 | Genelleme / kural (verilen) | 0 | 0,0 | 9 | 7 | 1,2 | +1,2 |
| U3 | Hipotez (verilen) | 3 | 3,4 | 16 | 8 | 2,2 | −1,2 |
| U4 | İddia / görüş / yorum (verilen) | 7 | 8,0 | 46 | 44 | 6,4 | −1,6 |
| U5 | Çıkarım (verilen) | 2 | 2,3 | 13 | 13 | 1,8 | −0,5 |
| U6 | Tahmin (verilen) | 0 | 0,0 | 11 | 9 | 1,5 | +1,5 |
| U7 | Öğrenci ürünü (öneri/karar, tanım, sınıflama, çizim, araştırma sorusu) | 0 | 0,0 | 14 | 14 | 1,9 | +1,9 |
| U8 | Tarihsel kuram / varsayım | 9 | 10,2 | 0 (görev metninde ≈6) | – | 0,0 | −10,2 |
| U9 | Model / şema / diyagram | 18 | 20,5 | 37 | 13 | 5,1 | −15,3 |
| U10 | Veri tablosu (sayısal) | 50 | 56,8 | 497 | 140 | 68,8 | +12,0 |
| U11 | Gözlem kaydı / nitel tablo | 19 | 21,6 | 159 | 47 | 22,0 | +0,4 |
| U12 | Grafik | 0 | 0,0 | 18 | 5 | 2,5 | +2,5 |
| U13 | Deney / işlem betimlemesi ve basamakları | 10 | 11,4 | 190 | 59 | 26,3 | +15,0 |
| U14 | Görsel (fotoğraf, düzenek çizimi) | 8 | 9,1 | 6 | 2 | 0,8 | −8,3 |
| U15 | Denklem / sembolik gösterim / bağıntı | 14 | 15,9 | 131 | 46 | 18,1 | +2,2 |
| U16 | Metin / etiket / belge / alıntı ifade | 13 | 14,8 | 72 | 20 | 10,0 | −4,8 |
| U17 | Bağlam metni (senaryo) | 7 | 8,0 | kodlanmadı | – | – | – |
| U18 | Kuramsal bilgi / sabit | 8 | 9,1 | 57 | 16 | 7,9 | −1,2 |
| U19 | Ek senaryo (alt soruya özgü yeni durum) | 8 | 9,1 | 188 | 114 | 26,0 | +16,9* |
| U20 | Önceki cevap (zincir) | 12 | 13,6 | 51 | 48 | 7,1 | −6,6 |
| U21 | Örüntü dizisi (verilen sıralama) | 2 | 2,3 | 0 | – | 0,0 | −2,3 |
| U22 | Analoji (benzetme durumu) | 3 | 3,4 | 0 (soru 2301 aynı işlevde) | – | 0,0 | −3,4 |
| UX | Önbilgi olayı (bağlamda verisi yok) | 1 | 1,1 | 0 | – | 0,0 | kaçınılır |
| – | Kavram haritası | 0 | 0 | 0 | – | 0 | veride yok |
| – | Karşı örnek (uyaran olarak) | 0 | 0 | 0 | – | 0 | yalnız kökte: `2753 3.3` "tablodan bir karşı örnekle değerlendiriniz" |

\* Ferrum'da U19, görev en az iki cümleyse ve ilk cümle tırnakla başlamıyorsa otomatik atanıyor (`_siniflama.py` 165–166). Bu yüzden sayı büyük olasılıkla şişkindir. Farkın yönü (Ferrum alt soru başına daha çok yeni bilgi ekliyor) güvenilir, büyüklüğü değil.

Alt soru başına uyaran sayısı (birim: farklı U kodu; bir kaynağın iki ham etiketi aynı U koduna düşüyorsa bir sayılır): MEB'de 1 uyaranlı 13, 2 uyaranlı 44, 3 uyaranlı 26, 4 uyaranlı 4, 5 uyaranlı 1 alt soru var (ortanca 2). Ferrum'da 0 uyaranlı 4, 1 uyaranlı 194, 2 uyaranlı 292, 3 uyaranlı 173, 4 uyaranlı 45, 5 ve üzeri 14 kayıt var (ortanca 2). Ham etiketle sayıldığında dağılım biraz farklıdır (MEB 12/44/27/4/1; Ferrum 4/194/290/173/47/14), çünkü örneğin MEB'in ETIKET_BELGE + ALINTI_IFADE çifti ya da Ferrum'un açık + örtük tablo çifti tek U koduna iner.

### 1.2 Tür kartları

Her kartta şu alanlar var: **Tanım**, **Nasıl yazılır** (biçim), **Uygun kökler**, **MEB örneği**, **Ferrum örneği**, **Sıklık** (MEB – Ferrum).

#### Verilen ifade (üst tür) ve alt türleri (U1–U6)

**Üst tür: Verilen ifade.** Öğrencinin üretmediği, bir kaynağa (öğrenci, araştırmacı, mühendis, öğretmen, "deney öncesi") bağlanan ve doğruluğu öğrencinin veriyle sınayacağı bir ya da birkaç bildirme cümlesi. Alt türleri: U1 önerme, U2 genelleme / kural, U3 hipotez, U4 iddia / görüş / yorum, U5 çıkarım, U6 tahmin. Üst tür MEB'de 18 alt soruda (%20,5), Ferrum'da 128 kayıtta (%17,7; 96 soru) var. Öğrenci ürünü (U7), tarihsel varsayım (U8) ve bilgi kaynağı olarak verilen alıntı (U16) bu üst türe girmez (sınırlar §1.3'te).

**Ayrım ölçütü (sırayla uygulanır).**

1. *Kaynak etiketi (sayım ölçütü).* Metin ifadeyi bir ad sözcüğüyle anıyorsa alt tür bu sözcüktür: "önerme(si)" → U1; "genelleme(si)", "kural(ı)" → U2; "hipotez(i)" → U3; "iddia(sı)", "görüş(ü)", "yorum(u)" → U4; "çıkarım(lar)" → U5; "tahmin(i)" → U6. MEB ve Ferrum sınıflamaları bu ölçütle yapıldı; §1.1'deki ve kartlardaki sayılar etiket sayısıdır. Etiket ilk adlandırmadan alınır: meb9 s.13 ifadeleri "iddialar" diye verir, 6.3'te "geçerli öğrenci çıkarımları" diye anar; kod U4 kalır.
2. *İşlev (etiket yoksa ve yeni soru yazarken).* Etiket yoksa ya da Ferrum'a yeni uyaran yazılıyorsa alt tür, ifadenin görevdeki işlevine göre seçilir ve etiket buna uydurulur:

| Alt tür | İçerik ve işlev | Tipik görev | Ayırt edici soru |
|---|---|---|---|
| U1 önerme | Veriyle desteklenip desteklenmediğine karar verilecek bildirme. Genel ya da tekil olabilir. Çoğunlukla iki ya da daha çok ifadelik set. | desteklenenleri belirle (K9), karşılaştır (K4), geliştir (K11) | "Veri bunu destekliyor mu?" |
| U2 genelleme / kural | Tek, kapsamı kasıtlı olarak geniş tutulmuş genel kural ("tüm …", "… arttıkça … artar"). | kapsamı sına, istisnayı bul, düzelt (K8 → K11), yeni durumda uygula (K14) | "Kural nerede geçerli, nerede değil?" |
| U3 hipotez | Sınanabilir, genel bir neden-sonuç ya da orantı ilişkisi (bir değişken → başka bir değişken). Veriden önce de sonra da kurulabilir: meb10 s.11 "verileri incelemeden önce", meb10 s.13 "verilerden yola çıkarak". | test et + gerekçelendir (K8 + K2) | "Bu ilişki veride gerçekleşiyor mu?" |
| U4 iddia / görüş / yorum | Kişiye bağlanan yargı. Çoğu zaman kesinlik ya da değer içerir ("tamamen yanlıştır", "daha yüksek kapasite"), kısmen doğrudur. | geçerliliğini sorgula / değerlendir (K8), doğru ve yanlış yönleri | "Bu yargı haklı mı, hangi yönüyle?" |
| U5 çıkarım | Verilen veriden yapılmış sonuç cümlesi. Veriye dayalı olup olmadığı tartışılır. | geçersizleri belirle (K9), veriye dayalı olan / olmayan yönleri karşılaştır (K4) | "Bu sonuç bu veriden çıkar mı?" |
| U6 tahmin | Belirli bir durum için beklenen sonuç (tekil, henüz gözlenmemiş ya da ölçülmemiş). | sonuçla karşılaştır, değerlendir (K8) | "Bu durumda beklenen sonuç doğru çıktı mı?" |

   **U1 / U3 karar kuralı.** Tek ifade iki değişken arasında bir ilişki kuruyorsa ve görev "test ediniz" ise U3 (hipotez). İfade bir setin üyesiyse ya da bir ilişki değil bildirim ise ve görev "desteklenip desteklenmediğini belirleyiniz / desteklenmeyenleri eleyiniz" ise U1 (önerme).

   Hipotez ile tahmin arasındaki sınır zaman değil, kapsamdır: hipotez genel bir ilişkidir ("Molekül sayıları eşit olan farklı yakıt örneklerinde karbon atomu sayısı, örneğin kütlesiyle doğru orantılıdır."; meb10 s.11), tahmin tek bir durumun sonucudur ("Piston çekilip sıvının üstündeki hacim 1000 mL'ye çıkarılırsa, sıvı tükenmeden kurulan yeni dengede basınç 2,95 kPa olur."; `2657 7.4`). Önerme ile genelleme arasındaki sınır biçim ve görevdir: önerme çoğunlukla etiketli bir setin üyesidir ve görev destekleme ya da elemedir; genelleme tek ve aşırı geniş bir kuraldır ve görev kapsamı sınamak ya da düzeltmektir.
3. *Biçim alt türü belirlemez.* Tırnak, italik, kalın etiket ve kişi adı bütün alt türlerde görülür (aşağıdaki biçim tablosu). Bu yüzden biçim ölçüt olarak kullanılmaz; yalnızca yazım kuralıdır.

**Etiket ile işlevin ayrıştığı kayıtlar** (kod etikete göre verildi; yeni yazımda kaçınılır):

| Kayıt | Etiket (kod) | İşlev / biçim | Not |
|---|---|---|---|
| meb9 s.10 5.1.a | önerme (öğrenci ürünü, K10) | "genel bir kural içeren önermenizi yazınız" | MEB genel kuralı da "önerme" diye adlandırıyor; U1 içerikle değil etiketle ayrılır. |
| meb11 s.9 5.2 | çıkarım (U5) | "**1. Öğrenci**: "*…*"" kişiye bağlı, tırnaklı, italik; kökte "ifadelerini" | Biçim U4'e benzer; kod etiketten U5. |
| meb11 s.5 3.2 | hipotez (U3) | X ve Y gibi iki belirli yakıt için karşılaştırma | İçerik tahmine yakın; Ferrum'da hipotez genel ilişki olarak yazılmalı. |
| Ferrum `2105 5.2` | önerme (U1) | Ada ve Efe'ye bağlı, tırnaklı iki ifade | Biçim U4'e benzer; görev "gözleme dayalı olup olmama" olduğu için U1 uygun. |
| Ferrum `2105 5.4`, `2106 6.3`, `2107 7.1` | tahmin (U6) | genel ilişki ("Katyonun yarıçapı büyüdükçe iyonik katının erime sıcaklığı düşer.") | İşlevce hipotez. Revizyonda etiket "hipotez" yapılmalı (3 kayıt). |
| Ferrum `2107 7.3` | tahmin (U6) | "her zaman" içeren, kasıtlı olarak aşırı geniş genel kural | İşlevce genelleme (U2): görev kapsamı sınamaktır. Revizyonda etiket "genelleme" yapılmalı. |
| Ferrum `2103 3.3`, `2104 4.1` | tahmin (U6) | belirli bir maddenin yapısına dair açıklama; görev "temellendiren sonuç çıkarınız" | Beklenen sonuç değil, açıklama önerisi; işlevce önerme. Ferrum'daki 11 "tahmin" kaydından yalnız 5'i (`2613 2.4`, `2656 6.3`, `2657 7.4`, `2663 3.4`, `2104 4.3`) tahmin tanımına tam uyar. |

**Biçim varyantları (MEB görüntülerinden):**

| Biçim | Kayıt | Alt tür |
|---|---|---|
| Madde imi + kalın etiket + düz tırnak: "• **A Önermesi**: "…"" | meb9 s.11 5.2 | U1 |
| Harfli liste, etiket kalın değil, tırnaksız: "A) …" – "Ç) …" | meb10 s.4 2 | U1 (öğretmen modeli) |
| Etiketsiz tek ifade, düz tırnak, bağlamda | meb11 s.6 3.5 | U1 |
| Etiketsiz tek ifade, tırnaklı, kökün içinde kalın-düz | meb11 s.5 2.2.3 (U1), meb11 s.5 3.2 (U3) | U1, U3 |
| Bağlamda tırnaklı ve italik | meb10 s.11 6.1.b, meb10 s.13 7 (U3); meb11 s.9 5.4 (U4) | U3, U4 |
| Madde imi + kalın etiket, tırnaksız: "• **1. Çıkarım**: …" | meb9 s.11 5.3 | U5 |
| Numaralı kişi + tırnak: "1. Öğrenci: "…"" (düz, etiket kalın değil) | meb9 s.13 6 | U4 |
| Numaralı kişi, kalın etiket, tırnaklı italik: "**1. Öğrenci**: "*…*"" | meb11 s.9 5.2 | U5 |
| Kökün içinde tırnaklı görüş | meb9 s.7 3.3.b | U4 |

**Çift kodlama kuralı.** (a) Bir ifade yalnız bir alt türe kodlanır; etiket önceliklidir (iki sınıflamada da U1–U6 arasında çift kodlanmış alt soru yok: MEB 0, Ferrum 0). (b) Bir alt soruda iki ayrı nesne varsa (ör. öğrenci denklemi + öğrencinin tırnaklı yargısı) her nesne kendi koduyla kodlanır; bu çift kodlama değil, iki uyarandır. Üst türler arası sınırlar ve öncelik sırası §1.3'tedir.

**U1 · Önerme (verilen)**
- Tanım: Kaynağı "önerme" diye adlandırılan, veriyle desteklenip desteklenmediğine karar verilecek ifade ya da ifade seti. Öğretmen modelindeki ilke listesi de bu türe girer (meb10 s.4: "önermeleri yazarak modeli çizer").
- Nasıl yazılır: Giriş cümlesi kimin, neye dayanarak önerdiğini söyler: "Tablodaki verileri inceleyen iki araştırmacı … şu önermeleri ileri sürmüştür:". Üç MEB biçimi var: (1) madde imiyle **A Önermesi**: "…" ve **B Önermesi**: "…" (kalın etiket, düz tırnak; meb9 s.11); (2) "A) … Ç)" harfli, tırnaksız liste, biri kasıtlı yanlış (meb10 s.4); (3) etiketsiz tek ifade, tırnak içinde: bağlamda düz (meb11 s.6 3.5) ya da kökün içinde kalın-düz (meb11 s.5 2.2.3).
- Uygun kökler: K9 desteklenenleri belirleyiniz, K2 kararınızı … verileriyle gerekçelendiriniz, K4 desteklenip desteklenmediğini karşılaştırınız, K11 önermeyi geliştiriniz.
- MEB örnekleri: meb9 s.11 5.2 ("A ve B Önermeleri'nin tablodaki verilerle desteklenip desteklenmediğini karşılaştırınız. Kararınızı tablodan 4s ve 3d orbital verilerini kullanarak gerekçelendiriniz."); meb10 s.5 2.1.b; meb11 s.5 2.2.3 ("Deney öncesindeki "P ve R'nin birim kütlede açığa çıkardığı enerji eşittir." önermesini sonuçlara göre geliştiriniz.").
- Ferrum örnekleri: `2258 8.2` (A–D önermelerinden desteklenenleri/desteklenmeyenleri belirleyiniz); `2105 5.2` (Ada ile Efe'nin önermeleri); `2060 10.1`.
- Sıklık: MEB 6 (%6,8); Ferrum 33 kayıt / 29 soru (%4,6; 9. sınıf 12, 10. sınıf 4, 11. sınıf 17).

**U2 · Genelleme / kural (verilen)**
- Tanım: Kaynağı "genelleme" ya da "kural" diye adlandırılan, tek ve kapsamı kasıtlı olarak geniş tutulmuş genel kural. Görev kuralın kapsamını sınamak (istisnayı bulmak), düzeltmek ya da yeni durumda uygulamaktır. Önermeden farkı: set değil tek kuraldır ve sorulan "destekleniyor mu?" değil "nerede geçerli?"dir.
- Nasıl yazılır: "Başka bir öğrenci "…" genellemesini yapıyor." Tırnak içinde verilir ve "genelleme / kural" adı açıkça yazılır. Genelleme kasıtlı olarak aşırı geniş tutulur, böylece verilerde bir istisna bulunur.
- Uygun kökler: K8 verileri kanıt olarak kullanarak değerlendiriniz / test ediniz, K14 yeni durumda sınayınız, K11 tüm verilerle uyumlu olacak biçimde yeniden yazarak geliştiriniz.
- MEB örneği: Etiketli bir "genelleme" uyaranı yok (0). En yakın örnek meb10 s.13 7.2'nin gövdesidir: "Öğrenci, NH3 için belirlediği orantısal ilişkilerin başka moleküler maddeler için de geçerli olduğunu düşünüyor." Burada kök "Bu ilişkileri yeni bir duruma uygulayarak … hesaplayınız" olur (genellemeyi yeni durumda uygulama). MEB genellemeyi uyaran olarak değil, *ürün* olarak ister (K13, 5 alt soru).
- Ferrum örnekleri: `2462 12.4` ("Sıcaklık arttıkça katıların sudaki çözünürlüğü artar." genellemesini değerlendiriniz); `2558 8.2`; `2257 7.2`–`7.3` (test et, sonra geliştir); `2067 7.1`–`7.2` (kural, A ve B grubunda sınama).
- Sıklık: MEB 0; Ferrum 9 kayıt / 7 soru (%1,2). Sınıflara göre: genelleme 10. sınıf 4, 11. sınıf 2; kural 9. sınıf 3.

**U3 · Hipotez (verilen)**
- Tanım: Kaynağı "hipotez" diye adlandırılan, sınanabilir genel bir neden-sonuç ya da orantı ilişkisi (bir değişkenin başka bir değişkene etkisi). Zaman ölçüt değildir: hipotez veriden önce (meb10 s.11 "verileri incelemeden önce") ya da veriden sonra (meb10 s.13 "tablodaki verilerden yola çıkarak") kurulabilir. Belirli tek bir durumun beklenen sonucu hipotez değil tahmindir (U6).
- Nasıl yazılır: "Bir öğrenci, verileri incelemeden önce "*…*" hipotezini öne sürmüştür." Hipotez bağlamda ya da alt sorunun girişinde verilirse tırnak içinde ve italik yazılır (meb10 s.11 6.1.b, meb10 s.13 7); kökün içine gömülürse tırnak içinde kalın-düz yazılır (meb11 s.5 3.2; OY-D5). Hipotez, hesap gerektiren nicel bir ilişki kurar.
- Uygun kökler: K8 test ediniz + K2 ulaştığınız sonucu … ilişkisini kullanarak gerekçelendiriniz. Kalıp: "değerlendiriniz" + "neden-sonuç ilişkisini açıklayınız".
- MEB örnekleri: meb10 s.11 6.1.b; meb10 s.13 7.1 ("Tablodaki verileri ve verilen kuramsal bilgileri kullanarak öğrencinin hipotezinin doğruluğunu test ediniz. Hipotezin desteklenip desteklenmediğini • Avogadro sayısı (N<sub>A</sub>), • Mol kütlesi (M<sub>A</sub>), • Bileşiğin formülündeki atom sayıları kavramlarını kullanarak gerekçeleriyle birlikte açıklayınız."); meb11 s.5 3.2 (etiket hipotez, içerik iki belirli yakıtın karşılaştırması; bkz. U1–U6 uyumsuzluk tablosu).
- Ferrum örnekleri: `2305 5.3` (hesapladığınız değerleri kullanarak öğrencinin hipotezini test ediniz); `2306 6.2`; `2306 6.3`.
- Sıklık: MEB 3 (%3,4); Ferrum 16 kayıt / 8 soru (%2,2). 16 kaydın 15'i 10. sınıfta.

**U4 · İddia / görüş / yorum (verilen)**
- Tanım: Kaynağı "iddia", "görüş" ya da "yorum" diye adlandırılan, bir kişiye (öğrenci, mühendis, stajyer) bağlanan yargı. Çoğu zaman kesinlik ya da değer içerir, kısmen doğrudur ya da aşırı genellemedir. Kişiye bağlı ve tırnaklı olmak U4'ü tek başına belirlemez: aynı biçim U1 (`2105 5.2`) ve U5'te (meb11 s.9 5.2) de görülür; kod etikete göre verilir.
- Nasıl yazılır: Kişi + tırnak + fiil: "Kamptaki bir öğrencinin "…" şeklindeki iddiası". Birden çok iddia varsa numaralı yazılır: "1. Öğrenci: "…"" (meb9 s.13; etiket kalın değil, tırnak düz). Bağlamda tek iddia tırnaklı ve italik olabilir (meb11 s.9 5.4). İki bileşenli bir iddia "doğru ve yanlış yönleri" ile çözülür (meb10 6.2.b).
- Uygun kökler: K8 iddianın geçerliliğini sorgulayınız / değerlendiriniz, K9 desteklenen ve desteklenmeyen iddiaları belirleyiniz, K2 gerekçelendirerek değerlendiriniz.
- MEB örnekleri: meb9 s.7 3.3.b ("Yeni bir atom modeli geliştirildiğinde önceki modeldeki bütün bilgiler geçersiz olur." görüşü); meb9 s.14 6.2; meb10 s.12 6.2.b; meb11 s.9 5.4; meb11 s.11 6.3.
- Ferrum örnekleri: `2254 4.3`; `2403 3.4`; `2410 10.3`; `2706 6.4` (yorum).
- Sıklık: MEB 7 (%8,0); Ferrum 46 kayıt / 44 soru (%6,4).

**U5 · Çıkarım (verilen)**
- Tanım: Kaynağı "çıkarım" diye adlandırılan, verilen veriden yapılmış sonuç cümleleri. Görev, çıkarımın bu veriden çıkıp çıkmadığını (veriye dayalı olup olmadığını) sınamaktır. Bazıları geçersizdir.
- Nasıl yazılır: İki MEB biçimi var. (1) "…araştırmacı şu çıkarımlarda bulunmuştur:" ardından madde imiyle **1. Çıkarım**: … ile **4. Çıkarım**: … (kalın etiket, tırnaksız; meb9 s.11 5.3). (2) "…iki öğrenci aşağıdaki çıkarımlarda bulunmuştur:" ardından **1. Öğrenci**: "*…*" ve **2. Öğrenci**: "*…*" (kalın kişi etiketi, tırnaklı italik; meb11 s.9 5.2). Geçerli ve geçersiz çıkarımlar karışık verilir.
- Uygun kökler: K9 hangilerinin geçersiz olduğunu belirleyiniz ve … sayısal verileri kullanarak açıklayınız; K4 veriye dayalı olan ve olmayan yönleri açısından karşılaştırınız.
- MEB örnekleri: meb9 s.11 5.3; meb11 s.9 5.2.
- Ferrum örnekleri: `2253 3.2`; `2354 4.3`; `2605 5.3`.
- Sıklık: MEB 2 (%2,3); Ferrum 13 (%1,8).

**U6 · Tahmin (verilen)**
- Tanım: Kaynağı "tahmin" diye adlandırılan, belirli bir durum için beklenen sonuç (tekil, henüz gözlenmemiş ya da ölçülmemiş). Veriyle doğrulanır ya da yanlışlanır. Genel bir ilişki öne süren ifade tahmin değil hipotezdir (U3); Ferrum'da "tahmin" etiketli 11 kaydın 3'ü bu yüzden "hipotez" diye, aşırı geniş kural olan 1'i (`2107 7.3`) "genelleme" diye yeniden etiketlenmelidir (uyumsuzluk tablosu).
- Nasıl yazılır: "Bir öğrenci deneylerden önce şu tahminde bulunmuştur: "…"" Tahminin dayandığı (çoğu zaman hatalı) gerekçe de cümlede yer alır.
- Uygun kökler: K8 tablodaki verilerle değerlendiriniz, K13 sonuca varınız.
- MEB örneği: Verilen tahmin yok. MEB'de tahmin öğrencinin ürünüdür (meb9 s.12 5.4.a) ve bir sonraki alt soruda zincir uyaran olur (5.4.b "Yaptığınız bu geçerli tahminden … hareketle").
- Ferrum örnekleri: `2656 6.3`; `2657 7.4`; `2663 3.4`.
- Sıklık: MEB 0; Ferrum 11 kayıt / 9 soru (%1,5).

#### Öğrenci ürünü (U7)

**U7 · Öğrenci ürünü (öneri/karar, tanım, sınıflama, çizim, araştırma sorusu)**
- Tanım: Bir öğrencinin yaptığı tanım, gruplama, öneri, denklem ya da şema. Öğrenci bunu düzeltir veya değerlendirir. Sınır: ürün bir *nesne*dir (şema, denklem, tablo, ad, tanım); bir yargı cümlesi değildir. Öğrenci ürününün yanında tırnaklı bir yargı da varsa (`2353 3.4`: Deniz'in denklemi + "Denklemimde her atom türünün sayısı iki tarafta eşit olduğu için denklemim doğrudur." sözü) iki ayrı nesne vardır: ürün U7, yargı U4 olarak kodlanmalıdır. Ferrum sınıflaması bu kayıtta yalnız U7 ve U15 kodluyor; sayım değiştirilmedi, bkz. §1.3.
- Nasıl yazılır: "Bir öğrenci … biçiminde çizmiştir / … olarak adlandırıyor / … önerisinde bulunmuştur." Ürün aynen verilir (ör. [↑↓][↑][ ]).
- Uygun kökler: K27 hatayı bulup düzeltiniz, K11 bilimsel tanımla uyumlu olacak biçimde geliştiriniz, K8 değerlendiriniz.
- MEB örneği: yok.
- Ferrum örnekleri: `2062 2.3` (3p orbital şeması); `2353 3.4` (Deniz'in denklemi); `2455 5.3` (grup adları); `2458 8.3` (tanım); `2008 8.3` (yöneticinin önerisi).
- Sıklık: MEB 0; Ferrum 14 (%1,9).

#### Kuram ve model (U8–U9)

**U8 · Tarihsel kuram / varsayım**
- Tanım: Bilim insanının ya da bir dönemin varsayımlarının alıntısı. Yıl ve etiketle verilir: "**I. Varsayım (1803)**: "…"" ve "**II. Varsayım (1913-Modern Geçiş Süreci)**: "…"" (meb9 s.8; kalın etiket, düz tırnak, madde imi). Sınır: tarihsel kaynağa bağlı varsayım U8'dir; günümüzde bir kişinin varsayımlar hakkındaki yargısı U4'tür (meb9 s.7 3.3.b'de ikisi birlikte, iki ayrı nesne olarak kodlandı).
- Nasıl yazılır: "Tablo 1: … Atom Modellerinin Temel Varsayımları" tablosu ya da yıllı I./II. Varsayım alıntısı. Tarih ve keşif bilgileri tutarlı olmalıdır (OY-B7; ör. nötron 1932).
- Uygun kökler: K4 … bakımından karşılaştırınız, K5 temel farkı belirleyiniz, K1 hangi varsayımı doğruladığını açıklayınız, K25 "bilimsel bilginin değişebilirliği" ilkesi çerçevesinde değerlendiriniz.
- MEB örnekleri: meb9 s.6 3.1.a (Dalton ve Thomson modellerini atomun iç yapısı bakımından karşılaştırınız); meb9 s.8 4.1.a; meb9 s.9 4.3.b.
- Ferrum örnekleri: ayrı bir kod yok. Görevde verilen varsayıma atıf yapan 6 kayıt (betik, "varsayım" araması; "varsayımda bulununuz" ürün kökü olan `2110 10.1` hariç): `2051 1.1` ("Tablodaki varsayımlara göre …"), `2052 2.2`, `2052 2.3`, `2053 3.3`, `2055 5.1`, `2703 3.1`. Ferrum bunları "nitel tablo", "sayısal tablo" ya da "metin" olarak kodluyor.
- Sıklık: MEB 9 (%10,2); Ferrum 0 kodlu (≈6).

**U9 · Model / şema / diyagram**
- Tanım: Atom modeli temsili, önce/sonra tanecik modeli, orbital bağıl enerji diyagramı, kutu-ok şeması, simülasyon molekül modeli. Sınırlar: eksenli olsa da öğeleri model ya da simge olan, ekseni yalnız sıralama gösteren diyagram U9'dur (meb9 s.13 "Bağıl enerjisi" ekseni, sayısal ölçek yok); eksende sayısal ölçek ve okunacak ölçüm noktası, çizgi ya da sütun varsa U12'dir. Hazır ve doğru verilen model U9, öğrencinin çizdiği ve düzeltilecek model U7'dir. Gerçek nesnenin fotoğrafı ya da düzenek çizimi U14'tür.
- Nasıl yazılır: Görsel başlığı altta ve ortalı yazılır: "**Görsel**: Orbital şekilleri ve bağıl enerji diyagramı" (OY-D6; meb9 s.13). Eksenler etiketlenir ("Bağıl enerjisi"). Önce/sonra modelleri aynı ölçekte çizilir. Modelin üzerine tartışılacak iddialar ya da önermeler eklenir.
- Uygun kökler: K10 görseldeki verilere dayalı olarak üç adet önerme oluşturunuz, K9 diyagramla desteklenmeyen iddiaları belirleyiniz, K6 modelleri inceleyerek tabloyu doldurunuz, K13 varılabilecek yargıları belirtiniz, K3 alt mikro düzeyle ilişkilendirerek açıklayınız.
- MEB örnekleri: meb9 s.13 6.1; meb9 s.14 6.2; meb10 s.4 2.1.a; meb10 s.9 4.2.b; meb11 s.11 6.2.
- Ferrum örnekleri: `2255 5.1`–`5.3`; `2256 6.1`; `2060 10.1`.
- Sıklık: MEB 18 (%20,5; meb9 8, meb10 7, meb11 3); Ferrum 37 kayıt / 13 soru (%5,1; 9. sınıf 15, 10. sınıf 21, 11. sınıf 1).

#### Veri (U10–U12)

**U10 · Veri tablosu (sayısal)**
- Tanım: Ölçüm, sabit ya da karşılaştırma değerleri içeren başlıklı tablo.
- Nasıl yazılır: Başlık üstte ve sola yaslı yazılır: "**Tablo**: Sanal Laboratuvarda İncelenen Yakıt Örneklerine İlişkin Veriler" (OY-D6). Sabitler tablonun hemen altında parantez içinde verilir (OY-B6). Kurgu veri ise not düşülür (OY-B3). Görev tabloya açıkça atıf yapar ve kullanılacak satırı söyler: "tablodan 4s ve 3d orbital verilerini kullanarak" (OY-F3).
- Uygun kökler: K2, K1, K8, K7, K10, K12 (MEB'de en sık K2: 16).
- MEB örnekleri: meb9 s.10 5.1.b; meb10 s.11 6.1.a; meb11 s.7 4.1.a.
- Ferrum örnekleri: `2066 6.2` (Ga ve Br verileriyle örüntü); `2254 4.2`; `2102 2.1`.
- Sıklık: MEB 50 (%56,8); Ferrum 497 (%68,8). Ferrum'da bunların 128'i (Ferrum'un %17,7'si) örtüktür: tablo var ama görev tabloya atıf yapmıyor. Sayısal ya da nitel örtük tablo olup açık atıflı hiç tablo olmayan kayıt 177 (%24,5; U10 + U11 birlikte).

**U11 · Gözlem kaydı / nitel tablo**
- Tanım: Renk, gaz, çökelek, sıcaklık, kuruma, kalıntı gibi gözlem ifadeleri ya da işlem-gözlem tablosu.
- Nasıl yazılır: Gözlem, yorum katılmadan betimlenir ("Yaprak uçlarında kurumalar başladığı gözlemlenmiştir"). Tabloda "Etiket önerisi | Kaydedilen miktar | Gözlem" gibi sütunlar kullanılır (meb9 2).
- Uygun kökler: K2 nedenini gerekçelendirerek açıklayınız, K24 problemi tek cümleyle özetleyiniz / öneri yazınız, K6 göstergeleri tabloya yazınız, K26 hangi durumu gözlemleyeceğinizi yazınız.
- MEB örnekleri: meb9 s.3 2.1.a; meb10 s.2 1.1; meb11 s.2 1.1.
- Ferrum örnekleri: `2251 1.1`; `2005 5.1`; `2007 7.1`.
- Sıklık: MEB 19 (%21,6); Ferrum 159 (%22,0; 49'u örtük).

**U12 · Grafik**
- Tanım: Sayısal ölçekli eksenleri olan çizgi, nokta ya da sütun grafiği; değer grafikten okunur. Ekseni yalnız sıralama gösteren enerji diyagramı U9'dur.
- Nasıl yazılır: MEB örneği yok. Biçim için Ferrum standardındaki "Görsel" kuralı uygulanır: başlık altta, eksen adı ve birim yazılır.
- Uygun kökler (Ferrum): K15 grafiğe dayanarak matematiksel model öneriniz, K5 etkenleri belirleyiniz, K8 öğrencinin önermesini değerlendiriniz / geliştiriniz.
- MEB örneği: yok (0). Üç kitapçıkta da grafik bulunmuyor.
- Ferrum örnekleri: `2406 6.2`; `2159 9.1`; `2802 2.3`.
- Sıklık: MEB 0; Ferrum 18 kayıt / 5 soru (%2,5).

#### Süreç ve gösterim (U13–U16)

**U13 · Deney / işlem betimlemesi ve basamakları**
- Tanım: Kimin, neyi, nasıl yaptığının anlatımı. Numaralı aşamalar ya da sabit tutulan koşullar da bu türe girer.
- Nasıl yazılır: İşlem, gözlemden ayrı yazılır. Aşamalar "1. aşama / 2. aşama" diye etiketlenir (meb10 3). Varsayımlar açıkça belirtilir: "dış ortamla ısı alışverişi olmadığı kabul edilmiştir" (OY-B3).
- Uygun kökler: K6 tepkime türlerini ve göstergeleri tabloya yazınız, K18 deney sürecini tasarlayınız, K19 değişkenleri yazınız, K1 hangi özelliğin sabit tutulduğunu açıklayınız.
- MEB örnekleri: meb10 s.7 3.1; meb11 s.4 2.2.1; meb10 s.10 5.1.a.
- Ferrum örnekleri: `2004 4.1`; `2611 11.1`; `2257 7.1` (aşamalı model).
- Sıklık: MEB 10 (%11,4); Ferrum 190 (%26,3).

**U14 · Görsel (fotoğraf, düzenek çizimi)**
- Tanım: Olay fotoğrafı, ürün ambalajı görseli ya da düzenek çizimi. Model değildir.
- Nasıl yazılır: "**Görsel**: …" başlığı altta yazılır. Görselde olmayan bir veriye kökte başvurulmaz (OY-B7; meb9 1.3'teki "pH değerleri" hatası).
- Uygun kökler: K6 etiketleri inceleyerek tabloya yazınız, K5 göstergeleri belirleyiniz, K18 gözlem ortamını tasarlayınız.
- MEB örnekleri: meb9 s.2 1.2; meb10 s.2 1.1; meb11 s.2 1.1.
- Ferrum örnekleri: `2801 1.1`–`1.3` (düzenek); `2161 11.1`.
- Sıklık: MEB 8 (%9,1); Ferrum 6 kayıt / 2 soru (%0,8).

**U15 · Denklem / sembolik gösterim / bağıntı**
- Tanım: Tepkime denklemi, elektron dizilimi, ΔH bağıntısı ya da tasarım hesabı sonucu.
- Nasıl yazılır: Denklem bağlamda ya da tabloda alt mikro gösterimin yanında verilir (meb10 4). Hâl sembolleri ve ΔH değeri yazılır. 9. sınıfta tepkime denklemi kullanılmaz (Ferrum'da 0).
- Uygun kökler: K5 tepkime türlerini belirleyiniz, K3 alt mikro düzeyle ilişkilendirerek açıklayınız, K22 net iyon denklemini yazınız, K7 hesaplayınız.
- MEB örnekleri: meb10 s.9 4.1.a; meb10 s.9 4.2.a; meb11 s.9 5.3.
- Ferrum örnekleri: `2251 1.3`; `2353 3.4`; `2559 9.2`.
- Sıklık: MEB 14 (%15,9); Ferrum 131 (%18,1). Ferrum'da en sık kök K7 hesaplama (40).

**U16 · Metin / etiket / belge / alıntı ifade**
- Tanım: Ürün etiketi, güvenlik uyarısı, kılavuz, gazete başlığı, firma hesabı ya da bağlamdan alıntılanmış bir ifade. Sınır: alıntı *bilgi kaynağı* olarak kullanılıyorsa (doğruluğu tartışılmıyor, öğrenci onu kullanarak açıklıyor) U16'dır; doğruluğu veriyle sınanacaksa verilen ifadedir (U1–U6); tarihsel bilim insanı varsayımıysa U8'dir.
- Nasıl yazılır: Alıntı tırnak içinde aynen verilir ("Su kaynaklarına taşınmasını önleyiniz."). Etiket kutusu bir görsel olarak sunulur.
- Uygun kökler: K2 uyarının nedenini ve önemini gerekçelendirerek açıklayınız, K3 ifadeyi … ile ilişkilendirerek açıklayınız, K25 seçimi değerlendiriniz.
- MEB örnekleri: meb9 s.5 2.4.ç; meb9 s.5 2.4.b ("ek durulama gereksinimi" ifadesi); meb9 s.2 1.3.
- Ferrum örnekleri: `2402 2.4`; `2006 6.3`; `2811 11.2` (gazete başlığı).
- Sıklık: MEB 13 (%14,8; etiket 11 + alıntı 4, 2 alt soruda ikisi birlikte); Ferrum 72 (%10,0).

#### Bağlam ve bağlantı (U17–U22)

**U17 · Bağlam metni (senaryo)**
- Tanım: Gerçek yaşam, laboratuvar, simülasyon ya da tarih durumu anlatan giriş metni.
- Nasıl yazılır: Her ana soru bir bağlamla açılır ve bağlam "**Buna göre X.1, X.2 …'te yer alan soruları cevaplayınız.**" cümlesiyle biter (OY-B1).
- MEB örnekleri: meb9 s.8 4.1.b; meb10 s.11 6.1.a; meb11 s.10 6.1.
- Ferrum: ayrı kod yok. Bağlam her soruda var; `yonerge` alanı 207/207 soruda dolu ve hepsi "Buna göre … cevaplayınız" kalıbında (betik, havuz alanları). OY-B1 Ferrum havuzunda karşılanıyor.
- Sıklık: MEB'de 7 alt soruda bağlam metni doğrudan uyaran olarak kodlandı.

**U18 · Kuramsal bilgi / sabit**
- Tanım: NA, mol kütleleri, Ea, ilke adları (Aufbau/Hund/Pauli), "bilimsel bilginin değişebilirliği" ilkesi.
- Nasıl yazılır: Sabitler tablonun altında parantez içinde verilir: "(H: 1 g/mol, C: 12 g/mol; 1 mol = 6,02x10²³ tanecik)" (OY-B6; meb10 s.11) ya da yönergenin altında: "(Mol kütlesi g/mol H: 1, N: 14, C: 12, N<sub>A</sub> = 6,02x10²³)" (meb10 s.13). Kökte madde listesi olarak da verilebilir: "• Avogadro sayısı (N<sub>A</sub>), • Mol kütlesi (M<sub>A</sub>)" (meb10 7.1).
- Uygun kökler: K8 kuramsal bilgileri kullanarak test ediniz, K7 hesaplayınız, K23 tanımlayınız.
- MEB örnekleri: meb10 s.13 7.1; meb9 s.15 7.2.a; meb10 s.10 5.3.
- Ferrum örnekleri: `2305 5.2`; `2301 1.2`; `2709 9.1`.
- Sıklık: MEB 8 (%9,1); Ferrum 57 kayıt / 16 soru (%7,9). Ferrum'da bu kod `sab` alanından atanıyor (`_siniflama.py`); `sab` alanı 207 sorunun 16'sında dolu. Sabit gerektirmeyen sorularda alanın boş olması eksik sayılmaz; OY-B6 için denetlenecek olan, hesap isteyen sorularda sabitin verilip verilmediğidir.

**U19 · Ek senaryo (alt soruya özgü yeni durum)**
- Tanım: Alt soruda eklenen yeni bir durum (transfer). Örnekler: 29 g bütan, 3 mol CH4, 17Cl, buzlu içecek, Tasarım 1–2.
- Nasıl yazılır: Ek bilgi alt soruda düz metinle yazılır, görev kalın verilir (OY-A2). Yeni durum ana bağlamdaki ilişkiyi uygulatır.
- Uygun kökler: K7 hesaplayınız + K1 sonucu açıklayınız, K2 gerekçesiyle açıklayınız, K8 iddianın geçerliliğini sorgulayınız.
- MEB örnekleri: meb9 s.15 7.2.b; meb10 s.12 6.2.a; meb11 s.2 1.2.
- Ferrum örnekleri: `2406 6.3`; `2301 1.2`; `2305 5.4`.
- Sıklık: MEB 8 (%9,1); Ferrum 188 (%26,0; otomatik atamada şişme olabilir, bkz. 1.1).

**U20 · Önceki cevap (zincir)**
- Tanım: Öğrencinin bir önceki alt soruda ürettiği cevap (çözüm, tahmin, model, ölçüt, örüntü, hipotez).
- Nasıl yazılır: "Önerdiğiniz / Yaptığınız bu geçerli tahminden / Oluşturduğunuz matematiksel modelden / Keşfettiğiniz örüntüyü / Kurduğunuz hipotezi …". Zincir, becerinin süreç adımlarını izler (OY-A4: örüntü → genelleme → uygulama; önerme → sınama → tahmin → genel yargı).
- Uygun kökler: K13 genel bir yargıya varınız, K2 beklenen etkisini gerekçelendiriniz, K11 modeli geliştiriniz, K15 matematiksel model olarak yazınız.
- MEB örnekleri: meb9 s.12 5.4.b; meb9 s.4 2.3.b; meb11 s.7 4.1.b–4.2.
- Ferrum örnekleri: `2061 1.4` (ulaştığınız genellemeyi kullanarak); `2305 5.3`; `2466 4.4`.
- Sıklık: MEB 12 (%13,6); Ferrum 51 (%7,1).

**U21 · Örüntü dizisi (verilen sıralama)**
- Tanım: Gövdede verilen sıralama (2s → 2p → 3s → 3p → 4s → 3d). Öğrenci diziyi sürdürür ya da genelleştirir.
- Nasıl yazılır: Ortak gövdede "Tablodaki orbital enerjilerinin artış örüntüsünü (…) inceleyiniz." biçiminde verilir.
- Uygun kökler: K17 tabloda yer almayan … için bilimsel veriye dayalı bir tahminde bulununuz, K13 genel bir yargıya varınız.
- MEB örnekleri: meb9 s.12 5.4.a; meb9 s.12 5.4.b.
- Ferrum: yok (0).

**U22 · Analoji (benzetme durumu)**
- Tanım: Kavramı somutlaştıran bir gündelik durum ("1 paket" = 50 parça; vida, somun ya da pul; meb10 s.10).
- Nasıl yazılır: Sayım ve tartım tablosuyla birlikte verilir. Analojiden kimya kavramına geçiş kökte açıkça istenir.
- Uygun kökler: K1 hangi özelliğin sabit tutulduğunu açıklayınız, K23 mol kavramını … üzerinden tanımlayınız.
- MEB örnekleri: meb10 s.10 5.1.a, 5.1.b, 5.3.
- Ferrum: ayrı kod yok. `2301 1.1`–`1.3` ("tartarak sayma", para torbaları) aynı işlevi görüyor.

**UX · Önbilgi olayı (kaçınılır)**: meb9 s.7 3.3.a. Alfa saçılmasının bulguları bağlamda verilmeden "ilişkilendiriniz" isteniyor. Bu, uyaran değil önbilgi yoklamasıdır ve OY-B7 ile çelişir.

### 1.3 Kodlama kuralı: nesne başına bir kod, çift kodlama ve öncelik

1. **Birim nesnedir.** Bir alt sorudaki her ayrı uyaran nesnesi (bir tablo, bir görsel, bir tırnaklı ifade, bir denklem) bir kod alır. Bir alt soruda birden çok nesne varsa her biri kodlanır; bu çift kodlama değil, çok uyaranlılıktır (§1.1 dağılımı).
2. **Tek nesne, tek kod.** Bir nesne iki türe uyuyorsa aşağıdaki öncelik sırasıyla ilk uyan türe kodlanır. İstisna: aynı görselde iki ayrı nesne bulunuyorsa (ör. bir model + üzerine yazılmış öğrenci iddiaları, meb9 s.13) ikisi ayrı nesne sayılır.
3. **Öncelik sırası** (sorulacak soru → kod):
   1. Kaynağa bağlanan ve doğruluğu veriyle sınanacak bir bildirme mi? → U1–U6 (alt tür §1.2'deki etiket / işlev ölçütüyle).
   2. Öğrencinin yaptığı ve düzeltilecek / değerlendirilecek bir nesne mi (şema, denklem, tanım, gruplama, öneri)? → U7.
   3. Yıllı, tarihsel bir bilim insanı varsayımı mı? → U8.
   4. Sayısal ölçekli eksenden değer okunan grafik mi? → U12. Değilse, model, şema ya da sıralama diyagramı mı? → U9. Gerçek nesne fotoğrafı ya da düzenek çizimi mi? → U14.
   5. Sayısal tablo → U10; nitel / gözlem tablosu ya da gözlem cümlesi → U11; işlem anlatısı → U13.
   6. Sembolik gösterim (denklem, dizilim, bağıntı) → U15.
   7. Bilgi kaynağı olarak verilen alıntı, etiket, belge → U16.
   8. Bağlam, sabit, ek senaryo, zincir, örüntü dizisi, analoji → U17–U22.
4. **Bilinen sınır vakaları:**

| Kayıt | Olası kodlar | Karar |
|---|---|---|
| `2353 3.4` | U7 (Deniz'in denklemi), U4 (Deniz'in tırnaklı yargısı), U15 | İki ayrı nesne: U7 + U4; denklem öğrenci ürünü olduğu için U15 değil U7. Ferrum sınıflaması U7 + U15 kodluyor, U4 eksik. Sayım sınıflama dosyasına bağlı olduğu için değiştirilmedi. |
| meb9 s.13 6 (orbital diyagramı) | U9, U12 | U9: eksen yalnız sıralama gösteriyor, sayısal ölçek yok. |
| meb9 s.7 3.3.b | U4, U8 | Görüş U4; varsayımlar bağlamda ayrı nesne olarak U8. |
| meb9 s.5 2.4.b (ek durulama gereksinimi alıntısı) | U16, U4 | U16: ifade bilgi kaynağıdır, doğruluğu tartışılmıyor. |
| U7 – U9 – U15 | öğrenci şeması / hazır model / denklem | Öğrenci yaptıysa U7; hazır modelse U9; hazır sembolik gösterimse U15. |

---

## 2. Kök kalıpları kataloğu

### 2.1 Sıklık ve eşleşme

"Ferrum n" bir kalıbın herhangi bir kayıtta geçiş sayısıdır. "Ferrum ana" kaydın ana kalıbı olduğu durumların sayısıdır.

| Kod | Fiil / kalıp | Ölçtüğü beceri / süreç bileşeni | En sık uyaran (MEB; Ferrum) | MEB n (%) | Ferrum n (%) / ana | Fark (pp) |
|---|---|---|---|---|---|---|
| K1 | …açıklayınız (genel; neden/nasıl) | Neden-sonuç açıklama | U10, U17; U10, U13, U19 | 13 (14,8) | 136 (18,8) / 121 | +4,1 |
| K2 | …gerekçelendirerek açıklayınız / gerekçelendiriniz | Karar ya da yargıyı kanıta bağlama | U10, U11, U16, U4, U20; U10, U19, U13 | 23 (26,1) | 58 (8,0) / 45 | −18,1 |
| K3 | …ile ilişkilendirerek açıklayınız; model/kuram temelinde açıklayınız | Makro–alt mikro–sembolik ya da veri–kuram bağlantısı | U15, U16; U10, U13, U19 | 5 (5,7) | 79 (10,9) / 31 | +5,3 |
| K4 | X ile Y'yi … bakımından karşılaştırınız / kıyaslayınız | Ölçütlü karşılaştırma | U8, U9; U10, U19, U13 | 7 (8,0) | 113 (15,7) / 39 | +7,7 |
| K5 | …belirleyiniz / eşleştirerek belirleyiniz / gruplandırınız | Tanıma, seçme | U15, U9, U14; U10, U11 | 10 (11,4) | 68 (9,4) / 46 | −1,9 |
| K6 | …aşağıdaki tabloya yazınız / tabloyu doldurunuz | Yapılandırılmış yanıt | U13, U14; U10, U11, U13 | 9 (10,2) | 100 (13,9) / 38 | +3,6 |
| K7 | …hesaplayınız / işlem yaparak gösteriniz | Nicel işlem | U10; U10, U15, U19 | 7 (8,0) | 82 (11,4) / 36 | +3,4 |
| K8 | "…" iddiasını / hipotezini değerlendiriniz; geçerliliğini sorgulayınız; test ediniz | Hazır bir ifadeyi kanıtla sınama | U10, U4, U3; U10, U4 | 9 (10,2) | 70 (9,7) / 61 | −0,5 |
| K9 | Desteklenen ve desteklenmeyen / geçersiz olanları belirleyiniz + nedenini açıklayınız | Çoklu ifadeyi kanıtla eleme | U1, U4, U5, U9 | 3 (3,4) | 0 kodlu (görev metninde ≈7: `2255 5.2`, `2256 6.2`, `2258 8.2`, `2057 7.3`, `2058 8.2`) | −3,4 |
| K10 | …önerme oluşturunuz / yazınız + … verileriyle destekleyiniz | Veriden önerme üretme + iddia–kanıt eşleme | U10, U17; U10, U19, U13 | 5 (5,7) | 67 (9,3) / 46 | +3,6 |
| K11 | "…" önermesini / modeli / genellemeyi geliştiriniz | Yanlışlanan ifadeyi düzeltme | U1, U10; U10, U1, U9 | 3 (3,4) | 11 (1,5) / 5 | −1,9 |
| K12 | …(keşfettiğiniz / ulaştığınız) örüntüyü yazınız | Tümevarım 1: örüntü | U10, U9; U10 | 4 (4,5) | 30 (4,2) / 21 | −0,4 |
| K13 | …genel bir yargıya varınız / genelleme cümlesi yazınız / varılabilecek yargıları belirtiniz | Tümevarım 2: genelleme (ürün) | U20, U9, U4; U10 | 5 (5,7) | 28 (3,9) / 24 | −1,8 |
| K14 | Genellemeyi / kuralı yeni durumda sınayınız, uygulayınız | Tümdengelim: kuralı uygulama ve sınama | –; U10, U20, U3 | 0 kodlu (örtük: meb10 s.13 7.2, meb9 s.15 7.2.b) | 16 (2,2) / 11 | +2,2 |
| K15 | …matematiksel bir model olarak yazınız / orantı / bağıntı | Nicel ilişkiyi modelleme | U20, U10; U10, U13, U19 | 1 (1,1) | 30 (4,2) / 19 | +3,0 |
| K16 | …hipotez kurunuz | Hipotez kurma (ürün) | U10, U17; U10 | 1 (1,1) | 14 (1,9) / 12 | +0,8 |
| K17 | …bilimsel veriye dayalı bir tahminde bulununuz / tahmin ediniz | Öngörü | U21; U10, U19 | 1 (1,1) | 19 (2,6) / 15 | +1,5 |
| K18 | …deney / gözlem ortamını tasarlayınız; ölçütleri oluşturunuz | Planlama, ölçüt | U13, U14; U10, U11 | 5 (5,7) | 56 (7,8) / 44 | +2,1 |
| K19 | …bağımlı, bağımsız ve kontrol değişkenlerini yazınız | Değişken kontrolü | U13; U10, U13 | 2 (2,3) | 34 (4,7) / 22 | +2,4 |
| K20 | …(araştırılabilir) bir problem cümlesi / araştırma sorusu yazınız | Sorgulama | U10; U10 | 2 (2,3) | 23 (3,2) / 23 | +0,9 |
| K21 | …tanecik modellerini çiziniz / modelleyiniz / oklarla gösteriniz | Model oluşturma (çizim) | U11, U15; U10, U11 | 3 (3,4) | 15 (2,1) / 9 | −1,3 |
| K22 | …net iyon denklemini / elektron dizilimini yazınız | Sembolik gösterim | U15, U19; U10, U11, U15 | 2 (2,3) | 40 (5,5) / 15 | +3,3 |
| K23 | …kavramını … üzerinden tanımlayınız | Operasyonel tanımlama | U22, U18; U10 | 1 (1,1) | 8 (1,1) / 5 | 0,0 |
| K24 | …temel problemi tek cümleyle özetleyiniz / öneri yazınız | Problem çözme (KB3.2) | U11, U10, U16; U10, U11 | 4 (4,5) | 21 (2,9) / 13 | −1,6 |
| K25 | …seçimini / katkısını / sürecini … çerçevesinde değerlendiriniz | Çok ölçütlü yargı | U8, U16; U10 | 3 (3,4) | 15 (2,1) / 15 | −1,3 |
| K26 | …ilişkiyi / farkı / gözlem planını yazınız (kısa ürün) | Kısa yapılandırılmış yanıt | U11, U20 | 5 (5,7) | ayrı kod yok | – |
| K27 | …hatayı bulup düzeltiniz | Hata ayıklama | –; U10, U13 | 0 | 14 (1,9) / 2 | +1,9 |
| K28 | …yorumlayınız | (belirsiz) | –; U10, U13 | 0 | 5 (0,7) / 4 | +0,7 |

Örnekler (aynen; MEB / Ferrum):

- **K1** meb10 s.10 5.1.b "Eşit sayıda alınan vida, somun ve pul örneklerinin toplam kütlelerinin farklı olmasının nedenini açıklayınız." / `2071 1.2` "Na'dan Cl'ye doğru atom yarıçapının azalmasının nedenini açıklayınız."
- **K2** meb9 s.11 5.2 "Kararınızı tablodan 4s ve 3d orbital verilerini kullanarak gerekçelendiriniz." / `2251 1.2` "…tablodaki verilerle gerekçelendiriniz."
- **K3** meb10 s.3 1.2 "…alt mikro düzeydeki değişimiyle ilişkilendirerek açıklayınız" / `2251 1.3` "…taneciklerinin yeniden düzenlenmesi temelinde açıklayınız."
- **K4** meb9 s.6 3.1.a "…Dalton ve Thomson atom modellerini atomun iç yapısı bakımından karşılaştırınız." / `2051 1.2` (Rutherford ve Bohr modellerini elektronların konumu ve enerjisi bakımından).
- **K5** meb9 s.9 4.2.a "…elektriksel davranış ve kütle verileriyle eşleştirerek belirleyiniz." / `2258 8.2`.
- **K6** meb10 s.2 1.1 "…gözlemlenebilir göstergeleri belirleyiniz ve aşağıdaki tabloya yazınız." / `2251 1.1`.
- **K7** meb11 s.7 4.1.a "…tablodaki her satır için işlem yaparak gösteriniz." / `2305 5.2`.
- **K8** meb11 s.9 5.4 "…mühendisin iddiasının geçerliliğini sorgulayınız ve gerekçenizi açıklayınız." / `2004 4.3` "…görüşünü tablodaki verilere dayanarak değerlendiriniz".
- **K9** meb9 s.11 5.3 "Verilen çıkarımlardan hangilerinin geçersiz olduğunu belirleyiniz ve … tablodaki sayısal enerji düzeylerini kullanarak açıklayınız." / `2258 8.2`.
- **K10** meb9 s.10 5.1.a "…önermenizi yazınız ve tablodan bir veri grubuyla destekleyiniz." / `2056 6.1`.
- **K11** meb11 s.6 3.5 "Tablodaki verilerden hareketle bu önermeyi geliştiriniz. Yeni önermenizi … hesaplayarak destekleyiniz." / `2257 7.3`.
- **K12** meb9 s.15 7.1.a "…ulaştığınız örüntüyü yazınız." / `2066 6.2`.
- **K13** meb9 s.12 5.4.b "…genel bir yargıya varınız." / `2068 8.3` "…iyon oluşumuna ilişkin bir genelleme yazınız."
- **K14** (MEB örtük) meb10 s.13 7.2 "Bu ilişkileri yeni bir duruma uygulayarak 3 mol CH4 örneğinin … hesaplayınız." / `2067 7.1` "Öğrencinin kuralını … A grubu elementlerinde sınayarak …"; `2061 1.4`.
- **K15** meb11 s.7 4.1.b "…K ve O sembollerini kullanarak matematiksel bir model olarak yazınız." / `2406 6.2`.
- **K16** meb10 s.11 6.1.a "…kuramsal temele dayalı bir hipotez kurunuz. Kurduğunuz hipotezi … test ediniz." / `2611 11.4`.
- **K17** meb9 s.12 5.4.a / `2410 10.4`.
- **K18** meb11 s.6 3.4 "…bir deney tasarlayınız. Deney planınızı aşağıdaki tabloya yazınız." ve meb11 s.10 6.1 (ölçüt, +/–) / `2712 12.1`, `2553 3.2`.
- **K19** meb11 s.4 2.2.1 / `2156 6.2`.
- **K20** meb11 s.3 2.1.1 / `2803 3.1`.
- **K21** meb9 s.15 7.2.b "…oklarla gösteriniz." / `2451 1.1`.
- **K22** meb10 s.9 4.2.a / `2063 3.4`.
- **K23** meb10 s.10 5.3 / `2301 1.3`.
- **K24** meb9 s.3 2.2.a "Mutfaktaki temel problemi tek cümleyle özetleyiniz." / `2006 6.2`.
- **K25** meb9 s.9 4.3.b / `2001 1.4`.
- **K26** meb9 s.7 3.2.a "…nötr bir atomda bu iki parçacığın sayıları arasındaki ilişkiyi yazınız."
- **K27** (MEB yok) / `2054 4.1` "hatalı veriyi belirleyiniz ve doğrusunu yazınız".
- **K28** (MEB yok) / `2608 8.2`, `2611 11.2`.

**Bileşik kök.** İki ölçü var, ikisi de betikten üretilir. (1) *Çok kalıp* (sınıflamada en az iki ham kalıp kodu): MEB 46/88 (%52), Ferrum 326/722 (%45). (2) *Emir fiili sayısı* (kök / görev metninde farklı emir fiili; tırnak içi metin atılır, -dığınız / -acağınız sıfat-fiilleri elenir): en az iki fiil MEB 34/88 (%39), Ferrum 135/722 (%19); üç ve daha çok fiil MEB 4 (meb10 s.3 1.2, meb10 s.7 3.2, meb11 s.8 5.1, meb11 s.10 6.1), Ferrum 5 (`2451 1.1`, `2501 1.4`, `2753 3.3`, `2754 4.1`, `2057 7.4`). Düzenli ifade sayımıdır; "ediniz" gibi yardımcı fiiller ayrı fiil sayılır. MEB'deki tipik bileşik kalıplar şunlardır: "belirleyiniz + açıklayınız", "oluşturunuz + destekleyiniz", "test ediniz + gerekçelendiriniz", "hesaplayınız + sonuçlarınızdan yararlanarak açıklayınız".

**Bağlayıcı ifadeler (MEB; alt soru sayısı, betikten).** Kapsam: "kökte" yalnız kalın görev metnidir; "kök + ortak gövde" alt soruların ortak giriş cümlesini de içerir (ör. meb10 s.11 6.1.b'deki hipotez cümlesi).

| İfade | Kökte | Kök + ortak gövde | Ferrum görevde (/722) |
|---|---|---|---|
| dikkate alarak | 13 | 15 | 12 |
| yararlanarak | 11 | 15 | 63 |
| verileriyle / kanıtlarla / kanıtlara dayandırarak | 7 | 7 | 21 |
| inceleyerek / inceleyiniz | 6 | 10 | 6 |
| …-den hareketle | 5 | 5 | 6 |
| ilişkilendirerek | 4 | 4 | 20 |
| bakımından / açısından | 5 | 5 | 34 |
| zincir sıfat-fiili (Önerdiğiniz / Oluşturduğunuz / Keşfettiğiniz / Yaptığınız / Ulaştığınız / Kurduğunuz / Vardığınız / Belirlediğiniz / Elde ettiğiniz) | 18 | 18 | 19 |

### 2.2 Kaçınılacak kökler (gerçek örneklerle)

| Tür | Örnek | Neden | Ne yapılmalı |
|---|---|---|---|
| Bağlamda olmayan veriye başvuran | meb9 s.2 1.3 ("…etiket ve güvenlik bilgilerini (pH değerleri …)"; görselde pH yok) | Öğrenci yanıt veremez (OY-B7) | Kökte geçen her veri bağlamda bulunmalı |
| Önbilgi olayına dayanan | meb9 s.7 3.3.a (alfa saçılması bulguları verilmeden "ilişkilendiriniz") | Beceri değil bilgi ölçer | Bulguyu tablo ya da metin olarak ver (U10/U16) |
| Çok parçalı (3 emir fiili) | meb10 s.3 1.2 (belirleyiniz, açıklayınız, çiziniz); meb11 s.10 6.1 (oluşturunuz, gösteriniz, belirtiniz); MEB'de ayrıca meb10 s.7 3.2, meb11 s.8 5.1; Ferrum `2451 1.1`, `2501 1.4`, `2753 3.3`, `2754 4.1`, `2057 7.4` | Puanlama dağılır | MEB 3 fiili ancak cevap alanını tabloya bölerek kullanıyor (1.2: tablo + çizim hücresi; 6.1: +/– tablosu). 3 fiil varsa cevap alanı bölünmeli. 2 fiil olağandır (OY-F2) |
| Yargıyı kökte veren | `2251 1.2` ("5. deneydeki gözlemlerin kimyasal değişime kanıt olmadığını … gerekçelendiriniz"); `2058 8.3` ("bu çıkarımın verilerden neden çıkarılamayacağını açıklayınız"); meb9 s.7 3.2.c ("Rutherford'un neden … yetersiz kaldığını") | Ölçülen beceri yargıysa (FBAB11, FBAB12, FBAB4) yanıt kökte verilmiş olur | Yalnız gerekçe ölçülecekse kabul edilir. Değerlendirme maddesinde yargıyı öğrenciye bırak: "desteklenip desteklenmediğini" (meb9 5.2), "geçerliliğini sorgulayınız" (meb11 5.4) |
| Atıfsız / belirsiz kök | Ferrum'da 177 kayıtta tablo var ama görev atıf yapmıyor (ör. `2071 1.2`, `2410 10.4`); "yorumlayınız" 5 kayıt (`2608 8.2`, `2611 11.2`), MEB'de 0 | Hangi veriyle ve ne kadar yanıt verileceği belli değil | Kullanılacak veriyi ve kapsamı söyle (OY-F3): "tablodaki n = 2 veya n = 3 orbitallerinin verileriyle", "üç adet önerme", "tek cümleyle". "yorumlayınız" yerine K1/K8 kullan |
| Tek başına soru cümlesi | meb11 s.3 2.1.2 ("…açığa çıkan ısı miktarını nasıl etkiler?") | MEB bunu yalnız "Gerekçesiyle açıklayınız." ile birlikte kullanıyor (1 kez) | Soru cümlesinin ardından her zaman emir kipinde bir görev gelmeli (OY-F1) |

---

## 3. Uyaran × kök eşleşme tablosu

Hücreler **MEB/Ferrum** alt soru sayısıdır (çok etiketli; boş hücre = 0/0). Satırlar U kodları, sütunlar K kodlarıdır (bkz. §1 ve §2).

| | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 | K10 | K11 | K12 | K13 | K14 | K15 | K16 | K17 | K18 | K19 | K20 | K21 | K22 | K23 | K24 | K25 | K26 | K27 | K28 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U1 | 0/5 | 3/11 | 0/3 | 1/11 | 1/2 | 1/6 | 1/0 | 0/3 | 1/0 | 1/6 | 3/5 |  | 0/1 |  |  |  |  | 1/1 |  |  | 0/1 |  |  |  |  |  | 0/1 |  |
| U2 | 0/2 |  |  |  |  | 0/1 | 0/1 | 0/5 |  | 0/2 | 0/1 |  |  | 0/1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| U3 | 1/2 | 2/1 |  |  | 0/1 |  | 0/3 | 3/7 |  | 0/1 | 0/1 |  |  | 0/4 |  | 0/4 |  |  | 0/1 |  |  |  |  |  |  |  |  |  |
| U4 | 0/7 | 5/3 | 0/2 | 0/8 | 0/1 | 0/3 | 0/2 | 4/28 | 1/0 | 0/9 |  |  | 2/3 | 0/2 |  |  |  | 0/1 | 0/3 |  |  |  |  | 0/1 |  |  | 0/3 |  |
| U5 | 0/2 | 1/1 |  | 1/4 | 0/1 |  |  | 1/6 | 1/0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| U6 | 0/2 | 0/1 |  | 0/3 |  |  | 0/1 | 0/7 |  |  |  |  | 0/4 |  |  |  | 0/1 |  |  |  |  |  |  |  |  |  |  |  |
| U7 | 0/6 |  | 0/1 | 0/6 | 0/2 |  |  | 0/3 |  | 0/1 | 0/1 |  |  |  |  |  |  | 0/1 |  |  | 0/1 |  | 0/1 |  |  |  | 0/1 |  |
| U8 | 2/0 | 1/0 | 1/0 | 3/0 | 1/0 |  |  | 1/0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 2/0 |  |  |  |
| U9 | 2/6 | 4/5 | 1/1 | 3/4 | 3/3 | 3/8 |  | 1/3 | 2/0 | 1/3 | 1/3 | 2/1 | 3/1 |  |  |  | 0/2 | 1/3 |  |  | 0/3 | 1/5 |  |  |  |  | 0/3 |  |
| U10 | 7/95 | 16/40 | 1/55 | 4/85 | 4/47 | 3/52 | 6/62 | 7/54 | 1/0 | 4/46 | 2/7 | 4/24 | 3/23 | 0/14 | 1/22 | 1/10 | 1/15 | 2/32 | 1/25 | 2/17 | 0/8 | 0/25 | 0/7 | 4/13 | 1/12 | 2/0 | 0/8 | 0/4 |
| U11 | 1/27 | 6/10 | 2/14 | 0/26 | 3/16 | 3/34 | 0/12 | 0/11 |  | 0/14 |  | 0/4 | 0/5 | 0/1 | 0/5 | 0/1 | 0/2 | 1/20 | 0/3 | 0/5 | 2/6 | 0/13 | 0/1 | 4/6 | 1/3 | 3/0 | 0/4 | 0/1 |
| U12 | 0/4 | 0/2 | 0/4 |  | 0/2 | 0/4 | 0/3 | 0/1 |  | 0/4 | 0/1 |  |  | 0/1 | 0/2 |  |  | 0/1 | 0/3 |  |  |  |  | 0/2 |  |  |  |  |
| U13 | 2/43 | 0/18 | 1/27 | 0/35 | 2/4 | 5/31 | 0/26 | 0/22 |  | 0/19 | 0/3 | 0/2 | 0/2 | 0/3 | 0/13 | 0/6 | 0/8 | 3/16 | 2/9 | 0/7 | 1/4 | 0/5 | 0/2 | 0/7 | 0/3 |  | 0/6 | 0/3 |
| U14 | 1/2 | 1/0 | 1/0 | 0/1 | 3/1 | 4/1 |  |  |  |  |  | 0/1 |  |  |  |  |  | 2/0 | 0/1 | 0/1 | 1/0 |  |  |  | 1/0 | 1/0 |  |  |
| U15 | 1/18 | 2/13 | 3/14 | 0/18 | 5/7 | 2/21 | 2/40 | 2/17 |  | 1/16 | 0/2 | 1/2 | 0/1 | 0/3 | 0/5 | 0/1 | 0/4 | 0/9 |  | 0/2 | 2/3 | 1/11 |  |  | 0/1 |  | 0/2 | 0/1 |
| U16 | 3/13 | 6/3 | 2/7 | 0/7 | 0/7 | 1/9 | 0/1 | 1/7 |  | 0/4 |  | 0/7 | 0/6 | 0/3 |  |  | 0/2 | 1/5 | 0/2 | 0/2 |  | 0/6 | 0/1 | 2/7 | 2/3 |  | 0/1 |  |
| U17 | 3/– |  |  |  | 1/– | 1/– |  | 1/– |  | 2/– |  |  |  |  |  | 1/– |  | 2/– |  |  |  |  |  |  |  |  |  |  |
| U18 | 1/7 | 2/4 | 0/3 | 0/6 | 1/7 | 2/8 | 1/18 | 3/11 |  | 0/1 | 0/1 | 0/2 | 1/0 | 0/1 | 0/1 | 1/2 |  | 1/4 | 0/1 |  | 0/2 | 0/2 | 1/1 |  | 1/0 |  | 0/1 |  |
| U19 | 3/41 | 3/22 | 0/24 | 0/38 | 0/16 | 0/31 | 2/37 | 2/10 |  | 0/19 |  | 0/4 | 0/4 | 0/4 | 0/10 | 0/6 | 0/12 | 0/18 | 1/9 | 0/4 | 1/6 | 1/8 | 0/2 | 0/1 | 0/2 |  | 0/5 | 0/1 |
| U20 | 1/5 | 5/9 | 0/7 | 1/4 | 1/3 |  | 1/9 | 0/5 |  | 0/16 | 1/5 | 1/3 | 4/2 | 0/9 | 1/4 |  | 0/4 | 0/5 |  |  |  | 0/7 | 1/1 | 0/2 |  | 2/0 |  |  |
| U21 |  | 1/– |  |  |  |  |  |  |  |  |  |  | 1/– |  |  |  | 1/– |  |  |  |  |  |  |  |  |  |  |  |
| U22 | 2/– |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1/– |  |  |  |  |  |
| UX |  |  | 1/– |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 1/– |  |  |  |

Not: K9 ve K26 Ferrum sözlüğünde ayrı kod değil. Bu yüzden Ferrum sütunları 0 görünür (K9 ≈7 kayıt görev metninde var). "–": Ferrum bu uyaranı kodlamıyor.

**Önerilen çekirdek eşleşmeler** (MEB'de en az iki kez görülenler ya da beceri zincirinin adımları):

| Uyaran | Önerilen kök(ler) | Beceri | MEB dayanağı |
|---|---|---|---|
| U1 önerme (A/B, A–Ç) | K9 + K2; K4 + K2; K11 | FBAB4, FBAB9 | meb9 5.2; meb10 2.1.b, 2.2; meb11 2.2.3, 3.5 |
| U2 genelleme / kural | K8 (verileri kanıt olarak) → K11 (geliştiriniz) → K14 (yeni durumda) | FBAB10, FBAB11 | meb10 7.2 (örtük); Ferrum `2257 7.2`–`7.3` |
| U3 hipotez | K8 (test ediniz) + K2 | FBAB11, FBAB6 | meb10 6.1.b, 7.1; meb11 3.2 |
| U4 iddia | K8 (geçerliliğini sorgulayınız) + K2; K9 | FBAB12, FBAB4 | meb9 6.2; meb10 6.2.b; meb11 5.4, 6.3 |
| U5 çıkarım | K9 + sayısal veriyle açıkla; K4 (veriye dayalı olan / olmayan yönler) | FBAB4, KB2.11 | meb9 5.3; meb11 5.2 |
| U8 tarihsel varsayım | K4 (… bakımından), K5 (temel fark), K25 (ilke çerçevesinde) | FBAB8 | meb9 3.1, 4.1, 4.3 |
| U9 model / diyagram | K10 (üç önerme), K9, K13, K6, K3 | FBAB4, FBAB1, FBAB9 | meb9 6.1–6.3; meb10 2.1.a, 4.2.b |
| U10 veri tablosu | K12 → K13 → K17; K10; K7 → K1 | FBAB10, FBAB4 | meb9 5.1–5.4, 7.1–7.2; meb11 4.1–4.2 |
| U11 gözlem kaydı | K2 (nedeni) → K24 (özetle, öneri) → K26 (hangi durumu gözlemleyeceğinizi) | KB3.2, FBAB1 | meb9 2.1–2.5 |
| U13 deney betimlemesi | K19, K18 (planı tabloya), K20 | FBAB6, FBAB7 | meb11 1.1, 2.2.1–2.2.2, 3.3–3.4 |
| U20 önceki cevap | K13, K2, K15 | zincir | meb9 2.3.b, 5.4.b; meb11 4.1.b–4.2 |

---

## 4. Ferrum ile MEB farkı

### 4.1 Ferrum'da az kullanılan ya da hiç kullanılmayan uyaranlar ve kökler

| # | Öğe | MEB | Ferrum | Yorum |
|---|---|---|---|---|
| 1 | **K2 gerekçelendirme** | %26,1 (23) | %8,0 (58) | En büyük kök farkı (−18,1 pp). MEB K2 = 23: "gerekçe + açıkla" kodu (GEREKCE_ACIKLA) 13, "gerekçelendiriniz" 10. GEREKCE_ACIKLA'nın 10'u "gerekçelendirerek / gerekçesiyle / gerekçeleriyle [birlikte] açıklayınız" türünde biter (birebir "gerekçelendirerek açıklayınız" 3: meb9 2.1.a, 2.1.b, 2.4.ç); 3'ü "açıklayınız" ile bitmez (meb9 1.3 "…gerekçelendirerek … değerlendiriniz", meb9 3.2.b "…gerekçelendirerek yazınız", meb9 5.4.b "…gerekçesiyle birlikte açıklayarak yazınız"). MEB'de en sık son fiil "açıklayınız" (28). Ferrum'da "gerekçe… açıklayınız" türü 8 kayıt |
| 2 | **U9 model / diyagram** | %20,5 (18) | %5,1 (37; 13 soru) | −15,3 pp. Ferrum'da 11. sınıfta yalnız 1 kayıt var. MEB'de üç sınıfta da kullanılıyor (meb11 6: çarpışma öncesi/sonrası modeli) |
| 3 | **U8 tarihsel varsayım, U21 örüntü dizisi, U22 analoji** | %10,2 / %2,3 / %3,4 | kodlu 0 (≈6 / 0 / 2301) | Ferrum'da tür olarak tanımlı değil. Tarihsel varsayım FBAB8 için MEB'in ana uyaranı |
| 4 | **U20 zincir (önceki cevap)** | %13,6 (12) | %7,1 (51) | MEB alt soruları birbirinin ürününü kullanıyor (tahmin → yargı; model → genelleme). Ferrum'da alt sorular daha bağımsız |
| 5 | **U14 görsel** | %9,1 (8) | %0,8 (6; 2 soru) | Ferrum'da fotoğraf ya da ambalaj görseli neredeyse yok |
| 6 | **K9 desteklenen / desteklenmeyen** | %3,4 (3) | kodlu 0 (≈7) | Eleme kalıbı Ferrum'da "belirleyiniz" ya da "gerekçelendiriniz" altında dağınık |
| 7 | **U16 metin / etiket** | %14,8 | %10,0 | −4,8 pp. Ferrum'da 20 soruda var, 9. sınıfta yoğun (40 kayıt) |

### 4.2 Ferrum'da MEB'den çok kullanılanlar

| # | Öğe | MEB | Ferrum | Yorum |
|---|---|---|---|---|
| 1 | **U19 ek senaryo** | %9,1 | %26,0 | +16,9 pp. Sayı otomatik atamadan dolayı şişkin. Yine de Ferrum alt sorularına daha çok yeni bilgi ekliyor; bu okuma yükünü artırıyor |
| 2 | **U13 deney / işlem betimlemesi** | %11,4 | %26,3 | +15,0 pp. Ferrum'da deney anlatısı baskın; MEB'de yalnız FBAB1, FBAB6 ve FBAB7 sorularında |
| 3 | **U10 sayısal tablo** | %56,8 | %68,8 | +12,0 pp. U10 kayıtlarından 128'inde (Ferrum'un %17,7'si) sayısal tablo var ama görev ona atıf yapmıyor (örtük). Sayısal ya da nitel örtük tablo olup açık atıflı hiç tablo olmayan kayıt 177 (%24,5) |
| 4 | **K4 karşılaştırma** | %8,0 | %15,7 | +7,7 pp. Ferrum'da çoğu zaman ara fiil olarak geçiyor ("karşılaştırarak") |
| 5 | **K3 kuramla açıklama, K22 denklem yazma, K15 matematiksel model** | %5,7 / %2,3 / %1,1 | %10,9 / %5,5 / %4,2 | Ferrum konu bilgisine daha yakın kökler kullanıyor |
| 6 | **U2 verilen genelleme, U6 verilen tahmin, U7 öğrenci ürünü, U12 grafik, K14, K27** | 0 | 9 / 11 / 14 / 18 / 16 / 14 | MEB'de hiç görülmeyen ama becerilere uygun türler. Ferrum'da da az. Kullanılırsa MEB biçim kurallarına (tırnak, etiket, kişi adı) uyulmalı |

### 4.3 Öneriler

1. **Genelleme sınama uyaranı (U2 + K8 → K11 → K14) artırılmalı.** Şu an 9 kayıt / 7 soru var ve 11. sınıfta yalnız 2 kayıt. Önerilen zincir: öğrencinin tırnak içindeki aşırı geniş genellemesi verilir; "verileri kanıt olarak kullanarak değerlendiriniz" (`2462 12.4`); ardından "tüm verilerle uyumlu olacak biçimde geliştiriniz" (`2257 7.3`); sonunda yeni durumda uygulanır (meb10 7.2 kalıbı). Bu zincir FBAB10 ve FBAB11 süreç sırasıyla örtüşür (OY-A4).
2. **Gerekçelendirme ikinci cümlesi standartlaştırılmalı.** MEB'in K2 kullanımı Ferrum'un üç katından fazla. Değerlendirme, belirleme ve test köklerinin ardına "Kararınızı / Görüşünüzü / Ulaştığınız sonucu … verileriyle gerekçelendiriniz." eklenmeli (meb9 5.2, meb10 2.1.b, 6.1.b).
3. **Etiketli ifade listeleri (U1, U5, U4 numaralı) ve K9 eleme kalıbı artırılmalı.** "A/B Önermesi", "1.–4. Çıkarım" ya da "1.–4. Öğrenci" listesi verilir; kök "desteklenen ve desteklenmeyenleri belirleyiniz, desteklenmeyenlerin neden geçersiz olduğunu … kanıtlarla açıklayınız" olur (meb9 5.3, 6.2).
4. **Model / diyagram uyaranı 11. sınıfa da eklenmeli** (Ferrum'da 1 kayıt). MEB meb11 6'da simülasyon modeli ve ölçüt tablosu kullanıyor.
5. **Zincir (U20) bilinçli kurulmalı.** Bir alt sorunun ürünü (tahmin, örüntü, model) bir sonraki alt sorunun uyaranı olur: "Yaptığınız bu geçerli tahminden …", "Oluşturduğunuz matematiksel modelden yararlanarak …".
6. **Atıfsız tablo (177 kayıt) giderilmeli.** Her kök kullanacağı veriyi adıyla anmalı (OY-F3).
7. **Ek senaryo ve deney anlatısı azaltılmalı.** MEB alt sorunun ortanca 2 uyaranla çalışıyor. Yeni bilgiyi alt soruya değil ana bağlama koymak okuma yükünü düşürür.
8. **FBAB8 için tarihsel varsayım tablosu** (yıllı I./II. Varsayım) ve KB3.2 için gözlem → özet → öneri → sınama zinciri (meb9 2) örnek alınmalı.
9. Kavram haritası iki kaynakta da yok. Karşı örnek yalnız kökte bir kez geçiyor (`2753 3.3`). Bu iki tür eklenecekse MEB dayanağı olmadığı not edilmeli.

---

## 5. Yazım kuralları (uyaran türüne göre)

Kural kodları `standart/OYSS_Yazim_ve_Puanlama_Kurallari.md` dosyasındaki koddur. Çelişkiler ⚠ ile işaretlendi.

**U1 Önerme**
1. Giriş cümlesi kimin, neye dayanarak önerdiğini söyler. OY-B4 gereği önerme ya tırnak içinde ya da harf / numara etiketli liste hâlinde verilir ve "önerme" diye adlandırılır. Set için tercih edilen biçim madde imiyle "**A Önermesi**: "…"" (kalın etiket + tırnak; meb9 s.11). Tek önerme etiketsiz, tırnak içinde verilebilir (meb11 s.6 3.5 bağlamda; meb11 s.5 2.2.3 kökün içinde). Öğretmen modeli "A) … Ç)" tırnaksız harf listesiyle verilebilir (meb10 s.4).
2. Bir set içinde en az bir desteklenen ve bir desteklenmeyen önerme bulunur. Öğretmen modelinde biri kasıtlı yanlış olabilir (meb10 2/Ç).
3. Kök yargıyı öğrenciye bırakır ("desteklenip desteklenmediğini") ve kullanılacak veriyi adlandırır ("4s ve 3d orbital verilerini").
4. ⚠ Önerme + gerekçe iki fiillidir. Ferrum Standart Kural 1 "her parça tek görevli" der, MEB ise bileşik görevi olağan kullanır (OY-F2 aykırı). Bu katalog MEB'i izler; en çok 2 fiil, 3 fiil varsa cevap alanı bölünür.

**U2 Genelleme / kural**
1. Kişi adıyla ve tırnak içinde verilir; "genelleme" ya da "kural" sözcüğü açıkça yazılır (`2462 12.4`, `2067 7.1`).
2. Genelleme, tablodaki en az bir veriyle çelişecek kadar geniş kurulur. Çelişen veri bağlamda bulunmalıdır (OY-B7).
3. Alt sorular şu sırayı izler: sına → geliştir → yeni durumda uygula (OY-A4 FBAB10 sırası).
4. MEB'de verilen genelleme yok. Bu türün biçimi OY-B4'teki "öğrenci iddiası / hipotezi" kuralından uyarlanmıştır.

**U3 Hipotez**
1. "Bir öğrenci, verileri incelemeden önce "*…*" hipotezini öne sürmüştür." Bağlamda ya da alt soru girişinde tırnak içinde ve italik yazılır (meb10 s.11, s.13); kökün içine gömülürse tırnak içinde kalın-düz yazılır (meb11 s.5 3.2) (OY-B4, OY-D5).
2. Hipotez genel bir neden-sonuç ya da orantı ilişkisi kurar (belirli tek bir durumun sonucu tahmindir, U6) ve tablodaki bir örnek çiftiyle sınanabilir olmalıdır. Veriden önce ya da sonra kurulabilir.
3. Kök "test ediniz" ile kurulur. Kullanılacak kavramlar "•" listesiyle verilebilir (meb10 7.1; OY-F3).

**U4 İddia / görüş**
1. Kişi (öğrenci, mühendis, stajyer) + tırnak + "iddiasını / görüşünü". Birden çok iddia "1. Öğrenci: "…"" biçiminde numaralanır (meb9 s.13).
2. İddia kısmen doğru ya da aşırı genelleme olmalıdır (meb9 3.3.b, meb10 6.2.b). Tamamen doğru iddia K8 için zayıf bir uyarandır.
3. Kök "geçerliliğini sorgulayınız / değerlendiriniz" + gerekçe ister. Kanıt kaynağı adlandırılır ("tablodaki sayısal veriler ve gözlem sonuçlarından").

**U5 Çıkarım**
1. "**1. Çıkarım**: …" kalın etiketle, tırnaksız ve madde imiyle yazılır (meb9 s.11). Çıkarımlar kişilere bağlanıyorsa "**1. Öğrenci**: "*…*"" biçimi kullanılır (kalın kişi etiketi, tırnaklı italik; meb11 s.9 5.2); giriş cümlesi "çıkarım" sözcüğünü içermelidir, yoksa ifade U4 olarak okunur.
2. Liste 3–4 çıkarım içerir; geçerli ve geçersiz çıkarımlar karışıktır.
3. Kök "hangilerinin geçersiz olduğunu belirleyiniz ve … sayısal … kullanarak açıklayınız" olur.

**U6 Tahmin**
1. "Bir öğrenci deneylerden önce şu tahminde bulunmuştur: "…"" Tahmin, dayandığı akıl yürütmeyle birlikte verilir (`2656 6.3`). Tahmin belirli bir durumun beklenen sonucudur; genel bir ilişki ("… arttıkça … düşer") "hipotez" diye etiketlenir.
2. MEB tahmini öğrenciye ürettirir (K17) ve bir sonraki alt soruda U20 olarak kullanır. Verilen tahmin MEB'de yoktur; biçim U4'ten uyarlanmıştır.

**U7 Öğrenci ürünü**
1. Ürün aynen gösterilir (şema, denklem, gruplama). Hata tek ve bulunabilir olmalıdır.
2. Kök "bulup düzeltiniz" ya da "bilimsel tanımla uyumlu olacak biçimde geliştiriniz" olur. MEB'de örneği yoktur.

**U8 Tarihsel kuram / varsayım**
1. Varsayımlar madde imi, kalın etiket ve yılla verilir ("**I. Varsayım (1803)**: "…"", "**II. Varsayım (1913-Modern Geçiş Süreci)**: "…""; meb9 s.8), ya da "Tablo 1: … Temel Varsayımları" tablosu kullanılır.
2. Tarih ve keşif bilgileri tutarlı olmalıdır (OY-B7; nötron 1932).
3. Deney bulgusu ayrıca verilir. Bulgu verilmeden "ilişkilendiriniz" istenmez (meb9 3.3.a, UX).

**U9 Model / şema / diyagram**
1. "**Görsel**: …" başlığı altta ve ortalı yazılır (OY-D6). Eksen ve etiketler yazılır.
2. Aynı sette aynı nesne iki farklı biçimde çizilmez (OY-B7 notu: meb9 5'te üç 3d, 6'da beş 3d).
3. Model, öğrencinin üzerinde iş yapacağı veriyi taşır (enerji sırası, atom sayısı). Kökte "görseldeki verilere dayalı olarak" ifadesi bulunur.
4. Çizim isteniyorsa cevap tablosunda çizim hücresi ayrılır (OY-D3).

**U10 Veri tablosu**
1. "**Tablo**: …" başlığı üstte ve sola yaslı yazılır (OY-D6). Sütun başlığında birim bulunur. Birden çok tablo varsa "Tablo 1", "Tablo 2" diye numaralanır.
2. Sabitler tablonun altında parantez içinde verilir (OY-B6). Kurgu veri için not düşülür ("Veriler soru amacıyla oluşturulmuştur."; OY-B3).
3. Kök tabloya atıf yapar ve kullanılacak satırı ya da sütunu söyler (OY-F3).
4. Tablo, örüntü ve istisna içerecek kadar zengin olmalıdır (meb9 5'te 4s < 3d gibi bir istisna var).

**U11 Gözlem kaydı**
1. Gözlem yorum katılmadan betimlenir; yorumu öğrenci yapar (OY-B2).
2. Gözlem tablosunda işlem, miktar ve gözlem sütunları ayrıdır (meb9 2).
3. Yapılandırılmış yanıt isteniyorsa satır başlıkları dolu, boş bir tablo verilir (OY-D2).

**U12 Grafik**
1. Eksen adı ve birim yazılır; başlık "**Görsel**: …" biçiminde altta yer alır (OY-D6'dan uyarlandı; MEB'de grafik yok).
2. Grafikten sayısal değer okunabilmelidir (ızgara ya da işaretli noktalar).
3. Kök grafiğe açıkça atıf yapar ("grafiğe dayanarak").

**U13 Deney / işlem betimlemesi**
1. İşlem basamakları numaralı ya da aşamalı yazılır ve gözlemden ayrılır.
2. Sabit tutulan koşullar ve varsayımlar açıkça yazılır (OY-B3).
3. Planlama istenen köklerde (K18, K19) "Deney Süreci | Cevabınız" tablosu ya da "Bağımlı değişken:" gibi etiketli satırlar verilir (OY-D4).

**U14 Görsel (fotoğraf / düzenek)**
1. "**Görsel**: …" başlığı altta ve ortalı yazılır (OY-D6).
2. Kökte görselde bulunmayan bir veriye başvurulmaz (OY-B7; meb9 1.3 "pH" hatası).

**U15 Denklem / sembolik gösterim**
1. Hâl sembolleri ve gerekiyorsa ΔH değeri yazılır. Denklem, alt mikro gösterimle aynı satırda ya da tabloda verilir (meb10 4).
2. 9. sınıf 1. yazılı kapsamında tepkime denklemi uyaranı kullanılmaz (MEB meb9'da yalnız elektron dizilimi var; Ferrum 9. sınıfta 0).

**U16 Metin / etiket / alıntı**
1. Alıntı tırnak içinde ve aynen verilir ("Su kaynaklarına taşınmasını önleyiniz.").
2. Etiket kutusu görsel olarak sunulur; kök etikette yazan bilgiyi kullanır (OY-B7).
3. Kök, alıntıyı bağlamdaki bir veriyle ilişkilendirir (meb9 2.4.b).

**U17 Bağlam metni**
1. Her ana soru bir bağlamla açılır ve "**Buna göre X.1, X.2 …'te yer alan soruları cevaplayınız.**" cümlesiyle kapanır (OY-B1).
2. Bağlam gerçek yaşam, laboratuvar, tarih ya da simülasyon durumudur. Hazır veri verilir, yorum öğrenciye bırakılır (OY-B2).

**U18 Kuramsal bilgi / sabit**
1. Sabitler tablonun ya da yönergenin hemen altında parantez içinde verilir (OY-B6). Ferrum'da `sab` alanına yazılır (207 sorunun 16'sında dolu); hesap isteyen her soruda dolu olmalıdır.
2. Kullanılacak kavramlar kökte "•" listesiyle verilebilir (meb10 7.1).

**U19 Ek senaryo**
1. Yeni durum alt soruda düz metinle yazılır; görev kalın ve ayrı bir cümledir (OY-A2, OY-F1).
2. Alt soru başına en çok bir yeni durum eklenir. Ana bağlamdaki ilişkiyi uygulatmalıdır (meb10 6.2.a, 7.2).

**U20 Önceki cevap (zincir)**
1. "Önerdiğiniz / Yaptığınız / Oluşturduğunuz / Keşfettiğiniz …" sıfat-fiilleriyle önceki alt soruya bağlanır.
2. ⚠ Zincir, önceki adımda hata yapan öğrenciyi sonraki adımda da cezalandırabilir. MEB bunu "geçerli tahmin" gibi nitelemelerle sınırlar (meb9 5.4.b). Puanlama anahtarında önceki cevaba göre tutarlılık puanı tanımlanmalıdır. Kurallar dosyasında bu konuda bir kural yoktur.

**U21 Örüntü dizisi**
1. Ortak gövdede ok dizisiyle verilir: "(2s → 2p → … → 3d)".
2. Ardından gelen kök, dizide olmayan bir öğe için tahmin ister (meb9 5.4.a).

**U22 Analoji**
1. Benzetme durumu sayım ve tartım verisiyle desteklenir (meb10 5).
2. Kök analojiden kimya kavramına geçişi açıkça ister: "…mol kavramını … ilişkisi üzerinden tanımlayınız".

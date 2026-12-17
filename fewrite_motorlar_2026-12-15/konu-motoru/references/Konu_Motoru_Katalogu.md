# Konu Motoru Kataloğu

**Durum:** ✅ Onaylandı (07.12.2026) · Dört çalışma biçimi, blok düzeni, KM1–KM10 · Denetleyici: [araclar/konu_denetle.py](araclar/konu_denetle.py)

**Amaç:** Konuyu Ferrum kitabının kendi diliyle yazmak: InDesign'a yapışan kısa maddeler, yanında görsel, hemen ardında soru.

**Dayanak:** Ferrum Yayınları projesinin 46 yazım sohbeti (1.776 mesaj) ve karar dosyaları, dizgiden gelen bölümler, onaylı 9-3 ÖDK metni. Her kuralın hangi sohbetten çıktığı: `projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md`.

**Sınır:** Burada konu metni ve içindeki UYGULA ile BAĞLAM KUR yazılır. Test ve soru bankası test-motoru'nun, ayrı soru soru-motoru'nun, etkinlik kâğıdı etkinlik-motoru'nun işidir. Görseli Codex çizer; burada yalnız tarifi verilir.

**İçindekiler:** 1 Çalışma biçimleri · 2 Blok · 3 Kurallar (KM1–KM10) · 4 UYGULA ve BAĞLAM KUR · 5 Görsel ve not · 6 Teslim · 7 Örnek blok · 8 Kabul edilmiş metinler · 9 Geçerli kararlar · 10 Konu sırası · 11 Kontrol listesi

## 1. Çalışma biçimleri

| Biçim | Gelen istek | Verilen |
|---|---|---|
| **Parça** (varsayılan) | Metin ya da ekran görüntüsü: "maddeleştir", "kısalt", "Ferrum diline çevir" | Yalnız o parça: 3–6 kısa madde, terim kalın, kaynağın sırası |
| **Kalıp** | "p yi yaz", "aynısını basınç için yap" | Onaylanan parçanın kalıbıyla sıradaki başlık; yalnız ad, değer ve bilgi değişir |
| **Konu** | "Çözünme Süreci'ni yaz" | Önce başlık sırası ve ilk blok; onaydan sonra kalanı, blok blok |
| **Birleştir** | "sıra ile ver" | Onaylı metin, görsel, not ve sorular §2'deki sırayla tek akışta; yeni bilgi yok. Cevaplar sonda: "Cevaplar: 7. D, 8. E" |

Hiçbirinde önsöz, rapor, kaynak notu, "hangisini yapayım" sorusu ya da istenmemiş dosya yoktur. Tek istisna: UYGULA ve BAĞLAM KUR sorularının öğretmen sürümündeki kaynak etiketi (§4, KE1–KE5).

**Küçük istekler**

| İstek | Verilen |
|---|---|
| "Not olarak ver" | Başlıksız not, 1–4 satır; verilen cümle aynen |
| "Buna benzer soru yaz" | Aynı kalıp ve kök; yalnız madde, sayı ya da tepkime değişir |
| "Bağlam kur", "tek bağlamdan 2–3 soru" | Kısa gerçek hayat metni, tek görsel ya da grafik, farklı türde sorular |
| "Bu bilgileri dolduracak tablo yap" | Az satırlı boş tablo; satırlar karşılaştırma yaptırır, hiçbir hücre cevabı vermez |
| "Sol tarafa sığacak şekilde çiz" | §5'teki görsel tarifi |
| "Bölümü yaz" | Konu biçimi: uzun bölüm tek seferde dökülmez |

## 2. Blok

Kitap bloklardan kurulur: bir bilgi öğretilir, sorusu sorulur, sonrakine geçilir.

| Parça | Nasıl |
|---|---|
| Başlık | Kısa konu adı: "1. Basınç-Hacim İlişkisi (Boyle Yasası)". ÖÇ kodu yok; en çok iki düzey (konu adı, alt konu adı) |
| Geçiş | Önceki konudan ya da günlük hayattan 1–2 cümle |
| HATIRLA | Gerekirse, en çok 3 madde. Bilgiyi doğrudan verir, yeni konu öğretmez; ardından konuya ÖĞREN etiketiyle dönülür |
| Maddeler | 3–6 madde: ⌬ ana bilgi, ✓ alt bilgi. Bir etki anlatılıyorsa "ne artar, ne azalır, ne değişmez" ile biter |
| Görsel | Desteklediği maddenin yanında, tek sütunda |
| NOT | Gerekirse, başlıksız, 1–4 satır |
| UYGULA | Hemen ardından: önce boş tablo, eşleştirme ya da D/Y; sonra beş seçenekli veya öncüllü soru. Sayısını sayfadaki boşluk belirler |

**BAĞLAM KUR** her blokta değil, 2–4 sayfada bir gelir: tek görsel ya da kısa metin, 2–3 soru.

```
1. Konu Adı

Geçiş cümlesi.

⌬ Ana bilgi.
✓ Alt bilgi.
⌬ Ana bilgi.

[Görsel: sol sütun, 88 mm. Ne çizilecek, nerede, hangi etiketle.]

[Ataşlı mavi not]
✓ Kısa cümle.

UYGULA 1
…
Cevap: D
```

Blok bir kalıptır, zorunlu form değildir: HATIRLA, görsel ve not yalnız işe yarıyorsa girer.

## 3. Kurallar

| Kod | Kural |
|---|---|
| **KM1 Sınır** | Kapsam MEB kitabıdır; programın "girilmez" dediği hesap ve kavram yazılmaz (`Mufredat_ve_MEB_Mantigi.md` §1). Gereken ortaokul bilgisi HATIRLA'ya girer. |
| **KM2 Tamlık** | MEB kitabının o konudaki her sorusu, karekodlardakiler de, bizim metinle çözülür. |
| **KM3 Önce öğret** | Öğretilmemiş kavram soruda, bağlamda ve görselde geçmez. Aynı tanım iki kez verilmez. |
| **KM4 Doğrudan anlat** | Bilgi buldurulmaz, söylenir: küçük bilgi, kısa örnek, kural. "Kabul edilir, varsayılır, yaklaşık" yazılmaz. |
| **KM5 Kısa yaz** | Bir madde bir cümle. Yazdıktan sonra bir kez daha kısaltılır. |
| **KM6 Verilen metin** | Sıra ve bilgi aynı kalır; cümle, örnek ve sayı yenilenir. "Birebir" denirse dokunulmaz; bilimsel yanlış varsa ayrıca söylenir. |
| **KM7 Öğrenci dili** | Mol kütlesi, hız, 273, en kararlı hâl, endotermik. MEB terimi silinmez, yanına "yani …" yazılır. |
| **KM8 Soru** | Önce soru havuzuna bakılır, uygunu yoksa yazılır. Tek kavramdan iki kavrama gider; sayı kolay, madde gerçek. |
| **KM9 Görsel** | Tek sütun (86–95 mm), Arial 9; içinde başlık ve cümle yok. Konu boyunca aynı örnek madde. Çizen Codex. |
| **KM10 Doğruluk** | Değerler gerçek, denklemler denk, hesaplar yeniden yapılmış. |

En çok düzeltme gelen yerler:

| Kural | Böyle değil | Böyle |
|---|---|---|
| KM3 | Maddeler çözücü ve çözüneni anlatıyor, soru "doymuş çözelti" istiyor | Soru yalnız çözücü ve çözüneni ister |
| KM4 | Sizce şeker sıcak çayda neden daha hızlı çözünür? | ⌬ Sıcaklık arttıkça şeker daha hızlı çözünür. |
| KM4 | Gaz taneciklerinin hacmi ihmal edilebilir kabul edilir. | ⌬ Gaz taneciklerinin hacmi, kabın hacmi yanında çok küçüktür. |
| KM5 | ⌬ Hacim artırılırsa gazların derişimleri azalır. Denge, gaz mol sayısının fazla olduğu yöne kayar. | ⌬ Hacim artırılırsa gazların derişimleri azalır.<br>✓ Denge, gaz mol sayısının fazla olduğu yöne kayar. |
| KM6 | Kaynaktaki dört maddeye beşinci bilgi eklemek | Aynı dört bilgi, aynı sıra, yeni cümle ve yeni örnek |
| KM6 | "Katalizörler aktivasyon enerjisini düşürerek tepkimeyi hızlandırır." cümlesinde yalnız "düşürerek" yerine "azaltarak" yazmak | ⌬ Katalizör kullanılan tepkime hızlanır; çünkü daha düşük bir **aktivasyon enerjisi** yeter. |
| KM7 | molar kütle · sürat · denk · 273,15 · referans hâl · ısı veren | mol kütlesi · hız · eşit · 273 · en kararlı hâl · ekzotermik |
| KM7 | MEB'in "açısal koordinat" terimini silmek | Olasılık açısal koordinatlara bağlı değildir; yani her yönde aynıdır. |

**KM6 ayrıntısı:** Verilen metindeki bilimsel yanlış metne işlenmez; metnin altında tek satırla söylenir. "Birebir" denmişse metin olduğu gibi kalır, yanlış yine tek satırla söylenir.

**KM4 ayrıntısı:** Çekince yerine kısa koşul yazılır: "sabit sıcaklıkta", "aynı periyotta".

## 4. UYGULA ve BAĞLAM KUR

**Kaynak etiketi (KE1–KE5, `Mufredat_ve_MEB_Mantigi.md` §4):** her UYGULA ve BAĞLAM KUR sorusunun öğretmen sürümünde başlık `UYGULA <no> · <MEB/MEBİ/OGM bölümü>` ve altında italik tek satır `MEB s. 133 · Kontrol Noktası 2.3/2 ve s. 219 · 15. soru`. Öğrenci metnine basılmaz; piyasa ve Ferrum adı yazılmaz.

**Sıra:** boş tablo, eşleştirme, D/Y, artar–azalır–değişmez, veriden grafik, hesap kutusu → beş seçenekli → öncüllü. Zorluk: tek kavram → iki kavram → özel durum.

**Tablo ve grafik kalıpları** (öğrenci hücreleri ve eğri boş; "sadece tablo" denirse başka bir şey yazılmaz):

| Kalıp | Düzen |
|---|---|
| Değişim tablosu | İncelenen özellik · I. işlem · II. işlem |
| D/Y tablosu | İfade · D · Y |
| Veriden grafik | Dolu veri tablosu → boş grafik → yasanın adı ve bağıntısı için iki boş kutu → kısa a, b, c soruları |

**Öncüllü kalıp** (biri tanım, biri görselin ya da olayın yorumu, biri yaygın yanılgı):

```
Kısa bilgi.

**Buna göre**
I. …
II. …
III. …
**yargılarından hangileri doğrudur?**

A) Yalnız I  B) Yalnız II  C) I ve II  D) I ve III  E) II ve III

Cevap: D
```

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

- Kök kalındır ve ÖSYM dilindedir. "Bir öğrenci …" diye başlanmaz.
- Beş seçenek, tek doğru cevap. Seçenekler kısa ve birbirine yakın uzunluktadır; doğru cevaplar A–E'ye dengeli dağılır.
- Yer darsa öncüllü sorunun seçenekleri yazılmaz; cevap "I ve III" diye verilir.
- Öğretim tablosunda yazan bilgi soruda geri sorulmaz, kullandırılır.
- UYGULA ve BAĞLAM KUR ayrı ayrı numaralanır; numara bölüm boyunca sürer, öncekini bilmiyorsan 1'den başlar.
- Serbest açık uçlu soru ("açıklayınız") yazılmaz; tablo, eşleştirme ve D/Y yazılır.
- Öğrenci sayfasında yalnız cevap vardır, çözüm yoktur: seçeneklide harf, D/Y ve eşleştirmede tek satır. Boş tablonun cevabı istenirse verilir.
- Hesaplı konuda çözümlü örnek, işlem adımlarını gösteren görseldir.
- Yalnız o ana kadar öğretilenle çözülür (KM3).

**BAĞLAM KUR:** "1–2. soruları aşağıdaki bilgilere göre cevaplayınız." diye başlar. Tek ana görsel, grafik ya da kısa metin; 2–3 soru (altı soru yalnız istenince). İşlenen sayfaları kapsar. Olay günlük hayatta kalır, okul deneyine dönmez. Metindeki veri çözüm için gereklidir; sorular birbirinin cevabını vermez. Kullanıcı grafik ya da görsel verdiyse bütün sorular onun verisinden çıkar. Sorular olayın kendi nesnesinde kalır: patlamış mısır bağlamına pistonlu kap girmez.

## 5. Görsel ve not

Görsel köşeli ayraçta, desteklediği maddenin altında tarif edilir:

> [Görsel: sol sütun, 88 mm. Yan yana üç kutu: 1, 2, 3. Birincide uzaklaşan su tanecikleri … Isı oku 1 ve 2'ye girer, 3'ten çıkar.]

- 86–95 mm genişlik, az yükseklik, Arial 9. İçinde başlık, dipnot ve cümle yok; yalnız kısa etiket.
- Konu boyunca aynı örnek madde kullanılır.
- Öğretilmemiş kavram görselde de geçmez.
- Grafik tarifi eksenleri, sabit koşulu ve eğrinin yönünü söyler: [Grafik: P–V, n ve T sabit, azalan eğri]. Dört grafik 2×2 dizilir.
- Kap tarifi türü ve veriyi söyler: [Kap: ideal pistonlu, He gazı, 27 °C].
- "Görseli birebir kullan" denirse yeni çizim tarif edilmez.
- Çizen Codex'tir; çizim `Gorsel_Standardi.md` kurallarına uyar.

Not başlıksızdır ve türü köşeli ayraçta yazılır:

| Not | Ne için |
|---|---|
| [Yeşil not] | Bağıntı ve eşitlik; ≈ değil = yazılır, eşit olmayan birimler (1 atm ile 1 bar) eşitlenmez |
| [Ataşlı mavi not] | Cümle; satırlar ✓ ile başlar |
| [Kırmızı italik] | İstisna |

## 6. Teslim

- Sohbette düz metin. Olduğu gibi InDesign'a yapışır: maddeler ve soru satırları arasında boş satır yoktur.
- H₂O, Na⁺, SO₄²⁻, 1s², 10⁻³, →, ⇄; hâller (k) (s) (g) (suda); ondalık virgül. LaTeX, bağlantı ve kod yok.
- Kalın: yeni terim ve soru kökü.
- Word ve PDF yalnız istenince.

## 7. Örnek blok: 10-5'in ilk konusu

> **1. Çözünme Süreci**
>
> Limonataya atılan şeker bir süre sonra görünmez olur. Şeker yok olmamış, suda çözünmüştür.
>
> ⌬ Bir maddenin başka bir madde içinde homojen dağılmasına **çözünme**, oluşan karışıma **çözelti** denir.  
> ⌬ Dağılan madde **çözünen**, içinde dağıldığı madde **çözücüdür**.  
> ✓ Sulu çözeltilerde çözücü sudur.  
> ✓ Diğer çözeltilerde miktarı fazla olan madde çözücüdür.  
> ⌬ Çözelti, çözücünün fiziksel hâlindedir.
>
> **UYGULA 1**  
> **Aşağıdaki tabloyu doldurunuz.**
>
> | Çözelti | Çözücü | Çözünen | Hâli |
> |---|---|---|---|
> | Sirke (96 g su, 4 g asetik asit) | | | |
> | Tunç (90 g bakır, 10 g kalay) | | | |
> | Dalgıç tüpü (68 L azot, 32 L oksijen) | | | |
>
> Çözünme üç basamakta incelenir.
>
> ⌬ **1. basamak:** Çözücü tanecikleri birbirinden uzaklaşır, ısı alınır.  
> ⌬ **2. basamak:** Çözünen tanecikleri birbirinden ayrılır, ısı alınır.  
> ⌬ **3. basamak:** Çözücü tanecikleri çözünen taneciklerini sarar, ısı verilir.  
> ✓ Çözücü su ise bu olaya **hidratasyon**, değilse **solvatasyon** denir.  
> ⌬ Toplamda ısı alan çözünme **endotermik**, ısı veren çözünme **ekzotermiktir**.  
> ✓ Endotermik çözünmede kap soğur, ekzotermik çözünmede ısınır.
>
> *[Görsel: sol sütun, 88 mm. Yan yana üç kutu: 1, 2, 3. Birincide uzaklaşan su tanecikleri, ikincide ayrılan şeker tanecikleri, üçüncüde suyun sardığı şeker. Isı oku 1 ve 2'ye girer, 3'ten çıkar.]*
>
> *[Ataşlı mavi not]*  
> ✓ Erimede tek madde hâl değiştirir.  
> ✓ Çözünmede bir madde diğerinin içinde dağılır.
>
> **UYGULA 2**  
> Soğuk kompres torbası sıkılınca içindeki katı amonyum nitrat suda çözünür ve torba soğur.  
> **Buna göre**  
> I. Çözünme endotermiktir.  
> II. Su molekülleri iyonları sararken ısı alınır.  
> III. Su molekülleri birbirinden uzaklaşırken ısı alınır.  
> **yargılarından hangileri doğrudur?**  
> A) Yalnız I  B) Yalnız II  C) I ve II  D) I ve III  E) I, II ve III  
> Cevap: D

*ÖSYM 2026'ya göre güncellendi (13.12.2026): öncül öncesi giriş kalın ve noktalamasız ("Buna göre", "… ile ilgili"); kapanış kalın (ÖY-K1, K2, K4, G4).*

KM2 denetimi: MEB 10, s. 151'deki iki soru bu metinle çözülür. Sayfa 149'un soruları sıradaki konunundur.

## 8. Kabul edilmiş metinler

Boy ve dil ölçüsüdür; yenisini yazmadan önce aynı türdekine bakılır. Kullanıcının beğendiği metinlerdir; iki cümleli maddeler KM5'e göre bölünmüştür.

**Geçiş (önceki konudan)**

> Demokritos'un felsefi düşünceleriyle başlayan atom anlayışı, deneysel bulgulara dayanan teori ve modellerle gelişmiştir. Şimdi atom modellerini tarihsel sırasıyla inceleyelim.

**Geçiş (günlük hayattan)**

> Günlük yaşamda karşılaştığımız fiziksel ve kimyasal olaylarda, bağların veya tanecikler arası etkileşimlerin değişmesiyle enerji alınır ya da verilir. Bu enerji alışverişi genellikle ısı yoluyla gerçekleşir.

**Parça: tanım (beş cümlelik paragraftan)**

> ⌬ **Yarıçap**, dairenin merkezinden çemberine ya da kürenin merkezinden yüzeyine olan uzaklıktır.  
> ⌬ Atomun elektron bulutunun kesin bir sınırı yoktur.  
> ✓ Bu yüzden atom yarıçapı doğrudan ölçülemez.  
> ⌬ **Atom yarıçapı**, birbirine temas eden ya da bağ yapmış atomların çekirdekleri arasındaki uzaklıktan yararlanılarak belirlenebilir.

**Parça: neden–sonuç**

> ⌬ Aynı periyotta soldan sağa doğru **katman sayısı değişmez**, proton ve elektron sayıları artar.  
> ⌬ Artan çekirdek yükü, dış katmandaki elektronları genellikle daha güçlü çeker.  
> ✓ Bu yüzden **atom yarıçapı genellikle küçülür**.

**Parça: MEB paragrafından dört madde**

> ⌬ İleri ve geri tepkime hızları eşit olduğunda sistem dengededir.  
> ⌬ Basınç, hacim, sıcaklık veya derişim değişikliği iki tepkime hızını farklı oranlarda değiştirirse denge bozulur.  
> ⌬ Sistem, hızlar yeniden eşitlenene kadar ileri ya da geri yönde ilerler.  
> ⌬ Sistemin hangi yönde ilerleyeceği Le Chatelier ilkesiyle belirlenir.

**Parça: en kısa madde boyu**

> ⌬ Tepkime hızı, tepkenlerin ürünlere dönüşme hızını belirtir.  
> ⌬ Hız değerlendirilirken değişen madde miktarı ve geçen süre birlikte ele alınır.  
> ⌬ Tepkime hızı, maddelerin özelliklerine ve ortam koşullarına bağlıdır.  
> ⌬ Tepkime için yeterli enerjiyle, uygun doğrultuda çarpışma gerekir.  
> ⌬ Birim zamandaki etkin çarpışma sayısı, hızı etkiler.  
> ⌬ Kâğıdın yanması hızlı, gümüşün kararması yavaştır.

**Kalıp: ilk üye ve "p yi yaz" denince gelen ikincisi** (aynı bilgi sırası, aynı cümle kuruluşu)

> **s Orbitali**  
> ⌬ Küresel şekillidir.  
> ⌬ Elektronun bulunma olasılığı **açısal koordinatlara bağlı değildir**; yani çekirdekten aynı uzaklıkta, farklı yönlerde bulunma olasılığı aynıdır.  
> ⌬ Birinci enerji seviyesinden itibaren bütün temel enerji seviyelerinde bulunur.  
> ✓ **1s, 2s, 3s, …** şeklinde gösterilir.  
> ⌬ Her temel enerji seviyesinde **1 tane s orbitali** bulunur.  
> ✓ Her s orbitali en fazla **2 elektron** alır.  
> ⌬ Aynı atomda enerji seviyesi arttıkça s orbitalinin büyüklüğü ve enerjisi artar: **1s < 2s < 3s < 4s**.

> **p Orbitalleri**  
> ⌬ Çekirdeğin iki tarafında uzanan **iki lobdan** oluşur.  
> ⌬ Elektronun bulunma olasılığı **açısal koordinatlara bağlıdır**; yani çekirdekten aynı uzaklıkta, farklı yönlerde bulunma olasılığı değişebilir.  
> ⌬ **İkinci enerji seviyesinden itibaren** bütün temel enerji seviyelerinde bulunur.  
> ✓ **2p, 3p, 4p, …** şeklinde gösterilir.  
> ⌬ İkinci seviyeden başlayarak her temel enerji seviyesinde **3 tane p orbitali** bulunur.  
> ✓ Her p orbitali en fazla **2 elektron**, üç p orbitali toplam en fazla **6 elektron** alır.  
> ⌬ Aynı atomda enerji seviyesi arttıkça p orbitallerinin büyüklüğü ve enerjisi artar: **2p < 3p < 4p**.

**Blok: bir etki**

> **2. Hacmin Dengeye Etkisi**
>
> Sabit sıcaklıkta bir gaz karışımının hacmi değiştirildiğinde, gazların derişimleri aniden değişir. Bu ilk anda gazların mol sayıları değişmez.
>
> ⌬ **Hacim artırılırsa** gazların derişimleri azalır.  
> ✓ Denge, gaz mol sayısının daha fazla olduğu yöne kayar.  
> ⌬ **Hacim azaltılırsa** gazların derişimleri artar.  
> ✓ Denge, gaz mol sayısının daha az olduğu yöne kayar.  
> ⌬ Denklemin iki tarafında gaz katsayıları toplamı eşitse hacim değişikliği dengeyi kaydırmaz.  
> ⌬ Sıcaklık sabit olduğundan denge sabiti Kc değişmez.

**Blok: yasa (görsel ve "ne artar, ne azalır, ne değişmez" ile)**

> **4. Hacim-Madde Miktarı İlişkisi (Avogadro Yasası)**
>
> Sabit sıcaklık ve basınçta ideal bir gazın hacmi, mol sayısıyla doğru orantılıdır.
>
> [Yeşil not: bağıntı]
>
> Sıcaklık ve basınç sabit tutularak ideal pistonlu bir kaba **aynı gazdan** eklendiğinde:
>
> [Görsel: kap ve grafik]
>
> ⌬ Gazın toplam tanecik sayısı ve kütlesi artar.  
> ⌬ Gazın hacmi artar, basıncı değişmez.  
> ⌬ Taneciklerin ortalama kinetik enerjisi ve ortalama hızı değişmez.  
> ⌬ Birim hacimdeki tanecik sayısı ve gazın yoğunluğu değişmez.

**Hesaplı konuda maddeler**

> ⌬ Tepkime sonunda tepkenlerden bir miktar harcanmadan kalıyorsa **artanlı tepkime** gerçekleşmiştir.  
> ⌬ Artanlı tepkimelerde başlangıç mol sayıları, denklem katsayılarının belirttiği oranı sağlamaz.  
> ✓ Hesaplamalarda tamamen tükenen madde esas alınır.  
> ⌬ Harcanan ve oluşan miktarlar, tükenen maddenin miktarı ile denklemdeki mol oranlarından hesaplanır.  
> ⌬ Oluşabilecek ürün miktarını belirleyen ve tamamen tükenen tepkene **sınırlayıcı bileşen** denir.

**Hesaplı konuda işlem sırası (11-1 dizgisinden)**

> ⌬ Bağ enerjileri yardımıyla bir tepkimenin entalpi değişimi şu formülle hesaplanır:
>
> [Yeşil not: ΔH(tepkime) = ΣE(kırılan bağlar) − ΣE(oluşan bağlar)]
>
> ⌬ Bir tepkimenin entalpi değişimini bağ enerjilerinden hesaplarken şu sıra izlenir:
>
> 1. Tepkime denkleminin denkleştirilmiş olduğunu kontrol et.  
> 2. Tepken ve ürünlerin yapı formüllerini yaz.  
> 3. Kırılan ve oluşan bağların türünü ve sayısını belirle.  
> 4. Kırılan ve oluşan bağların enerji toplamlarını ayrı ayrı hesapla.  
> 5. Kırılan bağların enerji toplamından oluşan bağların enerji toplamını çıkar.  
> 6. Sonucu işareti ve birimiyle yaz.

**Karışan kavramların kapanışı (10-1 dizgisinden)**

> Kısaca:  
> Gözlem ve ölçüm → **makroskobik düzey**  
> Taneciklerin yeniden düzenlenmesi → **alt mikroskobik düzey**  
> Formül ve tepkime denklemi → **sembolik düzey**

**Küçük tabloyla öğretme**

> Bir molekülün içerdiği atomların sayıca oranı, bu atomların mol sayıları arasında da korunur.
>
> | Verilen madde miktarı | İçerdiği atom miktarı | Toplam atom miktarı |
> |---|---|---|
> | 1 mol Na atomu | 1 mol Na atomu | 1 mol atom |
> | 1 mol H₂ molekülü | 2 mol H atomu | 2 mol atom |
> | 1 mol H₂O molekülü | 2 mol H ve 1 mol O atomu | 3 mol atom |

**Boş tablo (uzunu geri geldi, kısası kabul edildi)**

> **s, p, d ve f orbital türlerine ait özellikleri tablodaki boşluklara yazınız.**
>
> | Özellik | s | p | d | f |
> |---|---|---|---|---|
> | Kaçıncı temel enerji seviyesinden itibaren bulunur? | | | | |
> | Bir temel enerji seviyesinde bu türden kaç orbital bulunur? | | | | |
> | Aynı seviyedeki bu orbitaller toplam en fazla kaç elektron alır? | | | | |

## 9. Geçerli kararlar

Zamanla değişen isteklerin son hâli:

| Konu | Geçerli olan | Eskisi |
|---|---|---|
| Bağlam sorusu | 2–3; altı soru yalnız istenince | 6 |
| Cümleli not | Ataşlı açık mavi, mavi tik; bağıntı notu yeşil | Yeşil kâğıt, balon |
| Açık uçlu soru | Yok; beş seçenekli, tablo ve eşleştirme var | Denendi |
| Kavram içinde ara başlık | Yok, düz madde | Vardı |
| Dosya | İstenmedikçe yalnız metin | Hep PDF ve Word |
| Gaz yasasında sayı | İşlemsiz yorum; program da hesap istemez | Sayısal tablo |
| Bilgi miktarı | Kısa; temel kavram eksik kalmaz | Hiçbir bilgi atlanmaz |

## 10. Konu sırası

Kitabın onaylı sırası. Konu kodu bölüm ve sıradır: Çözünme Süreci = 10-5-1. Parantezdeki sayı öğrenme çıktısıdır (9.1.1 = KİM.9.1.1).

| Bölüm | Konular |
|---|---|
| **9-1** Kimya Hayattır | 1 Günlük Hayatta Kimya (9.1.1) · 2 Kimyanın Alt Disiplinleri (9.1.1) · 3 Kimya Alanında Kariyer Olanakları (9.1.1) · 4 Kimyasal Maddelerin Güvenli Kullanımı (9.1.2) · 5 Temel Güvenlik Uyarı İşaretleri (9.1.2) · 6 Temel Laboratuvar Malzemeleri (9.1.2) |
| **9-2** Atomdan Periyodik Tabloya | 1 Atom Teorileri ve Atomun Yapısı (9.1.3) · 2 Atom Orbitalleri (9.1.4) · 3 Atomlarda Elektron Dağılımı (9.1.5) · 4 Periyodik Tabloda Yer Bulma (9.1.6) · 5 Bazı Gruplar ve Özellikleri (9.1.6) · 6 Atomdan İyona (9.1.7) · 7 Periyodik Özellikler (9.1.8) |
| **9-3** Etkileşimler | 1 Metalik Bağ (9.2.1) · 2 İyonik Bağ (9.2.2) · 3 Kovalent Bağ (9.2.3) · 4 Lewis Nokta Yapısı (9.2.4) · 5 Molekül Polarlığı ve Apolarlığı (9.2.5) · 6 Bileşiklerin Adlandırılması (9.2.6) |
| **9-4** Etkileşimden Maddeye | 1 Moleküller Arası Etkileşimler (9.2.7) · 2 Katılar ve Özellikleri (9.2.8) · 3 Buhar Basıncı (9.2.9) · 4 Kaynama Sıcaklığı (9.2.10) · 5 Viskozite (9.2.11) · 6 Adezyon ve Kohezyon Kuvvetleri (9.2.12) · 7 Yüzey Gerilimi (9.2.13) |
| **9-5** Nanoparçacıklar ve Ekolojik Sürdürülebilirlik | 1 Metal Nanoparçacıklar (9.3.1) · 2 Yeşil Kimyanın Atık Önleme İlkesi (9.3.1) · 3 Metal, Alaşım ve Metal Nanoparçacıkların Çevresel Etkileri (9.3.2) |
| **10-1** Kimyasal Tepkimeler | 1 Kimyasal Değişim (10.1.1) · 2 Kimyasal Tepkimeler (10.1.2) · 3 Tepkimelerin Oluşum Sürecini Modelleme (10.1.2) · 4 Çökelme Tepkimeleri (10.1.3) · 5 İndirgenme-Yükseltgenme Tepkimeleri (10.1.3) · 6 Asit-Baz Tepkimeleri (10.1.3) |
| **10-2** Mol Kavramı | 1 Mol Kavramı (10.1.4) · 2 Saf Maddelerin Ölçülebilir Özellikleri (10.1.5) · 3 Rutin Olmayan Mol Soruları (10.1.5) |
| **10-3** Kimyasal Tepkimeler ve Hesaplamalar | 1 Denkleştirme (10.1.6) · 2 Stokiyometrik Hesaplamalar (10.1.7) · 3 Sınırlayıcı Bileşen ve Artan Madde (10.1.7) · 4 Verim ve Yüzde Hesaplamaları (10.1.7) · 5 Saflık ve Karışım Problemleri (10.1.7) |
| **10-4** Gazlar | 1 Gazların Özellikleri ve Kinetik Moleküler Teori (10.1.8) · 2 Gazların Özelliklerini Etkileyen Nicelikler (10.1.8) · 3 Gaz Yasaları (10.1.9) · 4 İdeal Gaz Yasası (10.1.10) · 5 Graham Difüzyon ve Efüzyon Yasası (10.1.11) |
| **10-5** Çözeltiler | 1 Çözünme Süreci (10.2.1) · 2 Maddelerin Birbiri İçindeki Çözünebilirliği (10.2.2) · 3 Çözünme Olayının Sınıflandırılması (10.2.3) · 4 Çözünürlük (10.2.4) · 5 Çözünürlüğe Etki Eden Faktörler (10.2.5) · 6 Çözeltilerin Sınıflandırılması (10.2.6) · 7 Derişim Birimleri (10.2.7) · 8 Koligatif Özellikler (10.2.8) |
| **10-6** Yeşil Kimya, Çevresel ve Ekolojik Sürdürülebilirlik | 1 Makro ve Mikro Ölçekli Deneyler (10.3.1) · 2 Atmosferdeki Tepkimeler ve Küresel Sorunlar (10.3.2) |
| **11-1** Enerji | 1 Tepkimelerde Meydana Gelen Enerji Değişimi (11.1.1) · 2 Maddelerin Enerji Kaynağı Olma Potansiyeli (11.1.2) · 3 Bağ Enerjileriyle Tepkime Entalpisi (11.1.3) · 4 Standart Oluşum Entalpileriyle Tepkime Entalpisi (11.1.4) |
| **11-2** Kimyasal Tepkimelerde Hız | 1 Tepkimelerin Gerçekleşmesi İçin Gerekli Şartlar (11.1.5) · 2 Ortalama Tepkime Hızlarının Hesaplanması (11.1.6) · 3 Tepkime Hızına Etki Eden Faktörler (11.1.7) · 4 Hız Denklemi (11.1.8) |
| **11-3** Denge | 1 Tersinir Tepkimelerin Özellikleri (11.2.1) · 2 Fiziksel ve Kimyasal Değişimlerde Denge (11.2.2) · 3 Denge Sabiti İfadesinin Yazılması (11.2.3) · 4 Tepkime Oranı (11.2.4) · 5 Dengeyi Etkileyen Faktörler (11.2.5) |
| **11-4** Asit ve Baz Çözeltilerinde Denge | 1 Suyun Otoiyonizasyonu (11.2.6) · 2 Asit-Baz Teorilerinin Karşılaştırılması (11.2.7) · 3 Asitlerin ve Bazların Kuvveti (11.2.8) · 4 pH Hesaplamaları (11.2.9) · 5 Nötralleşme Tepkimeleri (11.2.10) · 6 Kuvvetli Asit-Kuvvetli Baz Titrasyonları (11.2.11) · 7 Asidik ve Bazik Ürünlerin Seçimi (11.2.12) |
| **11-5** Çözünürlük Dengesi | 1 Molar Çözünürlük ve Çözünürlük Çarpımı (11.2.13) · 2 Çözünürlüğe Etki Eden Faktörler (11.2.14) |
| **11-6** Nanoteknoloji ve Sürdürülebilirlik | 1 Yeşil Hidrojen Enerjisi (11.3.1) · 2 Nanoteknolojik Ürünlerin Faydaları ve Zararları (11.3.2) · 3 Mikroplastik ve Nanoplastikler (11.3.3) |

Konunun içindeki sıra MEB kitabının sırasıdır; sonraki anlatımda gereken kavram başa alınır.

## 11. Kontrol listesi

- [ ] İstenen parçadan başka hiçbir şey yok: önsöz, rapor, kaynak notu, soru, dosya (UYGULA ve BAĞLAM KUR öğretmen sürümündeki KE etiketi hariç)
- [ ] Her madde tek cümle; metin bir kez daha kısaltıldı (KM5)
- [ ] Bilgi doğrudan söylendi; çekince ve buldurma yok (KM4)
- [ ] Soruda, bağlamda ve görselde geçen her kavram daha önce öğretildi; tanım tekrarı yok (KM3)
- [ ] Programın yasakladığı hesap ve kavram yok; MEB sayfasının soruları bu metinle çözülüyor (KM1, KM2)
- [ ] Verilen metnin sırası ve bilgisi korundu, cümlesi yenilendi (KM6)
- [ ] Değerler, denklemler ve cevaplar yeniden denetlendi (KM10)
- [ ] Beş seçenek, tek doğru cevap, yalnız harf (yer darsa seçeneksiz öncüllü)
- [ ] Görsel tarifi tek sütun, başlıksız; formüller Unicode

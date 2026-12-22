SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V=("?","✓"); X=("?","✗")
def eksen():
    s = '<svg viewBox="0 0 560 176" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">' + "".join(f'<path d="M60 {140-i*11}H540"/>' for i in range(1, 11)) + '</g><path d="M60 22V140H544" fill="none" stroke="#333" stroke-width="2"/><g font-size="12" text-anchor="end">'
    s += "".join(f'<text x="54" y="{144-i*22}">{i*20}</text>' for i in range(6)) + '</g><g font-size="12.5" text-anchor="middle">'
    s += "".join(f'<text x="{120+i*90}" y="156">{a}</text>' for i, a in enumerate(["Önlemsiz", "A", "B", "C", "D"])) + '<rect x="98" y="30" width="44" height="110" fill="#b9a27a" stroke="#6e5a34"/><text x="300" y="172">Uygulama</text></g><text x="20" y="14" font-size="12.5">Havadaki toz (birim)</text></svg>'
    return s
E = dict(
 kod="FB.7.3.7", sinif=7, tur="Karar ve ürün etkinliği (konu sonu)", baslik="Marangozhanenin Havasını Ne Temizler?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Solunum sisteminin sağlığı ile ilgili araştırma yapabilme ve farkındalık oluşturabilme",
 amac="Bir atölyede solunum sağlığını koruyacak önlemi kanıtlarla seçmek ve çalışanlar için farkındalık levhası hazırlamak.",
 istem={"FB.7.3.7_E5_G1": "Interior of a small furniture carpentry workshop, wide view. On the left a carpenter about fifty saws a plank at a table saw, a cloud of fine sawdust rising around his uncovered face. In the centre a teenage apprentice sweeps the floor with a dry broom, making a second dust cloud. On the right, on a workbench, an ashtray with one smoking cigarette. All three windows in the back wall are tightly closed and their panes are dusty. A woman customer at the door on the far right covers her nose with her hand. Landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.3.7_E5_G1", en=70, metin="<p>Kenan Usta’nın mobilya atölyesinde günün sonunda her yer ince tozla kaplanıyor. Çırağı Emre sık sık hapşırıyor, siparişini almaya gelen müşteriler kapıda bekliyor.</p><p>Usta bir önlem almak istiyor. Dört seçenek var, siz onun danışmanlarısınız.</p>"),
  dict(t="gorev", no=1, tur="Gözle ve düzelt", k="Görselde solunum sağlığını olumsuz etkileyen üç durum bulunuz. Her biri için para harcamadan yapılabilecek bir değişiklik yazınız.",
       tablo=dict(yuk=11, bas=["Gördüğüm durum", "Önerdiğim değişiklik"], satir=[
        [("?", "Çırak yeri kuru süpürüyor, toz kalkıyor."), ("?", "Yer önce hafifçe ıslatılır ya da nemli bezle silinir.")],
        [("?", "İçeride sigara yanıyor, dumanını herkes soluyor."), ("?", "İçeride sigara içilmez, kül tablası kaldırılır.")],
        [("?", "Bütün pencereler kapalı."), ("?", "Pencereler gün içinde düzenli açılıp atölye havalandırılır.")]])),
  dict(t="kart", k=2, m=[
   ("Kart A · Vantilatör", [("Nasıl", "Tavana büyük bir vantilatör takılır."), ("Havadaki toz", "100 birimden 90’a iner; toz atölyenin her yanına dağılır."), ("Kimi korur", "Kimseyi tam korumaz, yalnız serinletir."), ("Maliyet", "2 000 TL")]),
   ("Kart B · Toz maskesi", [("Nasıl", "Usta ve çırak çalışırken maske takar."), ("Havadaki toz", "100 birimde kalır; maskeden geçen azalır."), ("Kimi korur", "Yalnız doğru takan kişiyi."), ("Maliyet", "1 000 TL")]),
   ("Kart C · Testereye emici hortum", [("Nasıl", "Toz, testerenin yanında oluşur oluşmaz emilip torbaya alınır."), ("Havadaki toz", "100 birimden 25’e iner."), ("Kimi korur", "Atölyedeki herkesi."), ("Maliyet", "18 000 TL")]),
   ("Kart D · Camlı kesim kabini", [("Nasıl", "Kesim işi ayrı, kapalı ve emişli bir kabinde yapılır."), ("Havadaki toz", "100 birimden 5’e iner."), ("Kimi korur", "Atölyedeki herkesi."), ("Maliyet", "150 000 TL")])]),
  dict(t="gorev", no=2, tur="Grafiğe dök", k="Kartlardaki toz miktarlarını sütunlarla gösteriniz.", kutu=50, kutu_gizle=1, zemin=eksen(),
       cev="Sütunlar: A 90, B 100, C 25, D 5. (B’de maskenin arkasındaki değil, havadaki toz gösterilir.)"),
 ],[
  dict(t="gorev", no=3, tur="Ölçütlerle sına", k="Ölçütü karşılayan karta ✓, karşılamayana ✗ koyunuz.",
       tablo=dict(yuk=6.6, gen=["", "19mm", "19mm", "19mm", "19mm"], bas=["Kenan Usta’nın ölçütü", "A", "B", "C", "D"], satir=[
        ["Havadaki toz yarıdan aza inmeli", X, X, V, V], ["Müşteri de korunmalı", X, X, V, V], ["Maliyet 20 000 TL’yi aşmamalı", V, V, V, X]])),
  dict(t="gorev", no=4, tur="Kararını savun", k="Üç ölçütü de karşılayan kartı seçiniz. Ustanın “D tozu daha çok azaltıyor, neden o değil?” sorusunu da yanıtlayınız.",
       tablo=dict(yuk=10, gen=["46mm", ""], bas=["Bölüm", "Grubumuzun yanıtı"], satir=[
        ["<b>İddiamız ve kanıtımız</b>", ("?", "C kartı. Tozu 100’den 25’e indirir, herkesi korur, 18 000 TL’dir.")],
        ["<b>Gerekçemiz</b>", ("?", "Toz havaya karışmadan, oluştuğu yerde alınırsa kimse solumaz. A dağıtır, B yalnız takanı korur.")],
        ["<b>Ustaya yanıtımız</b>", ("?", "D tozu en çok azaltır ama 150 000 TL ile bütçeyi çok aşar.")]])),
  dict(t="iki", b=[
  dict(t="gorev", no=5, tur="Araştır ve doğrula", k="“100’den 25’e iner” bilgisini satıcı vermiş. Doğrulamak için kime, hangi soruyu sorarsınız?", satir=3,
       cev="Örnek: Bir iş güvenliği uzmanına sorarım: “Emici hortum takılan atölyelerde havadaki toz ölçümleri nasıl değişti?” Üniversite ya da bakanlık yayını da olur. Satıcının başka bir ilanı bağımsız kaynak değildir."),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Hangi yeni bilgi sizi başka bir karta yöneltirdi?", satir=3,
       cev="Örnek: Bütçenin 150 000 TL’nin üstüne çıkması (D); emici hortumun bu testereye uymadığının öğrenilmesi."),
  ]),
  dict(t="gorev", no=7, tur="Farkındalık levhası tasarla", k="Atölye duvarına asılacak bir levha çiziniz. Levhada bir solunum yapısı, bir sağlıklı davranış ve sigarayı bırakmak isteyen ustaya başvuracağı bir yer bulunsun.<br><span style='font-weight:400'><b>Bilgi:</b> Yeşilay Danışmanlık Merkezi 115 · Sağlık Bakanlığı Sigara Bırakma Danışma Hattı ALO 171. İkisi de ücretsizdir.</span>", kutu=48, kutu_gizle=1,
       cev="Örnek: Ortada iki akciğer; altında “Tozu süpürme, sil. Akciğerlerin temiz kalsın.” Köşede “Bırakmak istersen yalnız değilsin: 115”. Bilgi doğru, dil yol gösterici olmalı; korkutma, suçlama ve hastalık resmi bulunmamalı."),
  dict(t="rubrik", m=[["Gözlem ve grafik", "1 durum ya da sütun doğru", "Bir kısmı doğru", "Üç durum ve dört sütun doğru"], ["Karar ve gerekçe", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Gerekçe üç ölçüte dayanıyor"], ["Doğrulama", "Kaynak yok", "Kaynak var, soru belirsiz", "Bağımsız kaynak ve açık soru"], ["Levha", "Bir öğe var", "İki öğe var", "Üç öğe var, bilgi doğru, dil yapıcı"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["6 dk: Metin, görsel ve 1. görev.", "10 dk: Her üye bir kartı anlatır, grafik çizilir.", "13 dk: 3–6. görev.", "11 dk: Levha tasarlanır, duvara asılıp gezilir."]),
  ("Kararın anahtarı", "Üç ölçüt birlikte alındığında yalnız C kalır. D “en az toz” ile, B “en ucuz” olmasıyla çeker; D bütçede, B öteki iki ölçütte elenir."),
  ("Kabul edilen farklı yanıtlar", ["1. görev: Ustanın tozun içinde maskesiz çalışması da yazılabilir; önerisi “tozdan uzak durmak, işi açık havada yapmak” olabilir.", "Grafikte sütunların yaklaşık yükseklikte olması yeterlidir."]),
  ("Dikkat", "Ailesinde sigara içen öğrenci olabilir; kişiler değil, davranış konuşulur. Levhada hastalık adlarına ve korkutucu görsele yer verilmez."),
  ("Olası yanılgılar ve sorulacak soru", ["“Hava hareket ederse toz yok olur.” Sorunuz: Vantilatör çalışınca toz nereye gidiyor?", "“Burnumuz bütün tozu tutar.” Sorunuz: Öyleyse en ince toz neden akciğerlere kadar ulaşıyor?", "“Sigaranın dumanı yalnız içene zarar verir.” Sorunuz: Görselde bu havayı kimler soluyor?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "3. görevde önce toz için sınır çizgisini (50 birim) grafiğe çizdiriniz."),
  ("Zenginleştirme", "Çevrelerindeki tozlu bir işi (halı yıkama, değirmen, berber) seçip çalışana iki soruluk kısa bir görüşme yapsınlar."),
  ("Dayanak", "Program FB.7.3.7. Atölye, toz değerleri ve fiyatlar kurgudur. Tozu kaynağında emmenin öncelikli, kuru süpürmenin sakıncalı, maskenin ise tek başına yetersiz olduğu iş sağlığı kurumlarının ortak önerisidir."),
 ])

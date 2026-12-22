DUZ = '''<svg viewBox="0 0 640 176" width="158mm"><g font-size="13"><rect x="60" y="8" width="34" height="156" fill="#fff" stroke="#555" stroke-width="1.6"/>''' + "".join(f'<path d="M60 {164-i*35}h34" stroke="#c01f1f" stroke-width="2"/><text x="54" y="{(168.5 if i else 160)-i*35}" text-anchor="end">{i*10}</text>' for i in range(5)) + '''<text x="100" y="20">Kâğıt şerit (cm)</text>
<path d="M20 164H620" stroke="#7a5a30" stroke-width="3"/><path d="M290 8v16" stroke="#444" stroke-width="2"/><rect x="280" y="24" width="20" height="46" rx="5" fill="#cfe8f7" stroke="#3b7ea6" stroke-width="2"/><path d="M290 30v32M285 38h10M285 46h10M285 54h10" stroke="#3b7ea6"/><path d="M290 70v12" stroke="#444" stroke-width="2"/><path d="M268 104q22-42 44 0" fill="none" stroke="#7a5320" stroke-width="3"/><path d="M262 100h56l-7 28h-42z" fill="#e9c48c" stroke="#7a5320" stroke-width="2"/><path d="M94 129H262" stroke="#c01f1f" stroke-dasharray="4 4"/>
<text x="308" y="50">Dinamometre</text><text x="326" y="118">Torbanın altını çizgiye getiriniz</text><path d="M236 156V136m-6 8l6-9 6 9" fill="none" stroke="#c01f1f" stroke-width="2.4"/><text x="326" y="150" fill="#c01f1f">Yavaşça ve dümdüz yukarı</text>
<circle cx="560" cy="36" r="9" fill="#e8761c" stroke="#8a3f05" stroke-width="1.5"/><circle cx="557" cy="36" r="1.6" fill="#fff"/><circle cx="563" cy="36" r="1.6" fill="#fff"/><text x="560" y="62" text-anchor="middle">1 düğme = 1 paket</text><text x="560" y="78" text-anchor="middle">10 cm yükseldi</text></g></svg>'''
def eksen():
    s = '<svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid meet"><g stroke="#d6d6d6">'
    for i in range(1, 9): s += f'<path d="M60 {158-i*16}H350"/>'
    for i in range(1, 5): s += f'<path d="M{60+i*66} 24V158"/>'
    s += '</g><path d="M60 18V158H356" fill="none" stroke="#333" stroke-width="2"/><g font-size="11"><text x="60" y="12" text-anchor="middle">Düğme sayısı</text>'
    for i in range(0, 5): s += f'<text x="{60+i*66}" y="172" text-anchor="middle">{i*10}</text>'
    for i in range(1, 5): s += f'<text x="53" y="{162-i*32}" text-anchor="end">{i*2}</text>'
    return s + '<text x="205" y="187" text-anchor="middle">Yükseklik (cm)</text></g></svg>'
YOL = '<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M200 0V100" stroke="#bbb" vector-effect="non-scaling-stroke"/></svg><div style="position:absolute;top:1mm;left:2mm;color:#0b5e44;font-weight:700;font-size:9.4pt">1. yol</div><div style="position:absolute;top:1mm;left:51.5%;color:#0b5e44;font-weight:700;font-size:9.4pt">2. yol</div>'
E = dict(
 kod="FB.7.2.1", sinif=7, tur="Deney", baslik="Dördüncü Kata Çıkan Sepet", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Fiziksel anlamda yapılan işin bağlı olduğu faktörlere ilişkin bilimsel çıkarım yapabilme",
 amac="Fiziksel anlamda yapılan işin nelere bağlı olduğunu ölçerek bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.7.2.1_E4_G1", en=84, metin="<p>Eski bir sokakta komşular bakkal alışverişini pencereden sarkıttıkları sepetle yapıyor. Sabiha Teyze dördüncü katta, Cemil Amca ikinci katta oturuyor. Üçüncü kattaki Elif ise sepetini havada tutmuş, telefonla konuşuyor.</p><p>Cemil Amca, “Ben daha aşağıdayım ama sepetim iki kat ağır. Hangimiz daha çok iş yapıyoruz?” diye soruyor. Yanıtı bir torba ve dinamometreyle arayacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Torbayı ayaklarınızın üstünde değil, yana doğru tutunuz.", "Poşetleri torbaya koymadan önce su sızdırmadığını denetleyiniz.", "Yere dökülen suyu hemen siliniz.", "Dinamometreyi üst sınırından fazla çekmeyiniz."]),
   dict(t="mal", m=["100 mL su konmuş 4 kilitli küçük poşet (paket)", "1 hafif ip saplı torba, 1 dinamometre (5 N)", "10 cm aralıkla çizgili 40 cm’lik kâğıt şerit, bant", "10 düğme ya da boncuk, cetvel"])]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="“Paket sayısı artarsa yapılan iş …” ve “Yükseklik artarsa yapılan iş …” cümlelerini tahmininizle tamamlayınız.", satir=3,
       cev="Paket sayısı artarsa yapılan iş artar. Yükseklik artarsa yapılan iş artar. (Farklı tahminler de deneyle sınanacağı için kabul edilir.)"),
  dict(t="uyaran", metin=f'<p><b>İşi nasıl sayacağız?</b> Bir paket yaklaşık 1 N ağırlığındadır. Her paketin çıktığı her 10 cm için bir düğme koyacağız. Örneğin 3 paket birlikte 10 cm yükselirse 3 düğme eder. Fiziksel işin birimi <b>joule</b>’dür; 10 düğme 1 joule (1 J) eder.</p><div class="cz">{DUZ}</div>'),
  dict(t="bas", m=["Kâğıt şeridi, 0 çizgisi yere gelecek biçimde duvara bantlayınız.", "Torbayı dinamometreye asınız. Torba dururken dinamometreyi okuyunuz.", "<b>1. deney:</b> Torbayı sırasıyla 1, 2, 3 ve 4 paketle 20 cm yukarı kaldırınız.", "<b>2. deney:</b> Torbaya 2 paket koyup sırasıyla 10, 20, 30 ve 40 cm yukarı kaldırınız.", "Her kaldırıştan sonra düğmeleri sayıp tabloya geçiriniz.", "<b>3. deney:</b> 2 paketli torbayı 20 cm yükseklikte 10 saniye kıpırdatmadan tutunuz. Sonra aynı yükseklikte 1 metre yürüyünüz."]),
 ],[
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="İlk iki deneyin değişkenlerini basamaklara bakarak yazınız.",
       tablo=dict(yuk=9, gen=["26mm", "", "", ""], bas=["", "Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[
        ["<b>1. deney</b>", ("?", "Paket sayısı (uygulanan kuvvet)"), ("?", "Düğme sayısı (yapılan iş)"), ("?", "Yükseklik")],
        ["<b>2. deney</b>", ("?", "Yükseklik (yer değiştirme)"), ("?", "Düğme sayısı (yapılan iş)"), ("?", "Paket sayısı (kuvvet)")]])),
  dict(t="gorev", no=3, tur="Ölç ve kaydet", k="İki deneyin sonuçlarını tabloya yazınız. Dinamometreyi en yakın tam sayıya yuvarlayabilirsiniz.",
       tablo=dict(yuk=8, bas=["1. deney (20 cm)", "1 paket", "2 paket", "3 paket", "4 paket", "2. deney (2 paket)", "10 cm", "20 cm", "30 cm", "40 cm"], satir=[
        ["Kuvvet (N)", ("?", "1"), ("?", "2"), ("?", "3"), ("?", "4"), "Kuvvet (N)", ("?", "2"), ("?", "2"), ("?", "2"), ("?", "2")],
        ["Düğme sayısı", ("?", "2"), ("?", "4"), ("?", "6"), ("?", "8"), "Düğme sayısı", ("?", "2"), ("?", "4"), ("?", "6"), ("?", "8")]])),
  dict(t="gorev", no=4, tur="Grafiğe dök", k="2. deneyin sonuçlarını grafikte noktalarla gösterip noktaları birleştiriniz.", kutu=50, zemin=eksen(),
       cev="Noktalar (10, 2), (20, 4), (30, 6), (40, 8) düz bir çizgi oluşturur; çizgi sıfırdan başlayarak yükselir."),
  dict(t="gorev", no=5, tur="Kuvvet ve yönü karşılaştır", k="3. deneyi yaparken gözlediklerinizi yazınız. Düğme gerekmiyorsa 0 yazınız.",
       tablo=dict(yuk=11, gen=["44mm", "", "", "", "20mm"], bas=["Durum", "Torbaya uygulanan kuvvetin yönü", "Torbanın hareket yönü", "Kuvvet yönünde yükseldi mi?", "Düğme"], satir=[
        [("o", "20 cm yukarı kaldırma"), ("o", "Yukarı"), ("o", "Yukarı"), ("o", "Evet"), ("o", "4")],
        ["10 saniye tutma", ("?", "Yukarı"), ("?", "Hareket yok"), ("?", "Hayır"), ("?", "0")],
        ["Aynı yükseklikte 1 m yürüme", ("?", "Yukarı"), ("?", "Yatay"), ("?", "Hayır"), ("?", "0")]])),
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="Üç deneyin sonuçlarını kullanarak yapılan işin bağlı olduğu iki etkeni ve iş yapılmayan durumları açıklayınız.", satir=4,
       cev="İş, uygulanan kuvvete ve kuvvet doğrultusundaki yer değiştirmeye bağlıdır; ikisinden biri artınca iş artar (1 pakette 2, 4 pakette 8 düğme; 10 cm’de 2, 40 cm’de 8 düğme). Cisim yer değiştirmezse ya da kuvvete dik yönde ilerlerse o kuvvet fiziksel anlamda iş yapmaz."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grup 2 paketi hızla çekerken dinamometrede 4 N okumuş. Bu değerin beklenenden büyük çıkmasının nedenini ve ölçümün nasıl düzeltileceğini yazınız.", satir=3,
       cev="Torba hızla çekilince hızlanır ve o anda ağırlığından büyük bir kuvvet gerekir. Dinamometre torba dururken ya da yavaş, sabit hızla yükselirken okunmalıdır."),
  dict(t="gorev", no=8, tur="Komşuları karşılaştır", k="Sepetlere yapılan işi hesaplamadan önce kimin en az iş yaptığını tahmin ediniz. Sonra tabloyu doldurarak denetleyiniz.<br><span style='font-weight:400'>1 N’luk kuvvet, cismi kendi yönünde 1 m ilerletirse 1 J iş yapar.</span>",
       tablo=dict(yuk=10, gen=["40mm", "32mm", "", "32mm"], bas=["Komşu", "Uygulanan kuvvet", "Sepetin şu anki hareketi", "Yapılan iş (J)"], satir=[
        ["Sabiha Teyze, 4. kat", "10 N", "Yerden 12 m yukarı çekiyor", ("?", "120")],
        ["Cemil Amca, 2. kat", "20 N", "Yerden 6 m yukarı çekiyor", ("?", "120")],
        ["Elif, 3. kat", "10 N", "9 m yükseklikte kıpırdatmadan tutuyor", ("?", "0")]])),
  dict(t="gorev", no=9, tur="Günlük hayata aktar", k="Sabiha Teyze’nin sepetine tek seferde yapılan işi yarıya indirecek iki farklı yol çiziniz. Çizimin altına gerekçenizi yazınız.", kutu=56, zemin=YOL,
       cev="Örnek: Sepete yarı ağırlıkta yük koymak (kuvvet yarıya iner). Sepeti ikinci katta bir komşuya bırakıp oradan almak (yer değiştirme yarıya iner). Yavaş ya da hızlı çekmek bu işi yarıya indirmez."),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotezler ve bütün değişkenler doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Tablo tam, grafik hatalı", "Tablo ve grafik doğru"], ["Sonuç", "Ölçüme dayanmıyor", "Bir etkeni açıklıyor", "İki etkeni ve iş yapılmayan durumu açıklıyor"], ["Aktarma", "Öneri yok", "Tek öneri var", "Kuvvet ve yer değiştirme için birer öneri var"]]),
 ]],
 istem={"FB.7.2.1_E4_G1": "One wide view of an old narrow city street with one tall four-storey stone apartment building seen straight from the front, the four rows of windows clearly visible, a small grocery shop with fruit crates on the ground floor. Exactly three people lean out of open windows, each holding a rope with a wicker basket. On the FOURTH (top) floor, left side: an old woman with a headscarf pulls up a small basket with one loaf of bread; the basket is halfway up the wall. On the SECOND floor, right side: an older man with a grey moustache pulls up a clearly bigger, heavily loaded basket full of melons and bottles; the basket is just above the street. On the THIRD floor, centre: a young woman talks on a mobile phone and with her other hand holds her rope still; her basket hangs motionless in the air just below her window. The grocer in an apron stands at the shop door looking up. All ropes hang vertically and do not cross. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
 ogretmen=[
  ("Hazırlık (10 dk)", ["5 grup için 20 kilitli poşet, 2 litre su, 5 torba, 5 dinamometre, 50 düğme gerekir. Poşetin havasını alıp ağzını bantlayınız.", "Torba hafif olmalıdır; ağırlığı okunuyorsa dinamometreyi boş torbayla sıfırlayınız.", "Şeritleri önceden çizmek süreyi kısaltır."]),
  ("Süre", "5 dk metin ve hipotez, 15 dk ölçüm, 5 dk grafik, 15 dk sonuç ve aktarma."),
  ("Düğme neyi gösterir?", "Bir düğme 1 N × 0,1 m = 0,1 J’dür. Öğrenci işi önce sayarak görür; kuvvet ile yer değiştirmenin çarpımına 8. görevde ulaşır."),
  ("Beklenen sonuç", "Kırmızı sayılar beklenen ölçümdür. Dinamometrede 0,1–0,2 N sapma olağandır; tam sayıya yuvarlanır."),
  ("Malzeme yoksa", "Dinamometre yerine kırmızı sayıları tahtaya yazınız ya da paket başına 1 N alınız. Paketi aynı boyda dört kitap da temsil edebilir; bu durumda düğme sayısı yine geçerlidir."),
  ("Kabul edilen farklı yanıtlar", ["9. görevde “Yükü iki seferde çekmek” yanıtı, her seferin işini yarıya indirir; toplam işin değişmediği belirtilmelidir.", "5. görevde “hareket yok” yerine “0” ya da çizgi olabilir."]),
  ("Hata kaynakları", ["Torbayı hızlandırarak çekmek", "Dinamometreyi eğik tutmak", "Torbanın altını çizgiyle hizalamamak", "Paketi değil torbayı saymak"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Yorulduysam iş yapmışımdır.” Sorunuz: 10 saniye tutarken torba kaç santimetre yükseldi? Günlük dildeki iş ile fiziksel anlamdaki işin farkını burada konuşunuz.", "“Yüksekte olan her zaman daha çok iş yapar.” Sorunuz: Cemil Amca’nın sepeti neden aynı işi gerektirdi?", "“Torbayı yürüterek taşırken yukarı doğru uyguladığım kuvvet iş yapar.” Sorunuz: Torba yukarı mı gitti, yana mı?"]),
  ("Atık ve temizlik", "Poşetler kurutulup yeniden kullanılır, su bitkilere verilir."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Düğmeleri sayarken paketleri dikey, 10 cm’lik basamakları yatay dizip dikdörtgen oluşturtunuz; toplam gözle görülür."),
  ("Zenginleştirme", "12 düğme eden üç farklı kaldırış planlasınlar (ör. 3 paket 40 cm, 4 paket 30 cm)."),
  ("Dayanak", "Program FB.7.2.1. Komşular, kat yükseklikleri ve sepet ağırlıkları kurgudur; ip ile sepetin sürtünmesi ve ipin ağırlığı göz önüne alınmamıştır."),
 ])

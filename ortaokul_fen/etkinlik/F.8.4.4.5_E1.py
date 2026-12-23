def b(x, ad, kabuk): return f'<path d="M{x} 14h96l-9 92h-78z" fill="#fff" stroke="#444" stroke-width="2.2"/><path d="M{x+2.6} 38h90.8l-6.6 66.6h-77.6z" fill="#f4ecd0"/>' + (f'<path d="M{x+30} 100q5-22 20-20 15 0 17 20-9-7-18 0-9-6-19 0z" fill="#e8c9a0" stroke="#8a6230" stroke-width="1.6"/>' if kabuk else "") + f'<text x="{x+48}" y="124" font-size="13" text-anchor="middle">{ad}</text>'
BARDAK = '<svg viewBox="0 0 560 130" width="146mm">' + b(20, "Başlangıç", 1) + b(232, "10 dakika sonra", 0) + b(444, "Yarın", 0) + '<path d="M140 62h66m-10-7l10 7-10 7M352 62h66m-10-7l10 7-10 7" fill="none" stroke="#c01f1f" stroke-width="2.6"/></svg>'
E = dict(
 kod="F.8.4.4.5", sinif=8, tur="Keşif (konudan önce)", baslik="Kleopatra’nın İncisi Nereye Gitti?", bicim="İkili çalışma", sure="10 dakika",
 kazanim="Asit ve bazların çeşitli maddeler üzerindeki etkilerini gözlemler.",
 amac="Günlük sıvıların farklı maddelerde neyi değiştirdiğini gözlemlemek, nedeniyle ilgili bir tahmin ortaya koymak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.4.5_E1_G1", en=84, metin="<p>Romalı yazar Plinius’un anlattığına göre Mısır kraliçesi Kleopatra, bir şölende dünyanın en pahalı yemeğini hazırlatacağına dair iddiaya girer. Küpesindeki iri inciyi çıkarıp sirke dolu bir kaba bırakır.</p><p>Araştırmacılar yüzyıllar sonra gerçek bir inciyi sirkeye koyup beklemiştir. Resimde ilk gün ve ertesi gün görülüyor.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="İki kabı karşılaştırınız. Değişen ve değişmeyen birer özellik yazınız.", satir=2,
       cev="Değişen: İnci ilk gün kabın dibindeydi, ertesi gün yok. Değişmeyen: Kap, sıvının rengi ve yaklaşık yüksekliği."),
  dict(t="gorev", no=2, tur="Tahmin et, sonra dene", k="Önce ilk iki sütunu doldurunuz. Sonra her satırı deneyip iki dakika boyunca gördüğünüzü yazınız.",
       tablo=dict(yuk=11, gen=["42mm","27mm","37mm","45mm",""], bas=["Deneme", "Tahminim", "Gerekçem", "Denedim, gördüğüm", "Konu sonunda: Düzeltmem"], satir=[
        ["Yumurta kabuğu + sirke", ("?", "Serbest"), ("?", "Serbest"), ("?", "Kabuğun üstünde kabarcıklar çıkar."), ("?", "Konu bitince")],
        ["Yumurta kabuğu + su", ("?", ""), ("?", ""), ("?", "Belirgin bir değişme olmaz."), ("?", "")],
        ["Cam boncuk + sirke", ("?", ""), ("?", ""), ("?", "Belirgin bir değişme olmaz."), ("?", "")],
        ["Kapaklı şişede zeytinyağı + sabunlu su, çalkala", ("?", ""), ("?", ""), ("?", "Yağ dağılır, sıvı süt gibi bulanır."), ("?", "")]])),
  dict(t="gorev", no=3, tur="Düşünceni çiz", k="Yumurta kabuğu sirkede bırakılırsa ne olur? Kabuğun iki farklı zamandaki hâlini tahmin edip çiziniz.", ciz=BARDAK,
       cev="Bu aşamada her gerekçeli çizim kabul edilir. Beklenen: 10 dakika sonra kabuğun çevresinde kabarcıklar. Ertesi gün kabuk incelmiş, küçülmüş ya da kaybolmuş; geriye ince bir zar kalmış."),
  dict(t="gorev", no=4, tur="Bağ kur", k="Evde bir sıvının bir eşyayı aşındırdığı, lekelediği ya da temizlediği bir anı yazınız.", satir=2,
       cev="Örnek: Limon damlayan mermerin matlaşması, sirkeyle çaydanlıktaki kirecin çıkması, sabunun yağlı eli temizlemesi."),
 ]],
 ogretmen=[
  ("Dersteki yeri", "Asit ve bazların maddelere etkisi işlenmeden hemen önce yapılır, puanlanmaz. Öğrencinin kâğıdında “asit, baz, tepkime” sözcükleri bilerek geçmez; tahminler görülmeden siz de kullanmayınız."),
  ("Hazırlık", ["Her ikiliye: yıkanıp kurutulmuş, içindeki zarı olabildiğince ayrılmış yumurta kabuğu parçaları, bir cam boncuk, üç küçük saydam bardak, 60 mL beyaz sirke, su.", "Kapaklı küçük şişede 30 mL kalıp sabunlu su ve bir çay kaşığı zeytinyağı.", "Sirke göze ve kesiklere değmesin; hiçbir sıvı tadılmaz. Çalkalarken kapak sıkıca kapalı olsun. Eller sonunda yıkanır."]),
  ("Beklenen açıklama", "İnci, yumurta kabuğu, mermer ve kireç aynı maddeyi, kalsiyum karbonatı içerir. Asit özelliğindeki sirke bu maddeyle tepkimeye girip karbondioksit çıkarır; katı yavaş yavaş biter. Cam, sirkeden belirgin biçimde etkilenmez. Baz özelliğindeki sabunlu su ise yağı küçük damlacıklara ayırıp suya dağıtır."),
  ("Olası yanılgılar ve sorulacak soru", ["“İnci sirkede şeker gibi çözünmüştür.” Sorunuz: Şeker suda çözünürken kabarcık çıkar mı?", "“Her sıvı kabuğu eritir.” Sorunuz: Sudaki kabukta kabarcık gördün mü?", "“Sirke her maddeyi eritir.” Sorunuz: Cam boncuğa ne oldu, sirke neden cam şişede satılıyor?"]),
  ("Geri dönüş", "Asitlerin kalsiyum karbonata ve metallere, bazların yağlara etkisi işlendikten sonra 2. görevin son sütunu doldurulur. Bir bardak ertesi güne bırakılır; 3. görevdeki çizim gerçeğiyle karşılaştırılıp farklı renkle düzeltilir."),
  ("Kabul edilen farklı yanıtlar", "“Değişmez” tahmini de gerekçesi varsa kabul edilir. Kabuk parçasının kabarcıklarla yükselip alçalması da doğru bir gözlemdir."),
  ("Destek", "Tahmin yazmakta zorlanan öğrenciye üç seçenek söyleyiniz: aynı kalır, kabarcık çıkar, dağılır. Gerekçesini sözlü alınız."),
  ("Zenginleştirme", "Kabuğu ufalayarak ve bütün bırakarak iki bardakta denesinler; kabarcıkların hangisinde daha çok olduğunu karşılaştırsınlar."),
  ("Dayanak", "Program F.8.4.4.5. İnci öyküsü Plinius’un aktardığı bir anlatıdır, gerçekliği kesin değildir. Klasik çağ araştırmacısı Prudence Jones, sirke derişimindeki (%5) asetik asidin bir inciyi yaklaşık 24–36 saatte bitirdiğini bildirmiştir; anlatıdaki gibi birkaç dakikada olması beklenmez."),
 ])
E["istem"] = {"F.8.4.4.5_E1_G1": "One wide picture with two scenes side by side on the same marble-free wooden table, separated by a thin vertical line. LEFT scene: a clear glass goblet filled two thirds with pale golden transparent liquid, one large round white pearl lying at the bottom with a few tiny bubbles on its surface; a golden earring without its pearl lies beside the goblet; bright daylight in the window behind. RIGHT scene: exactly the same goblet with the same liquid level, no pearl inside, no bubbles, the same golden earring beside it; the window behind shows morning sun at a different position. Ancient Egyptian style columns blurred in the background. No people. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}

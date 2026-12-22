def para(x, y, h, k): 
    r = "#3a3a3a" if h == "S" else "#a86a3a"
    return f'<circle cx="{x}" cy="{y}" r="{k}" fill="#e9e3d0" stroke="#8a7a55" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{k-8}" fill="{r}"/><text x="{x}" y="{y+7}" font-size="20" font-weight="700" fill="#fff" text-anchor="middle">{h}</text>'
KUR = '<svg viewBox="0 0 700 128" width="172mm"><g font-size="12.5" text-anchor="middle">' + para(50,48,"S",27)+para(108,48,"s",27) + '<text x="79" y="92">Anne parası: ön S, arka s</text>' + para(50+190,48,"S",27)+para(298,48,"s",27) + '<text x="269" y="92">Baba parası: ön S, arka s</text><text x="174" y="118" font-weight="700">1. deney: Ss × Ss</text><path d="M372 8V120" stroke="#aaa" stroke-dasharray="5 4"/>' + para(430,48,"S",27)+para(488,48,"s",27)+para(600,48,"s",27)+para(658,48,"s",27) + '<text x="459" y="92">Anne parası: ön S, arka s</text><text x="629" y="92">Baba parası: iki yüzü s</text><text x="545" y="118" font-weight="700">2. deney: Ss × ss</text></g></svg>'
def eksen():
    s = '<svg viewBox="0 0 560 215" preserveAspectRatio="xMidYMid meet"><g stroke="#dcdcdc">' + "".join(f'<path d="M60 {175-i*15}H540"/>' for i in range(1, 11)) + '</g><g font-size="11" text-anchor="end">' + "".join(f'<text x="54" y="{179-i*30}">%{i*20}</text>' for i in range(6)) + '</g><path d="M60 15V175H545" fill="none" stroke="#333" stroke-width="2"/><g font-size="11.5" text-anchor="middle">'
    return s + "".join(f'<path d="M{x} 171v8" stroke="#333"/><text x="{x}" y="193">{a}</text>' for x, a in ((140, "İlk 8 yavru"), (300, "40 yavru"), (460, "Bütün gruplar"))) + '<text x="300" y="210">Yavru sayısı</text></g><text x="8" y="11" font-size="11.5">Kahverengi yavru yüzdesi</text></svg>'
E = dict(
 kod="F.8.2.2.2", sinif=8, tur="Olasılık deneyi", baslik="Kahverengi Yavrular Nereden Geldi?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Tek karakter çaprazlamaları ile ilgili problemler çözerek sonuçlar hakkında yorum yapar.",
 amac="Bir çaprazlamadan beklenen oranı hesaplamak, parayla modelleyip sınamak ve sonucu yorumlamak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.2.2_E4_G1", en=74, metin="<p>Labrador köpeği yetiştiren Selçuk Bey’in iki köpeği de siyah. İlk doğumda sekiz yavrudan ikisi kahverengi oluyor. Komşusu “Anne baba siyahsa kahverengi yavru olmaz, bir karışıklık var.” diyor.</p><p>Labradorlarda siyah tüy geni (S) kahverengi tüy genine (s) baskındır. Köpeklerin genlerini paralarla modelleyip bu olayı araştıracaksınız.</p>"),
  dict(t="gorev", no=1, tur="Beklenen oranı hesapla", k="İki çaprazlamanın tablosunu doldurunuz. Son satıra kahverengi yavru olasılığını kesir ve yüzde olarak yazınız.",
       tablo=dict(yuk=10, gen=["31mm","30mm","30mm","31mm","30mm","30mm"], bas=["Ss × Ss", "S", "s", "Ss × ss", "s", "s"], satir=[
        ["<b>S</b>", ("?","SS"), ("?","Ss"), "<b>S</b>", ("?","Ss"), ("?","Ss")],
        ["<b>s</b>", ("?","Ss"), ("?","ss"), "<b>s</b>", ("?","ss"), ("?","ss")],
        ["<b>Kahverengi</b>", ("?","1/4"), ("?","%25"), "<b>Kahverengi</b>", ("?","2/4 (1/2)"), ("?","%50")]])),
  dict(t="gorev", no=2, tur="Hipotez ve değişken", k="Her soru için hipotezinizi yazınız. Neyi değiştirip neyi ölçeceğinizi belirtiniz.",
       tablo=dict(yuk=20, gen=["45mm","","34mm","34mm"], bas=["Araştırma sorusu", "Hipotezimiz", "Değiştirdiğimiz", "Ölçtüğümüz"], satir=[
        ["Atanın genotipi sonucu nasıl etkiler?", ("?","Örnek: Atalardan biri ss olursa kahverengi yavru yüzdesi artar."), ("?","Atalardan birinin genotipi"), ("?","Kahverengi yavru yüzdesi")],
        ["Yavru sayısı sonucu nasıl etkiler?", ("?","Örnek: Yavru sayısı artarsa yüzde, beklenen değere yaklaşır."), ("?","Yavru (atış) sayısı"), ("?","Kahverengi yavru yüzdesi")]])),
  dict(t="iki", b=[
   dict(t="guv", m=["Paraları ağzınıza götürmeyiniz, iş bitince ellerinizi yıkayınız.", "Parayı bardakta çalkalayıp masaya yavaşça dökünüz, fırlatmayınız."]),
   dict(t="mal", m=["Aynı türden 3 madenî para", "6 yuvarlak etiket, kalem", "1 opak bardak, 1 kumaş parçası"])]),
 ],[
  dict(t="uyaran", metin=f'<div class="cz">{KUR}</div>'),
  dict(t="bas", m=["Etiketleri paralara yapıştırıp harfleri şekildeki gibi yazınız.", "<b>1. deney:</b> Ön yüzü S, arka yüzü s olan iki parayı bardağa koyup çalkalayınız, kumaşın üstüne dökünüz. Üste gelen iki harf bir yavrunun genotipidir.", "Her atışı tabloya çetele çizgisiyle işleyiniz. İlk 8 atışı ayrı sütuna yazınız.", "Atış sayısı 40 olunca durunuz. Bir kişi atar, bir kişi okur, bir kişi yazar, bir kişi sayar.", "<b>2. deney:</b> Baba parasını iki yüzü s olan parayla değiştiriniz, 40 atış daha yapınız.", "Bütün grupların sayılarını toplayıp son sütuna yazınız."]),
  dict(t="gorev", no=3, tur="Say ve kaydet", k="Sayıları tabloya işleyiniz. Kahverengi yavru yüzdesini hesaplayınız.",
       tablo=dict(yuk=11.5, gen=["40mm","","","","","",""], bas=["Yavru", "1. deney ilk 8", "1. deney 40 yavru", "1. deney bütün gruplar", "2. deney ilk 8", "2. deney 40 yavru", "2. deney bütün gruplar"], satir=[
        ["SS (siyah)", ("?","1"), ("?","9"), ("?","51"), ("?","0"), ("?","0"), ("?","0")],
        ["Ss (siyah)", ("?","3"), ("?","19"), ("?","101"), ("?","3"), ("?","22"), ("?","97")],
        ["ss (kahverengi)", ("?","4"), ("?","12"), ("?","48"), ("?","5"), ("?","18"), ("?","103")],
        ["<b>Kahverengi yüzdesi</b>", ("?","%50"), ("?","%30"), ("?","%24"), ("?","%62,5"), ("?","%45"), ("?","%51,5")]])),
  dict(t="gorev", no=4, tur="Grafiğe dök", k="İki deneyin yüzdelerini iki ayrı renkle işaretleyip noktaları birleştiriniz. Beklenen değerleri kesikli çizgiyle gösteriniz.", kutu=62, zemin=eksen(),
       cev="1. deney: %50, %30, %24 noktaları %25 çizgisine yaklaşır. 2. deney: %62,5, %45, %51,5 noktaları %50 çizgisine yaklaşır."),
 ],[
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Hipotezlerinizi grafiğinizdeki sayılarla değerlendiriniz: Atanın genotipi neyi değiştirdi? Yavru sayısı arttıkça yüzdeye ne oldu?", satir=4,
       cev="Örnek ölçümlere göre atalardan biri ss olunca kahverengi yavru yüzdesi yaklaşık %25’ten %50’ye çıktı. Yavru sayısı az iken yüzde beklenenden çok uzaklaşabildi (%50); yavru sayısı artınca beklenen değere yaklaştı (%24)."),
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grup 1. deneyi para yerine pet şişe kapağıyla yapmış; kapağın dışına S, içine s yazmış. 40 atışta 2 SS, 14 Ss, 24 ss bulmuş. Sonuç neden beklenenden bu kadar uzak?", satir=3,
       cev="Beklenen yaklaşık 10 ss iken 24 çıkmış. Kapağın iki yüzü aynı biçimde değildir, bir yüzünün üste gelme olasılığı daha yüksektir. Atada S ve s genlerinin yavruya geçme olasılığı eşit olduğu için modelde de iki yüzün olasılığı eşit olmalıdır."),
  dict(t="gorev", no=7, tur="Selçuk Bey’i bilgilendir", k="Selçuk Bey’in üç sorusunu deneyinizden ve tablolarınızdan yararlanarak yanıtlayınız.",
       tablo=dict(yuk=24, gen=["70mm",""], bas=["Soru", "Yanıtımız ve gerekçemiz"], satir=[
        ["İki siyah köpekten kahverengi yavru doğması bir karışıklık mı?", ("?","Hayır. Anne ve baba melez döl (Ss) siyahtır. İkisinden de s alan yavru ss, yani kahverengi olur.")],
        ["Bu doğumda sekiz yavrudan ikisi kahverengiydi. Gelecek doğumda da tam iki tane mi olacak?", ("?","Kesin değil. %25 bir olasılıktır, her yavru için aynıdır. Sekiz yavruda sayı ikiden az ya da çok olabilir.")],
        ["Hiç kahverengi yavru istemezsem eşlerden biri hangi genotipte olmalı?", ("?","SS (saf döl siyah). SS köpek her yavruya S verir; öteki köpek ne olursa olsun bütün yavrular siyah olur.")]])),
  dict(t="rubrik", m=[["Hesap", "Tabloların çoğu hatalı", "Tablolar doğru, yüzde hatalı", "Tablolar ve yüzdeler doğru"], ["Atış ve kayıt", "Atışlar eksik", "Kayıt tam, yüzde ya da grafik eksik", "Kayıt, yüzde ve grafik tam"], ["Sonuç", "Ölçüme dayanmıyor", "Bir hipotezi değerlendiriyor", "İki hipotezi sayılarla değerlendiriyor"], ["Yorum", "Yanıtlar gerekçesiz", "Bir ya da iki yanıt gerekçeli", "Üç yanıt da gerekçeli ve doğru"]]),
 ]],
 ogretmen=[
  ("Hazırlık (5 dk)", ["Beş grup için aynı türden 15 madenî para, 30 küçük etiket, 5 opak bardak ve 5 kumaş parçası gerekir.", "Etiketler iki yüzde de aynı boyda olmalıdır.", "Para yerine, iki yüzüne de harf yazılmış kalın karton pullar kullanılabilir."]),
  ("Süre", "1 ve 2. görev 10 dk, atışlar ve kayıt 15 dk, grafik 5 dk, sonuç ve yorum 10 dk."),
  ("Beklenen sonuç", "Kırmızı sayılar 5 grup (200 atış) için örnektir; her sınıfta farklı çıkar. Bütün grupların toplamı 1. deneyde genellikle %19–31, 2. deneyde %43–57 aralığındadır. Tek grubun sonucu daha çok sapabilir, hatalı sayılmaz."),
  ("Malzeme yoksa", "Tablodaki örnek sayıları tahtaya yazınız; 4–7. görevler bu sayılarla tamamlanır."),
  ("Hata kaynakları", ["Atış sayısının az olması", "İki yüzü eşit olmayan nesne kullanmak", "Beğenilmeyen atışı yinelemek", "Çeteleyi yanlış satıra işlemek"]),
  ("Kabul edilen farklı yanıtlar", "2. görevde yanlış tahmin de kabul edilir, deneyle sınanır. 7. görevin son sorusunda “SS” yerine “saf döl siyah” yeterlidir."),
  ("Olası yanılgılar ve sorulacak soru", ["“1/4 demek, her dört yavrudan biri mutlaka kahverengi demektir.” Sorunuz: İlk 8 atışında tam iki tane ss çıktı mı?", "“Üç siyah doğdu, sıradaki kesin kahverengidir.” Sorunuz: Para önceki atışı hatırlar mı?", "“Siyah köpek kahverengi genini taşıyamaz.” Sorunuz: Ss yavrunun tüyü ne renk?"]),
  ("Atık ve temizlik", "Etiketler sökülüp kâğıt atığa atılır, paralar geri toplanır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Çaprazlama tablosunda önce anne ve babanın verebileceği harfleri ayrı ayrı yazdırınız."),
  ("Zenginleştirme", "Sekiz yavrunun hepsinin siyah doğması, annede s geni bulunmadığını kanıtlar mı? 1. deneyin atışlarını sekizerli kümelere ayırıp hiç ss çıkmayan küme var mı diye baksınlar. (Kanıtlamaz; yaklaşık onda bir olasılıkla rastlanır.)"),
  ("Dayanak", "Program F.8.2.2.2. Labradorlarda siyah, kahverengiye baskındır. Sarı tüy rengi ikinci bir gene bağlı olduğu için etkinliğe alınmamıştır. Köpek yetiştiricisi ve örnek sayılar kurgudur."),
 ],
 istem={"F.8.2.2.2_E4_G1": "Wide 16:9 scene of a cozy wooden dog shed with straw on the floor. On the left a black adult Labrador retriever mother lies on her side, facing right. On the far right a black adult Labrador father sits, facing left. Between them, exactly eight small Labrador puppies stand or sit in a loose row, clearly separated: exactly six puppies are black and exactly two puppies are chocolate brown. Correct dog anatomy. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)

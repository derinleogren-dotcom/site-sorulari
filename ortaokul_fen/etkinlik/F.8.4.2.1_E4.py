E = dict(
 kod="F.8.4.2.1", sinif=8, tur="Deney", baslik="Banyo Topu Neden Artık Köpürmüyor?", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Fiziksel ve kimyasal değişim arasındaki farkları, çeşitli olayları gözlemleyerek açıklar.",
 amac="Beş olayı gözlemleyip fiziksel ve kimyasal değişimin farkını kanıtlarıyla açıklamak, bir üreticinin sorununu çözmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.4.2.1_E4_G1", en=84, metin="<p>Nilgün Hanım evinde karbonat, limon tuzu ve kokulu yağ ile banyo topu yapıp satıyor. Kapalı kutudaki toplar suya atılınca bol bol köpürüyor. Duşun yanındaki açık sepette iki hafta kalan toplar ise şişip çatlamış, suda neredeyse hiç köpürmüyor.</p><p>Banyo topuna sepette ne olduğunu bulup Nilgün Hanım’a yol göstereceksiniz.</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Koruyucu gözlük takınız. Tozları koklamayınız, hiçbir maddenin tadına bakmayınız.", "Çelik yününü eldivenle tutunuz, telleri parmağa batabilir.", "Göze toz kaçarsa bol suyla yıkayıp hemen haber veriniz. Deney bitince ellerinizi yıkayınız."]),
   dict(t="mal", m=["2 çay kaşığı karbonat, 2 çay kaşığı limon tuzu, 1 çay kaşığı sofra tuzu", "3 saydam bardak, 2 kuru kaşık, 150 mL su, tabak", "Kapaklı küçük şişede 50 mL sabunlu su", "Bir tutam yeni, bir tutam paslandırılmış çelik yünü; beyaz kâğıt, eldiven", "Tuzlu suyun bir gün kurutulduğu koyu renk tabak"])]),
  dict(t="gorev", no=1, tur="Hipotez kur", k="Resimdeki iki topu karşılaştırınız. “Karbonat ile limon tuzu … köpürür, çünkü …” diye bir hipotez yazınız.", satir=2,
       cev="Örnek: Karbonat ile limon tuzu suyla karşılaşınca köpürür, çünkü tozlar ancak ıslanınca birbirini etkiler. (Yanlış tahmin de deneyle sınanacağı için kabul edilir.)"),
  dict(t="bas", ad="İşlem basamakları (her numara bir olay)", m=[
   "<b>Kuru tozlar:</b> Kuru bardağa birer çay kaşığı karbonat ve limon tuzu koyup kuru kaşıkla karıştırınız.",
   "<b>Tozlar ve su:</b> İkinci bardakta aynı karışımı hazırlayınız, üzerine 50 mL su ekleyiniz.",
   "<b>Tuzlu su:</b> Üçüncü bardakta 50 mL suya sofra tuzunu ekleyip karıştırınız. Sonra kurutulmuş tabağa bakınız.",
   "<b>Çelik yünü:</b> Yeni ve paslanmış çelik yününü sırayla beyaz kâğıda hafifçe sürtünüz.",
   "<b>Sabunlu su:</b> Kapağı kapalı sabunlu su şişesini 10 kez çalkalayınız. Köpükten bir kaşık alıp tabağa koyunuz, sönmesini izleyiniz."]),
  dict(t="gorev", no=2, tur="Değişkenleri belirle", k="1. ve 2. olay birlikte bir deneydir. Bu deneyin değişkenlerini yazınız.",
       tablo=dict(yuk=13, gen=["33%","33%","34%"], bas=["Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen değişken"], satir=[[("?", "Su eklenip eklenmemesi"), ("?", "Köpürme (gaz çıkışı)"), ("?", "Karbonat ve limon tuzu miktarı, bardak")]])),
 ],[
  dict(t="gorev", no=3, tur="Gözle ve kaydet", k="Gördüklerinizi yazınız. Son sütunda, baştaki maddelerin hâlâ var olup olmadığını kanıtıyla belirtiniz.",
       tablo=dict(yuk=22, gen=["37mm","36mm","46mm",""], bas=["Olay", "Önce", "Sonra", "Baştaki madde duruyor mu? Kanıtım"], satir=[
        ["<b>1</b> Kuru tozları karıştırma", ("?", "İki ayrı beyaz toz"), ("?", "Beyaz toz karışımı, köpürme yok"), ("?", "Duruyor. İki toz yan yana, yeni bir şey çıkmadı.")],
        ["<b>2</b> Karışıma su ekleme", ("?", "Beyaz toz karışımı"), ("?", "Hızla köpürdü, bardak serinledi"), ("?", "Durmuyor. Başta olmayan bir gaz çıktı.")],
        ["<b>3</b> Tuzun suda çözünmesi", ("?", "Beyaz tuz ve su"), ("?", "Tuz görünmüyor, sıvı saydam"), ("?", "Duruyor. Su kuruyunca tabakta yine tuz kaldı.")],
        ["<b>4</b> Çelik yününün paslanması", ("?", "Parlak gri, esnek teller"), ("?", "Kızıl kahverengi, kolay ufalanan teller"), ("?", "Paslanan yerde durmuyor. Kâğıtta demire benzemeyen kızıl toz kaldı.")],
        ["<b>5</b> Sabunlu suyu çalkalama", ("?", "Saydam ya da bulanık sıvı"), ("?", "Bol köpük"), ("?", "Duruyor. Köpük sönünce yine sabunlu su kaldı.")]])),
  dict(t="gorev", no=4, tur="Sınıflandır ve farkı açıkla", k="Olayları iki sütuna yerleştiriniz. Son satıra her değişimin ayırt edici özelliğini kendi cümlenizle yazınız.",
       tablo=dict(yuk=17, gen=["34mm","",""], bas=["", "Fiziksel değişim", "Kimyasal değişim"], satir=[
        ["<b>Olay numaraları</b>", ("?", "1, 3, 5"), ("?", "2, 4")],
        ["<b>Ayırt edici özellik</b>", ("?", "Görünüş, biçim ya da büyüklük değişir; madde aynı madde olarak kalır."), ("?", "Maddenin kimliği değişir; özellikleri farklı yeni madde oluşur.")]])),
  dict(t="gorev", no=5, tur="Yanlışı düzelt", k="Bir grup, raporuna “Köpüren her şey kimyasal değişime uğrar.” yazmış. Bu cümlenin neden yanlış olduğunu iki olayı karşılaştırarak açıklayınız.", satir=3,
       cev="2. ve 5. olayın ikisinde de köpük var. 2. olayda karbonat ile limon tuzundan yeni bir gaz oluştu, bu kimyasaldır. 5. olayda köpüğün içindeki hava dışarıdan karıştı; köpük sönünce yine sabunlu su kaldı, bu fizikseldir. Belirleyici olan köpük değil, yeni madde oluşmasıdır."),
 ],[
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir başka grubun 1. olaydaki kuru karışımı hafifçe köpürmüş. Bu gruba nerede hata yaptığını açıklayınız.", satir=2,
       cev="Bardak ya da kaşık ıslaktı. Az miktardaki su, köpürmenin başlamasına yetti. Kuru bardak ve kuru kaşıkla yinelenmelidir."),
  dict(t="gorev", no=7, tur="Olaya dön", k="Sepetteki banyo topunda hangi tür değişim oldu? Kararınızı bir deney gözleminizle destekleyerek yazınız.", satir=3,
       cev="Kimyasal değişim. Banyonun nemi topu yavaş yavaş ıslattı; 2. olaydaki gibi karbonat ile limon tuzu yeni maddelere dönüştü, çıkan gaz topu şişirip çatlattı. Suya atıldığında köpürtecek kadar karbonat ve limon tuzu kalmamıştı."),
  dict(t="gorev", no=8, tur="Etiket tasarla", k="Banyo topu kutusuna yapıştırılacak bir saklama etiketi çiziniz. Etikete bir uyarı ve gerekçesini yazınız.", kutu=46,
       cev="Örnek: “Kuru yerde, kapağı kapalı saklayınız. Nem, topun içindeki maddeleri yeni maddelere dönüştürür; top suda köpürmez.” Çizimde kapalı kutu ya da üstü çizili su damlası olabilir."),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotez ve bütün değişkenler doğru"], ["Gözlem ve kayıt", "Üçten az olay yazılmış", "Olaylar var, kanıtlar eksik", "Beş olay da kanıtıyla yazılmış"], ["Farkı açıklama", "Yalnız görünüşe dayanıyor", "Bir değişim türü doğru açıklanmış", "İki tür, madde kimliğiyle açıklanmış"], ["Sorunu çözme", "Gerekçe yok", "Uyarı var, gerekçe eksik", "Uyarı deney gözlemiyle destekli"]]),
 ]],
 ogretmen=[
  ("Hazırlık", ["Bir gün önce: Çelik yününü bir dakika sirkeye batırıp süzünüz, nemli kâğıt havlu üstünde açıkta bırakınız. Bir gün sonra kızıl pas oluşur.", "Bir gün önce: Koyu renk tabağa bir kaşık tuzlu su yayıp kurutunuz.", "Tozları gruplara küçük kaplarda, ölçülmüş olarak veriniz. Bardaklar ve kaşıklar tam kuru olsun."]),
  ("Süre", "5 dk metin ve hipotez, 20 dk beş olay ve kayıt (olay başına yaklaşık 4 dk), 15 dk 4–8. görevler."),
  ("Malzeme yoksa", "3. görevdeki kırmızı gözlemleri tahtaya yazınız; 2 ve 4–8. görevler bu verilerle tamamlanır."),
  ("Kabul edilen farklı yanıtlar", ["4. görevde “geri döner, geri dönmez” tek başına yeterli değildir; madde kimliğine bağlatınız.", "2. olayda bardağın serinlemesi de gözlem olarak kabul edilir, ama tek başına kanıt sayılmaz.", "8. görevde “nem alıcı paket koyunuz” önerisi doğrudur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Gözle görünmeyen tuz yok olmuştur.” Sorunuz: Kurutulan tabaktaki beyaz tanecikler nereden geldi?", "“Kabarcık varsa kimyasaldır.” Sorunuz: Sabunlu suda kabarcığın içindeki hava nereden geldi?", "“Pas, demirin kirlenmesidir.” Sorunuz: Kir silinince altından parlak tel çıkar; pas dökülünce tel neden inceliyor?"]),
  ("Atık ve temizlik", "Bardaklardaki sıvılar bol suyla lavaboya dökülür. Çelik yünü çöpe atılır, telleri tezgâhta bırakılmaz."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Her olaydan sonra aynı soruyu sorunuz: “Başta koyduğumuz madde hâlâ orada mı, nereden anladın?”"),
  ("Zenginleştirme", "Buzdolabındaki ve sepetteki banyo topunun hangisinin daha uzun dayanacağını sınayacak bir haftalık gözlem planı yazsınlar."),
  ("Dayanak", "Program F.8.4.2.1. Nilgün Hanım’ın öyküsü kurgudur. Banyo toplarının karbonat ve sitrik asitten yapıldığı ve nemle bozulduğu gerçektir; çıkan gaz karbondioksittir."),
 ])
E["istem"] = {"F.8.4.2.1_E4_G1": "A bathroom shelf scene split into two clear halves. LEFT half: a closed glass jar with three smooth round pastel pink bath bombs inside; in front of it a white bowl of water with one pink bath bomb fizzing strongly, many foam bubbles around it. RIGHT half: an open wicker basket next to a shower with water droplets on the wall; in the basket three pink bath bombs that are swollen, lumpy and cracked; in front of it a white bowl of water with one cracked pink bath bomb lying at the bottom, calm water, no foam, no bubbles. No people. Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."}

# İngilizce 8 · E8.3.R1 · süreç anlatan kısa metinlerin genel anlamı
BT = []
BO = []
T = {
1: dict(karar="onar", istem="Four equal panels in a 2 by 2 grid with thin borders, one item on a kitchen table in each. Top left: a glass of white foamy yoghurt drink with a copper jug behind it. Top right: a double teapot and two small tulip-shaped glasses of dark tea. Bottom left: a bowl of yellow soup with steam and a spoon. Bottom right: a round cake with candles. No people. Leave an empty white strip under each panel.",
  celdiriciler={"B": "Geleneksel içecek deyince çayı seçer; metinde soğuk içiliyor.", "C": "Tuz ve suyu çorba malzemesi sanır.", "D": "'Whisk' fiilini kek hamuru çırpmakla eşler."},
  ilke="Ürün, metindeki malzeme ve sunuş biçiminden bulunur.", veri="Yoğurt, soğuk su, tuz; köpürene kadar çırpılıyor, bardakta soğuk içiliyor.", sonuc="Anlatılan içecek ayrandır: A."),
2: dict(karar="onar", celdiriciler={"A": "Kartta adı yazmadığı için içecek olabileceğini düşünür.", "B": "'Chop' fiilini meyve doğramakla eşler.", "D": "Yumurtayı görünce kek yapıldığını sanır; un ve şeker yok."},
  ilke="Malzemeler ve pişirme yolu birlikte yemeği gösterir.", veri="Soğan, biber, domates ve yumurta tavada pişiriliyor, ekmekle yeniyor.", sonuc="Karttaki yemek menemendir."),
4: dict(karar="onar", **sec("D", "How honey comes to our tables", [
    ("How bees find the best flowers", "İlk adımdaki çiçekleri metnin bütünü sanır."),
    ("How people build a new hive", "'Hive' sözcüğünden kovan yapımı anlatıldığını çıkarır."),
    ("How honey helps us stay healthy", "Balla ilgili bildiği bir bilgiyi metne ekler.")]),
  ilke="Ana konu, metindeki bütün aşamaları kapsar.", veri="Nektar toplama, kovan, petekleri çıkarma, balı ayırma ve kavanozlama anlatılıyor.", sonuc="Metin balın soframıza gelişini anlatıyor."),
5: dict(karar="onar", celdiriciler={"A": "Kabuğu toplama adımını meyve yemek sanır.", "C": "Saksının 'big pot' olduğunu fark etmez.", "D": "Her hafta su eklendiğini gözden kaçırır."},
  ilke="Her resim, yönergedeki bir adımla eşlenir.", veri="Kabuk toplama 1, büyük saksı 2, su ekleme 4; alışveriş sepetinin karşılığı yok.", sonuc="Yönergede olmayan resim 3'tür."),
6: dict(karar="onar", celdiriciler={"A": "'Takes time' sözünü 'hızlı yapılır' diye anlar.", "B": "Nişastayı doğru bulur, sürecin uzun sürdüğünü atlar.", "D": "Üç cümlenin de metinden sözcük taşımasına aldanır."},
  ilke="Her öncül metindeki ilgili cümleyle karşılaştırılır.", veri="İki saat pişiyor (I yanlış); kaynatılan karışıma nişasta ekleniyor (II); soğuyunca kesiliyor (III).", sonuc="II ve III doğrudur."),
8: dict(karar="onar", celdiriciler={"A": "Çilek sözcüğünü yetiştirmekle ilişkilendirir.", "B": "Taze meyveden çiftlik gezisi çıkarır.", "C": "Limon suyunu görünce içecek tarifi sanır."},
  ilke="Başlık, sürecin sonunda ortaya çıkan ürünü anlatır.", veri="Çilek şeker ve limonla kırk dakika pişiriliyor, kavanoza konuyor.", sonuc="Uygun başlık çilek reçeli yapımıdır."),
10: dict(karar="onar", **sec("A", "to make something soft and liquid with heat", [
    ("to cut something into very small pieces", "Çikolatanın önce parçalanacağını düşünür; metinde ısı var."),
    ("to put something in a very cold place", "Çikolatanın sertleştiği adımla karıştırır."),
    ("to mix something quickly with a spoon", "'In a bowl' ifadesinden karıştırma anlamı çıkarır.")]),
  ilke="Bilinmeyen sözcüğün anlamı, çevresindeki ipuçlarından çıkarılır.", veri="Kâse sıcak suyun üstünde; çikolata sonra kekin üzerine dökülüyor.", sonuc="'Melt' ısıyla eritmek demektir."),
11: dict(karar="onar", istem="Three equal panels in one row with thin borders. First panel: a glass bottle of golden olive oil on a kitchen counter. Second panel: a farmer with a flat cap picks green olives from an olive tree into a basket. Third panel: olives on a moving belt inside a small factory with a crushing machine. Autumn light. Leave an empty white strip under each panel.",
  celdiriciler={"A": "Resimleri verildikleri sırayla kabul eder; şişeleme en sondadır.", "B": "Fabrikadan başlar; zeytinlerin önce toplandığını atlar.", "C": "Yağın fabrikadan önce şişeye konduğunu sanır."},
  ilke="Metindeki aşamalar sırayla resimlere yerleştirilir.", veri="Toplama II, fabrikada yıkama ve ezme III, şişeleme I.", sonuc="Sıra II – III – I olur."),
12: dict(karar="onar", **sec("B", "To explain how to make her special soup", [
    ("To invite Ece and her family to dinner", "'Tonight' sözcüğünden akşam yemeği daveti çıkarır."),
    ("To ask Ece to buy some vegetables", "Malzeme adlarını alışveriş listesi sanır."),
    ("To say that Ece's soup was too salty", "'I'll try it' yanıtını bir şikâyete karşılık sanır.")]),
  ilke="Yazışmanın amacı, mesajların bütününden çıkarılır.", veri="Nine tarhana miktarını, suyu, karıştırma süresini ve ekleneceklerini sırayla yazıyor.", sonuc="Amacı çorbanın yapılışını anlatmaktır."),
13: dict(karar="onar", celdiriciler={"A": "Son cümlelerdeki 'sesame seeds' ifadesini görmez.", "B": "'Grape molasses' sözünün anlamını bilmediği için yok sayar.", "C": "Malzeme listesinin sonundaki mayayı atlar."},
  ilke="Her malzeme metinde tek tek aranır.", veri="Un, su, tuz, maya, pekmez ve susam geçiyor.", sonuc="Süt metinde yoktur."),
14: dict(karar="onar", **sec("C", "Old paper is turned into pulp and becomes new paper.", [
    ("Paper factories use a lot of clean water every day.", "Sudan söz eden bir ayrıntıyı metnin özeti sanır."),
    ("People should use less paper to save the trees.", "Konuyla ilgili bir öneriyi metinde varmış gibi seçer."),
    ("New paper is made from the trees in our forests.", "Kâğıdın ilk üretimiyle geri dönüşümünü karıştırır.")]),
  ilke="Özet, sürecin başını, ortasını ve sonunu birlikte verir.", veri="Eski kâğıt toplanıyor, suyla hamur oluyor, temizlenip kurutuluyor, yeni kâğıt oluyor.", sonuc="Bütün süreci özetleyen cümle C'dir."),
16: dict(karar="onar", **sec("B", "People who use a microwave at home", [
    ("People who want to sell an old oven", "Mutfak aletinden söz edilince satış metni sanır."),
    ("People who clean plates in a restaurant", "'Plates' ve 'dishes' sözcüklerini bulaşıkla ilişkilendirir."),
    ("People who make plastic boxes for food", "'Special plastic dishes' ifadesini üretim bilgisi sanır.")]),
  ilke="Metnin kime yazıldığı, verdiği yönergelerden anlaşılır.", veri="Metal koymamak, yemeği kapatmak ve yarı yolda karıştırmak mikrodalga kullanana yöneliktir.", sonuc="Metin evinde mikrodalga kullananlar içindir."),
18: dict(karar="onar", **sec("D", "Invite students to join the garden club", [
    ("Sell fresh vegetables to the students", "Sebzelerin toplanmasını satış hazırlığı sanır."),
    ("Complain about the food in the kitchen", "'Needs your help' sözünü şikâyet diye yorumlar."),
    ("Teach students how to cook a meal", "Birlikte yemek pişirmeyi tarif anlatımı sanır.")]),
  ilke="Yazarın amacı, okurdan ne istediğine bakılarak bulunur.", veri="'Our school garden needs your help!' ve 'Join us!' birer çağrıdır.", sonuc="Yazar öğrencileri bahçe etkinliğine çağırıyor."),
20: dict(karar="onar", celdiriciler={"B": "Cezveyi çayla eşler; metinde kahve için söyleniyor.", "C": "'Dried' ile 'roasted' fiillerini aynı anlamda sanır.", "D": "Çift katlı demliği kahveye yakıştırır."},
  ilke="İki sürecin adımları karıştırılmadan karşılaştırılır.", veri="Çay yaprağı kurutulup demleniyor; kahve çekirdeği kavruluyor, öğütülüyor, cezvede pişiyor.", sonuc="Öğütme yalnız kahve için söyleniyor."),
3: dict(karar="yenile", kurgu="KG15", baglam_alani="seramik atölyesi", neden="2 ile aynı yemeğin aynı adımları", zorluk="orta", belge=None,
  kok="Nehir started to make a bowl in a pottery workshop last Saturday. Saturday was Day 1. There is a plan on the workshop wall.\n\n**Where was Nehir's bowl on Monday?**",
  **sec("B", "It was drying on a shelf.", [
    ("It was waiting for a shape.", "Cumartesiyi birinci gün saymaz, süreci pazartesi başlatır."),
    ("It was in a very hot oven.", "Pazartesiyi dördüncü gün sayar; o gün salıdır."),
    ("It was ready for the paint.", "Kuruma biter bitmez boyandığını sanır, fırını atlar.")]),
  ilke="Gün sayısı bulunur, sonra plandaki aşamayla eşlenir.", veri="Cumartesi 1., pazar 2., pazartesi 3. gün; 2. ve 3. günlerde kâse rafta kuruyor.", sonuc="Pazartesi günü kâse rafta kurumaktaydı.",
  uyaran="belge", gorsel_islev="Hangi gün ne yapıldığı yalnız plandadır.", g=lambda y: K8.tablo(y, "From clay to bowl", ["Day", "What happens?"], [["Day 1", "We give the clay a shape."], ["Days 2–3", "The bowl dries on a shelf."], ["Day 4", "The bowl goes into a very hot oven."], ["Day 5", "We paint the bowl."]], ilk_gen=0.27, renk="turuncu", H=780)),
7: dict(karar="yenile", kurgu="KG4", baglam_alani="şeker kristali deneyi", neden="yanlış çubuğu bulma; E8.3.L1'deki 11 ile aynı iş, 'None of them' şıkkı", zorluk="orta",
  kok="Deniz followed the instructions in a science magazine to make sugar crystals, but there were no crystals at the end. He wrote about it in his notebook.\n\n**What was Deniz's mistake?**",
  **sec("A", "He didn't mix the sugar and water well.", [
    ("He didn't heat the water at the start.", "Defterde ilk cümlede suyu ısıttığını yazdığını atlar."),
    ("He didn't put a string in the jar.", "İpi astığını söyleyen cümleyi gözden kaçırır."),
    ("He didn't wait for a week.", "Sonucun olmamasını beklememeye bağlar; bir hafta beklemiş.")]),
  ilke="Yapılanlar, yönergedeki adımlarla sırayla karşılaştırılır.", veri="Yönerge 'Stir until you can't see the sugar' diyor; Deniz bir kez karıştırmış ve şeker dipte kalmış.", sonuc="Hata, şekeri suyla iyice karıştırmamasıdır.",
  uyaran="belge", gorsel_islev="Yönerge ve Deniz'in yaptıkları iki karttadır.", g=lambda y: K8.kartlar(y, [("Instructions", "ikon:kitap_acik", "1. Heat a glass of water. 2. Add the sugar. Stir until you can't see it. 3. Pour it into a jar. 4. Hang a string in the jar. Wait for a week."), ("Deniz's notebook", "ikon:kalem", "I heated the water and added the sugar. I stirred it once. I poured it into a jar and hung a string in it. After a week, the sugar was at the bottom.")], sutun=2, etiket=False, boy=38)),
9: dict(karar="yenile", kurgu="KG3", baglam_alani="kargo takip sayfası", neden="duyurudaki ilk maddeyi bulmak tek adımdı", zorluk="orta",
  kok="Kaya ordered a book online. He opens the website of the delivery company to learn where his parcel is.\n\n**What can Kaya understand from the page?**",
  **sec("C", "His parcel has a label, but it isn't in his city yet.", [
    ("His parcel is in his city, but it isn't at his door yet.", "Üçüncü adımın bittiğini sanır; yanında çarpı var."),
    ("His parcel is at the company, but it has no label yet.", "Etiket adımının tamamlandığını görmez."),
    ("His parcel is still in the shop, and nobody has taken it.", "İlk adımın yanındaki tik işaretini okumaz.")]),
  ilke="Tamamlanan son adım, sürecin hangi noktada olduğunu gösterir.", veri="Mağazadan alma ve etiketleme ✓; şehre taşıma ve kapıya getirme ✗.", sonuc="Paket etiketlenmiş ama Kaya'nın şehrine daha ulaşmamıştır.",
  uyaran="tablo", gorsel_islev="Hangi adımların tamamlandığı yalnız sayfadadır.", g=lambda y: K8.tablo(y, "Where is my parcel?", ["Step", "Done"], [["We take the parcel from the shop.", "OK"], ["We put a label on it.", "OK"], ["A lorry carries it to your city.", "X"], ["We bring it to your door.", "X"]], ilk_gen=0.74, renk="mavi", H=780)),
15: dict(karar="yenile", kurgu="KG10", baglam_alani="sınıf yemek kitabı", neden="yanlış satırı bulma; 7 ile aynı iş, 'No row is wrong' şıkkı", zorluk="orta",
  kok="Class 8/A has made a small cookbook. Ece reads the page about yoghurt dishes and says, \"We need heat to make all of these dishes.\"\n\n**Which dish shows that Ece is wrong?**",
  **sec("A", "Cacık", [
    ("Yoghurt soup", "Çorbanın yoğurtla karıştırıldığı adıma bakar, pişirildiğini atlar."),
    ("Mantı", "Yoğurdun üzerine soğuk eklendiğini görür, haşlama adımını kaçırır."),
    ("Yoghurt cake", "Karıştırma adımında durur, fırına konduğunu okumaz.")]),
  ilke="Bir genellemeyi çürütmek için kurala uymayan tek örnek yeter.", veri="Çorba pişiriliyor, mantı haşlanıyor, kek fırına giriyor; cacık yalnız karıştırılıp buzdolabına konuyor.", sonuc="Isı istemeyen yemek cacıktır.",
  uyaran="tablo", gorsel_islev="Yemeklerin yapılışı yalnız kitap sayfasındadır.", g=lambda y: K8.tablo(y, "Our yoghurt dishes", ["Dish", "How we make it"], [["Cacık", "Mix yoghurt, water and cucumber. Keep it in the fridge."], ["Yoghurt soup", "Mix yoghurt, rice and water. Cook it slowly."], ["Mantı", "Boil the mantı. Add some cold yoghurt."], ["Yoghurt cake", "Mix yoghurt, eggs and flour. Put it in the oven."]], ilk_gen=0.27, renk="yesil", H=860)),
17: dict(karar="yenile", kurgu="KG17", baglam_alani="ekmeğin delikleri", neden="resimdeki dedeyi 'ilk adım' diye söylemek tek adımdı", zorluk="zor",
  kok="Why are there small holes in our bread? A children's science page answers this question step by step.\n\n**According to the page, where do the holes come from?**",
  **sec("B", "From the bubbles of gas in the dough", [
    ("From the sugar that melts in the oven", "Şekeri deliklerin nedeni sanır; mayanın onu gaza çevirdiğini atlar."),
    ("From the water that we add to the flour", "Sayfada geçmeyen bir nedeni kendi bilgisiyle ekler."),
    ("From the yeast that the oven burns", "Fırın adımını nedenin başlangıcı sanır; gaz daha önce oluşuyor.")]),
  ilke="Neden–sonuç zinciri, sonuçtan geriye doğru izlenir.", veri="Maya şekeri kullanıp gaz çıkarıyor; gaz baloncuk oluyor; fırında baloncukların yeri delik kalıyor.", sonuc="Delikler hamurdaki gaz baloncuklarından oluşur.",
  uyaran="belge", gorsel_islev="Neden–sonuç adımları yalnız sayfadadır.", g=lambda y: K8.akis(y, ["Yeast eats the sugar in the flour.", "The yeast makes gas.", "The gas makes bubbles in the dough.", "The bread bakes, and holes stay in place of the bubbles."], baslik="From yeast to bread", sutun=2, renk="sari")),
19: dict(karar="yenile", kurgu="KG9", baglam_alani="hazır çorba paketi", neden="süreyi paketten okumak tek adımdı", zorluk="orta", belge=None,
  kok="Melis is going to cook soup from a packet for the first time. She reads the back of the packet, but one important thing isn't there, so she calls her aunt.\n\n**Which question does Melis need to ask her aunt?**",
  **sec("C", "How long should I cook it?", [
    ("How much water should I use?", "'One litre' bilgisinin pakette olduğunu fark etmez."),
    ("How many people can eat it?", "'For four people' ifadesini gözden kaçırır."),
    ("How often should I stir it?", "'All the time' sözünün sıklık bildirdiğini anlamaz.")]),
  ilke="Metnin yanıtladığı sorular elenir, yanıtsız kalan soru bulunur.", veri="Pakette su miktarı, kişi sayısı ve sürekli karıştırma var; pişirme süresi yok.", sonuc="Melis pişirme süresini sormalıdır.",
  uyaran="belge", gorsel_islev="Yönergede nelerin yazdığı yalnız pakettedir.", g=lambda y: K8.afis(y, "MUSHROOM SOUP", [("corba_kase", "Put the soup in one litre of cold water."), ("kasik", "Cook it on low heat. Stir it all the time."), (None, "Serve it hot with some bread.")], alt="For four people", renk="kirmizi", H=760)),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Decide what Aunt Leyla makes with this recipe. Write TWO clues from the card.", "She makes pancakes. The clues are \"flour, milk and eggs\" and \"cook each side for one minute\".", 3, (1, "Yalnız \"pancakes\" yazan cevap 1, bir ipucu da yazan cevap 2 puan alır.")),
  ("Write the steps of the recipe in FOUR short phrases.", "mix flour, milk and eggs / heat butter in a pan / pour the mixture / cook each side for a minute", 4, (2, "İki ya da üç adımı doğru sırayla yazan cevap 2 puan alır.")),
  ("Your friend can't eat honey. Suggest a way to serve the dish to him.", "Serve it with jam or some fruit.", 2, (1, "Yalnız \"without honey\" yazan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a title for the text. It must tell the whole process.", "From Cocoa Trees to Chocolate", 2, (1, "Yalnız \"Chocolate\" ya da \"Cocoa Trees\" gibi süreci anlatmayan başlık 1 puan alır.")),
  ("Put the steps in the correct order: roast the beans / pick the pods / dry the beans / send the beans to factories.", "pick the pods → dry the beans → send the beans to factories → roast the beans", 3, (1, "İlk ya da son adımı doğru yerde olan cevap 1, iki adımı doğru yerde olan cevap 2 puan alır.")),
  ("It rains for a week after the farmers take out the beans. Explain which step becomes difficult and why.", "Drying the beans becomes difficult, because they need the sun.", 2, (1, "Yalnız adımı yazıp güneşle ilgisini kurmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG4", parts=[
  ("Decide what Kerem is making. Write ONE clue from the chat.", "He is making a smoothie, because he blends a banana and milk.", 2, (1, "Yalnız içeceğin adını yazan cevap 1 puan alır.")),
  ("Explain which step Kerem has forgotten and how Yusuf tells him about it.", "He has forgotten the honey. Yusuf asks, \"Didn't your mum say to add honey too?\"", 2, (1, "Yalnız \"honey\" yazan cevap 1 puan alır.")),
  ("Rewrite Kerem's recipe with the missing step. Use at least THREE sequence words.", "First, cut a banana and put it in the blender. Then add a glass of milk. After that, add some honey. Finally, blend it for one minute.", 3, (2, "Eksik adımı ekleyip en çok iki sıralama sözcüğü kullanan cevap 2 puan alır."))]),
4: dict(karar="yenile", kurgu="KG17", baglam_alani="cam süt şişesinin yolculuğu", neden="grafik metne uyuyor mu; testteki eski 7 ile aynı iş",
  kok="A milk company sells its milk in glass bottles and uses the same bottles many times. This plan is on the company's website.",
  parts=[
  ("Explain in TWO sentences what the company does with an empty bottle after it leaves the shop.", "A lorry takes the bottle to the factory. Machines wash it and fill it with milk again.", 4, (2, "Yalnız taşımayı ya da yalnız yıkayıp doldurmayı anlatan cevap 2 puan alır.")),
  ("Some customers throw the empty bottles in the bin. Explain ONE result of this for the company.", "The company has to buy new bottles.", 2, (1, "\"It is bad\" gibi şişeyle ilgili bir sonuç bildirmeyen cevap 1 puan alır.")),
  ("Suggest ONE way to make customers bring the bottles back.", "The shop can give them a small discount for each bottle.", 2, (1, "Yalnız \"Tell them\" gibi yolu açık olmayan bir öneri 1 puan alır."))],
  uyaran="belge", gorsel_islev="Şişenin izlediği adımlar yalnız plandadır.", g=lambda y: K8.akis(y, ["You drink the milk and wash the bottle.", "You leave the bottle in the blue box at the shop.", "A lorry takes the bottles to the factory.", "Machines wash the bottles and fill them again."], baslik="One bottle, many trips", sutun=2, renk="mavi")),
5: dict(karar="onar", kurgu="KG1", parts=[
  ("Write a title for each text.", "A: How to Cook Rice / B: Homemade Tomato Sauce", 2, (1, "Yalnız bir metne süreci anlatan bir başlık yazan cevap 1 puan alır.")),
  ("Compare the two processes. Write ONE similar step and ONE different step.", "In both texts, we wash the food first. We put the sauce into jars, but we don't put the rice into jars.", 4, (2, "Yalnız benzer ya da yalnız farklı adımı yazan cevap 2 puan alır.")),
  ("Decide which food you can keep for the winter. Write ONE reason from the texts.", "We can keep the tomato sauce because it is in jars.", 2, (1, "Yalnız \"tomato sauce\" yazan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[19] = dict(karar="yenile", kurgu="KG8", baglam_alani="kışlık patlıcan", neden="duyuruda yazmayan bilgiyi sorma işi E8.3.SI1 T1 ile aynıydı", zorluk="orta", belge=None,
  kok="Melis's grandma keeps aubergines for winter in two different ways, and she wrote them on two cards. Next week, Melis is going to stay in a mountain hut for ten days. There is no electricity there. She wants to take some aubergines with her.\n\n**Which aubergines should Melis take, and why?**",
  **sec("C", "The dried ones, because they can wait in a cupboard.", [
    ("The frozen ones, because they are ready in minutes.", "Çabuk piştiğine bakar; elektrik olmayan yerde dondurucu çalışmadığını atlar."),
    ("The frozen ones, because they can wait in small bags.", "Poşete konmasını saklama için yeterli sanır; poşetler dondurucuda duruyor."),
    ("The dried ones, because you can cook them without water.", "Doğru yöntemi bulur; pişirmeden önce sıcak suda bekletildiğini gözden kaçırır.")]),
  ilke="İki sürecin sonunda ürünün nasıl saklandığı karşılaştırılır ve verilen koşulla eşlenir.", veri="Dondurulanlar dondurucuda, yani elektrikle saklanıyor; kurutulanlar dolapta bekliyor ama pişmeden önce sıcak suya konuyor.", sonuc="Elektriksiz dağ evine kurutulmuş patlıcan götürülmelidir.",
  uyaran="belge", gorsel_islev="İki saklama yönteminin adımları yalnız kartlardadır.",
  g=lambda y: K8.kartlar(y, [("Card 1 · Dry them", None, "Clean the aubergines and cut off the tops. Hang them on a string in the sun for ten days. Then keep them in a kitchen cupboard. Put them in hot water for half an hour before you cook them."), ("Card 2 · Freeze them", None, "Wash the aubergines and cut them into cubes. Boil them for three minutes. Put them into small bags and keep them in the freezer. You can cook them in ten minutes.")], sutun=2, etiket=False, boy=38))

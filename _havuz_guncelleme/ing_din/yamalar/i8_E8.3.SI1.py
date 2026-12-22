# İngilizce 8 · E8.3.SI1 · bir şeyin yapılışı üzerine soru sorma, yanıtlama, fikir paylaşma
BT = []
BO = []
T = {
2: dict(karar="onar", celdiriciler={"A": "Makarnayla ilgili olağan bir soru seçer; yanıt malzeme değil süre bildiriyor.", "B": "Evet/hayır sorusu seçer; babası sayı ile yanıt veriyor.", "C": "Yer sorusu seçer; yanıtta yer bilgisi yok."},
  ilke="Eksik soru, ona verilen yanıtın türünden bulunur.", veri="Babası 'For about ten minutes' diyerek süre bildiriyor.", sonuc="Soru 'How long…?' ile başlamalıdır."),
3: dict(karar="onar", celdiriciler={"B": "Karıştırdığını söylemeden önce karıştırma adımının gelmesi gerektiğini atlar.", "C": "Malzemeleri söylemeden 'Mix them' denebileceğini sanır.", "D": "'Then what?' sorusunu, yanıtından sonraya koyar."},
  ilke="Her satır kendinden önceki söze yanıt olmalıdır.", veri="Malzemeler (a) → 'Then what?' (d) → 'Mix them all' (c) → 'I've mixed everything. How do I cook them?' (b).", sonuc="Doğru sıra a – d – c – b'dir."),
4: dict(karar="onar", **sec("C", "You chop them into small pieces.", [
    ("You wash them with cold water.", "2. adımın yinelendiğini düşünür."),
    ("You eat the salad with bread.", "Yağ ve tuz adımını atlayıp sona gider."),
    ("You buy them at the market.", "Kartın ilk adımına geri döner.")]),
  ilke="Eksik adım, kendinden önceki ve sonraki adımı bağlamalıdır.", veri="2. adımda domatesler yıkanıyor, 4. adımda yağ ve tuz ekleniyor; salata için arada doğranmaları gerekir.", sonuc="Uygun yanıt küçük parçalara doğramaktır."),
6: dict(karar="onar", **sec("A", "Cheese. Fourteen students use it.", [
    ("Tomato. Nine students use it.", "Sayıyı doğru okur, ikinci uzun çubuğu en uzun sanır."),
    ("Olives. Fourteen students use them.", "En uzun çubuğun değerini başka bir malzemeye yazar."),
    ("Butter. Six students use it.", "Sayıyı doğru okur, 'most popular' ifadesini anlamaz.")]),
  ilke="'The most popular' en yüksek çubuğu gösterir.", veri="Peynir 14, domates 9, tereyağı 6, zeytin 3 öğrenci.", sonuc="En çok kullanılan malzeme 14 öğrenciyle peynirdir."),
7: dict(karar="onar", istem="A kitchen in the evening. A 13-year-old boy with short dark hair and a green striped T-shirt holds an empty measuring cup and looks at his mother. His mother with dark hair in an orange jumper stands at the cooker next to an empty pot. A large bowl of uncooked rice and a jug of water on the counter. Leave the upper half of the picture empty for speech bubbles.",
  celdiriciler={"A": "İkinci yanıttaki süreyi yemek saati sanır.", "B": "İlk yanıtın miktar bildirdiğini görmez, evet/hayır sorusu seçer.", "C": "İkinci soruyu doğru bulur, ilk yanıtı yer bilgisi sanır."},
  ilke="Her soru, altındaki yanıtın verdiği bilgi türünü istemelidir.", veri="'Two cups of rice and four cups of water' miktar; 'About twenty minutes' süredir.", sonuc="Sorular 'How much…?' ve 'How long…?' olmalıdır."),
8: dict(karar="onar", celdiriciler={"A": "Limon sayısını bulur, suyun soğuk olduğunu atlar.", "B": "'Ice' sözcüğünü duyunca 'never' zarfını kaçırır.", "D": "Soğuk içecekte buz olacağını varsayar."},
  ilke="Her öncül, Mert'in yanıtıyla tek tek karşılaştırılır.", veri="Altı limon (I), 'I never add ice' (II yanlış), 'a litre of cold water' (III).", sonuc="I ve III doğrudur."),
9: dict(karar="onar", **sec("A", "How can I remember the baking time?", [
    ("How much sugar do I need for a cake?", "Kekle ilgili bir soru seçer; sorun şekerle ilgili değil."),
    ("Which cake should I bake next week?", "Yaşadığı sorunu çözmeden yeni keke geçer."),
    ("How long should I bake it next time?", "Süreyi bilmediğini sanır; tarifte 40 dakika yazıyor.")]),
  ilke="Yararlı bir tavsiye sorusu, sorunun gerçek nedenini hedefler.", veri="Ece süreyi biliyor (40 dakika) ama zamanlayıcıyı kurmayı unutmuş; keki 70 dakika sonra çıkarmış.", sonuc="Sorması gereken, süreyi nasıl unutmayacağıdır."),
10: dict(karar="onar", **sec("B", "Elif", [
    ("Ali", "Peynir ve yumurtaya bakar, Ali'nin havuç da kullandığını atlar."),
    ("Kerem", "Havuç kullanmamasına bakar, Kerem'in peynir eklemediğini görmez."),
    ("Ali or Elif", "Havuç sorusunun Ali'yi elediğini fark etmez.")]),
  ilke="B'nin verdiği üç yanıt aynı satırda bulunmalıdır.", veri="Havuç ✗, peynir ✓, yumurta ✓ yalnız Elif'in satırında var.", sonuc="B, Elif'tir."),
12: dict(karar="onar", celdiriciler={"A": "Çorba için kaynatmayı düşünür, annenin 'cut' dediğini atlar.", "B": "Sebzelerin önce kızartıldığını varsayar; yanıt bunu söylemiyor.", "D": "Tencereye eklemekle dökmek fiilini karıştırır."},
  ilke="Yanıttaki açıklama, sorudaki eksik fiilin anlamını verir.", veri="Annesi 'Yes, cut them into small pieces' diyor.", sonuc="Küçük parçalara kesmek 'chop' fiilidir."),
13: dict(karar="onar", **sec("A", "First, we pick the olives. Then we crush them and take out the oil.", [
    ("First, we visit the village. Then we buy some oil from the market.", "Sıralama sözcüklerine bakar; yağın yapılışı anlatılmıyor."),
    ("We have a lot of olive trees here, and most of them are very old.", "Zeytinle ilgili bir bilgi seçer, süreç sorulduğunu atlar."),
    ("We use olive oil every day because it is good for our health.", "Zeytinyağının yararını yapılışı sanır.")]),
  ilke="'How do people make…?' sorusu, yapım adımlarını ister.", veri="A'da toplama, ezme ve yağı çıkarma adımları sırayla veriliyor.", sonuc="Süreci anlatan yanıt A'dır."),
15: dict(karar="onar", celdiriciler={"A": "Yağı görünce tavada kızartma sanır.", "C": "Soruyu soranla tarif vereni karıştırır.", "D": "Patates pişirmenin haşlamak olduğunu varsayar."},
  ilke="Şıklar, mesajlardaki ayrıntılarla karşılaştırılır.", veri="Kerem 'Bake them in the oven for thirty minutes' yazıyor; otuz dakika yarım saattir.", sonuc="Tarif yarım saat fırın istiyor."),
16: dict(karar="onar", celdiriciler={"A": "'How long' sorusunun süre istediğini unutur; yanıt uygundur.", "B": "'What do I do next?' sorusuna adımla yanıt verildiğini görmez.", "D": "'Which' sorusuna kısa yanıt verilemeyeceğini sanır."},
  ilke="Soru sözcüğü ile yanıtın bilgi türü uyuşmalıdır.", veri="'How many eggs' bir sayı ister; 'Mix them for two minutes' ise bir adımdır.", sonuc="Uyuşmayan çift C'dir."),
18: dict(karar="onar", kok="At a cultural event, Kerem asks Ayşe about a traditional drink.\nKerem: How do you make Turkish coffee?\nAyşe: Put one cup of cold water and a spoon of coffee in the pot. Add sugar if you like. Cook it slowly. Don't let it boil over!\n\n**Which sentence is false according to Ayşe's answer?**",
  **sec("A", "Everybody has to add sugar.", [
    ("You start with cold water.", "'Cold water' ayrıntısını kahve için uygun bulmaz, metne bakmaz."),
    ("You cook it on low heat.", "'Slowly' ile 'on low heat' arasındaki yakınlığı görmez."),
    ("You watch it carefully.", "'Don't let it boil over' uyarısının dikkat istediğini çıkaramaz.")]),
  ilke="Yanlış cümle, konuşmada söylenenle çelişen cümledir.", veri="'Add sugar if you like' şekerin isteğe bağlı olduğunu söylüyor.", sonuc="Herkesin şeker eklemesi gerektiği yanlıştır."),
19: dict(karar="onar", celdiriciler={"A": "Malzemeleri doğru bulur; meyve salatasının pişirilmediğini atlar.", "B": "İkinci yanıtı doğru bulur, Elif'in 'Great!' tepkisini hesaba katmaz.", "C": "İlk yanıtı doğru bulur, ikinci sorunun evet/hayır yanıtı istediğini atlar."},
  ilke="Her boşluk hem önceki soruya hem sonraki tepkiye uymalıdır.", veri="'Great!' bir öneriye verilen tepkidir; 'Do I need to cook anything?' pişirmeyi soruyor.", sonuc="Öneri ve 'No, just wash and cut the fruit' birlikte uyar."),
20: dict(karar="onar", **sec("C", "I agree, because it is fresher.", [
    ("I buy my bread every morning.", "Ekmekle ilgili alışkanlığını söyler, görüş bildirmez."),
    ("I agree with your idea, Ece.", "Görüş bildirir, neden eklemeyi unutur."),
    ("I know how people make bread.", "Yapılışı bildiğini söylemeyi görüş belirtmek sanır.")]),
  ilke="Fikir alışverişi, görüşü ve nedenini birlikte ister.", veri="Ece 'What do you think?' diye soruyor; kök nedeni de istiyor.", sonuc="Görüşü nedeniyle veren yanıt C'dir."),
1: dict(karar="yenile", kurgu="KG9", baglam_alani="atık yağdan sabun standı", neden="telefonda tek boşluk; 2 ile aynı uyaran", zorluk="orta",
  kok="Naz is at a school fair. She stops at a table with soap and reads the notice. Then she wants to ask the students a question. The answer mustn't be on the notice.\n\n**Which question should Naz ask?**",
  **sec("B", "What do you mix with the oil?", [
    ("Where do you get the oil?", "Yağın okul kantininden geldiğinin yazdığını görmez."),
    ("How long does the soap dry?", "'For a month' ifadesinin bekleme süresi olduğunu atlar."),
    ("How much is one soap?", "Fiyatın en altta yazdığını gözden kaçırır.")]),
  ilke="Yeni bilgi isteyen soru, duyurunun yanıtlamadığı sorudur.", veri="Yağın kaynağı, kuruma süresi ve fiyat yazıyor; karışıma giren maddeler yazmıyor.", sonuc="Sorulması gereken, yağa ne karıştırıldığıdır.",
  uyaran="belge", gorsel_islev="Hangi bilgilerin verildiği yalnız duyurudadır.", g=lambda y: K8.afis(y, "SOAP FROM OLD OIL", [(None, "We collect old cooking oil from the school canteen."), (None, "We mix it with some other things."), (None, "The soap dries on a shelf for a month.")], alt="One soap: 40 TL", renk="yesil", H=760)),
5: dict(karar="yenile", kurgu="KG15", baglam_alani="krep sorunları tablosu", neden="telefonda tek boşluk; konu dışı şık", zorluk="orta",
  kok="Onur is making pancakes and his sister İrem is helping him with a page from her cookbook.\nOnur: My pancakes are very brown outside, but they are still liquid inside. What should I do?\nİrem: ______\n\n**What should İrem say, according to the page?**",
  **sec("B", "Cook them on a lower heat.", [
    ("Add some milk to the mixture.", "'Liquid' sözcüğüne bakıp hamurla ilgili satırı okur."),
    ("Put more butter in the pan.", "Tavaya yapışma sorununun çözümünü seçer."),
    ("Wait until the pan is hot.", "İçi pişmediği için daha çok ısı gerektiğini sanır.")]),
  ilke="Anlatılan sorun, tablodaki doğru satırla eşlenir.", veri="'Brown outside, liquid inside' satırında neden 'The heat is too high' yazıyor.", sonuc="Isı çok yüksek olduğu için ateş kısılmalıdır.",
  uyaran="tablo", gorsel_islev="Sorunların nedenleri yalnız kitap sayfasındadır.", g=lambda y: K8.tablo(y, "Pancake problems", ["Problem", "Reason"], [["They stick to the pan.", "There isn't enough butter."], ["They are very thick.", "There isn't enough milk."], ["Brown outside, liquid inside", "The heat is too high."], ["They are white.", "The pan isn't hot enough."]], ilk_gen=0.48, renk="turuncu", H=780)),
11: dict(karar="yenile", kurgu="KG8", baglam_alani="çini ustasıyla röportaj", neden="E8.3.L1'deki tost adımlarıyla aynı şerit", zorluk="zor",
  kok="Ela is interviewing a tile master for the school magazine. The master has just said, \"After I paint the plate, I put it in a very hot oven.\" Ela looks at her teacher's rules before she asks the next question.\n\n**Which question follows all of the rules?**",
  **sec("D", "How long does the plate stay in the oven?", [
    ("Is the oven hotter than the one in our kitchen?", "Son yanıtla ilgili soruyu seçer; evet/hayır sorusu olduğunu atlar."),
    ("How many people visit your workshop every day?", "Uzun yanıt isteyen bir soru arar, yapılışla ilgisini denetlemez."),
    ("Where did you learn to paint these plates?", "'Plates' sözcüğüne bakar; soru ustanın geçmişiyle ilgili.")]),
  ilke="Soru üç kurala birden uymalıdır: yapılış, son yanıt, evet/hayır değil.", veri="Son yanıt tabağın fırına girmesi; D süreyi soruyor, yapılışla ilgili ve sayı istiyor.", sonuc="Üç kurala uyan soru D'dir.",
  uyaran="belge", gorsel_islev="Soru kuralları yalnız karttadır.", g=lambda y: K8.akis(y, ["Ask about how the plate is made.", "Use something from the last answer.", "Don't ask a yes/no question."], baslik="How to ask a good next question", renk="mor")),
14: dict(karar="yenile", kurgu="KG3", baglam_alani="ninenin 'aldığı kadar un' ölçüsü", neden="kibar kalıbı tanımak E8.1 biriminin işi; çeldiriciler kabaydı", zorluk="zor",
  kok="Umut is making bread with his grandma.\nUmut: How much flour do I need?\nGrandma: As much as the dough takes!\nUmut can't understand how much this is. He wants to know when he should stop.\n\n**Which question helps Umut most?**",
  **sec("D", "How does the dough feel when it is ready?", [
    ("How much does a kilo of flour cost?", "'How much' kalıbını görünce miktar değil fiyat sorusunu seçer."),
    ("How long do you bake this bread?", "Süreçle ilgili ama sonraki adıma ait bir soru seçer."),
    ("Which flour do you use for the dough?", "Unun türünü sorar; ne zaman duracağını öğrenemez.")]),
  ilke="İzleme sorusu, anlaşılmayan noktayı açacak bilgiyi istemelidir.", veri="Ninesi miktarı hamurun durumuna bağlıyor; Umut ne zaman duracağını bilmek istiyor.", sonuc="Hazır hamurun nasıl olduğunu sormak ona yardım eder."),
17: dict(karar="yenile", kurgu="KG7", baglam_alani="meyveli dondurma bilgi boşluğu", neden="şıklardan üçü soru bile değildi; sahne çözüme katkısızdı", zorluk="orta",
  kok="Two students play a question game in an English lesson. Both of them have the same recipe, but there is a gap on each card. Student A can't see Student B's card.\n\n**What should Student A ask Student B?**",
  **sec("B", "What do I mix with the yoghurt?", [
    ("How long do I freeze the mixture?", "B'nin kartındaki boşluğu sorar; A bu süreyi biliyor."),
    ("Where do I pour the mixture?", "İki kartta da yazan bir bilgiyi sorar."),
    ("What do I do after I mix them?", "2. adımın kendi kartında yazdığını görmez.")]),
  ilke="Bilgi boşluğu sorusu, kendi kartında eksik olup ötekinde bulunan bilgiyi ister.", veri="A'nın 1. adımında yoğurtla karışacak malzeme boş; B'de 'strawberries' yazıyor.", sonuc="A, yoğurtla neyi karıştıracağını sormalıdır.",
  uyaran="belge", gorsel_islev="Eksik bilgiler yalnız kartlardadır.", g=lambda y: K8.kartlar(y, [("Student A · Ice pops", "ikon:kalem", "1. Mix ______ with yoghurt. 2. Pour the mixture into small cups. 3. Freeze it for four hours."), ("Student B · Ice pops", "ikon:kalem", "1. Mix strawberries with yoghurt. 2. Pour the mixture into small cups. 3. Freeze it for ______ hours.")], sutun=2, etiket=False, boy=38)),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write Defne's first message (a). Use a polite question.", "Grandpa, could you tell me how to make ayran?", 2, (1, "Soruyu kibar kalıp kullanmadan yazan cevap (\"How do you make ayran?\") 1 puan alır.")),
  ("Write Grandpa's answer (b) with TWO steps. Use \"first\" and \"then\".", "First, put some yoghurt in a jug. Then add cold water and salt.", 2, (1, "Bir adım yazan ya da sıralama sözcüklerini kullanmayan cevap 1 puan alır.")),
  ("Write Defne's question (c). It must fit Grandpa's last message.", "How much salt do I need?", 2, (1, "Tuzu soran ama \"Just a pinch!\" yanıtına uymayan bir soru yazan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG5", parts=[
  ("Your friend asks, \"What do I need?\" Write your answer with all of the ingredients.", "You need two bananas, a glass of milk and some honey.", 2, (1, "Yalnız iki malzemeyi yazan cevap 1 puan alır.")),
  ("Your friend says, \"I haven't got any honey.\" Suggest what she can do and give a reason.", "You can make it without honey, because bananas are already sweet.", 2, (1, "Yalnız öneriyi yazıp neden göstermeyen cevap 1 puan alır.")),
  ("Write ONE question that your friend can ask about step 4 and answer it.", "How long do I mix it? – For one minute.", 2, (1, "Yalnız soruyu yazan ya da başka bir adımı soran cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG9", parts=[
  ("Write TWO more questions for Chef Bora. The answers mustn't be in the interview.", "What do you put in the dough? / Why do you leave the dough for an hour?", 4, (2, "Bir uygun soru yazan ya da iki sorusundan birinin yanıtı röportajda bulunan cevap 2 puan alır.")),
  ("Choose one of your questions and write Bora's answer.", "I put flour, water, yeast and salt in the dough.", 2, (1, "Soruyla ilgili ama eksik ya da yarım bırakılmış yanıt 1 puan alır.")),
  ("A reader writes, \"I took my pizza out after five minutes, and it wasn't ready.\" Explain the reader's mistake.", "The pizza must bake for ten minutes at 250 degrees.", 2, (1, "Yalnız \"It was early\" yazıp doğru süreyi söylemeyen cevap 1 puan alır."))]),
4: dict(karar="yenile", kurgu="KG5", baglam_alani="Brezilyalı arkadaşa kahvaltı tarifi", neden="görseli süs olan üçüncü diyalog yazma sorusu",
  kok="Lucas lives in Brazil. He writes to you after his family watches a programme about food in Türkiye.",
  parts=[
  ("Answer Lucas's first question. Choose a dish and write THREE steps in the correct order.", "I can make menemen. First, chop some tomatoes and peppers. Then fry them in olive oil. Finally, add the eggs and stir.", 4, (2, "Yemeği seçip iki adım yazan ya da üç adımı sıralama sözcüğü olmadan yazan cevap 2 puan alır.")),
  ("Lucas has no oven at home. Suggest how he can still cook your dish or a similar one.", "It's not a problem. You can cook menemen in a pan.", 2, (1, "Yalnız \"You can cook it\" yazıp nasıl olacağını söylemeyen cevap 1 puan alır.")),
  ("Ask Lucas ONE question about how people make a dish in Brazil.", "How do you make your favourite breakfast in Brazil?", 2, (1, "Brezilya'yla ilgili ama bir şeyin yapılışını sormayan soru 1 puan alır."))],
  uyaran="belge", gorsel_islev="Lucas'ın soruları ve durumu yalnız e-postadadır.", g=lambda y: K8.eposta(y, "Lucas", "you", "Breakfast in Türkiye", "Hi!\nWe watched a programme about breakfast in Türkiye last night, and we loved it. Can you tell me how to make one of your breakfast dishes? We have a small kitchen with a cooker and a fridge, but we have no oven.\nLucas")),
5: dict(karar="onar", kurgu="KG18", parts=[
  ("Explain the difference between Selin's idea and Ozan's idea. Write their reasons, too.", "Selin likes frozen food because it's quick and easy. Ozan prefers fresh food because it's healthier.", 3, (2, "İki görüşü yazıp nedenlerden yalnız birini veren cevap 2, tek kişinin görüşünü yazan cevap 1 puan alır.")),
  ("Write your own idea with a reason. The reason must be different from their reasons.", "I agree with Ozan, because fresh vegetables taste better.", 2, (1, "Görüşünü yazıp Selin'in ya da Ozan'ın nedenini yineleyen cevap 1 puan alır.")),
  ("Ask Ozan ONE question about how he cooks fresh food.", "How do you cook fresh vegetables?", 2, (1, "Taze yiyecekle ilgili ama pişirmeyi sormayan soru 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[9].update(gorsel_islev="Kekin neden yandığı yalnız günlüktedir.", uyaran="belge",
  g=lambda y: K8.sayfa(y, "My first cake :(", "The recipe said 'Bake for 40 minutes', but I forgot to set the timer. I took the cake out after 70 minutes. It was black on top and very hard inside. I'm so sad!", tarih="Saturday", tur="gunluk", H=640))

# E8.3.R1 · 20 soru (süreç anlatan kısa metinlerin genel anlamı).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
T1 = "RECIPE CARD. Chop an onion and two peppers. Fry them in olive oil. Add three tomatoes and cook for five minutes. Break four eggs into the pan and stir. Serve with bread."

# 1
Q("Görsel seçenek", "kolay", "resim",
  "Read the text.\n\"Put some yoghurt in a jug. Add cold water and a little salt. Whisk it well until it is foamy. Pour it into glasses and drink it cold.\"\n**Which picture shows the result of this process?**",
  "A",
  [("B", "Çay sıcak içilir."), ("C", "Çorba; yoğurt + su değil."), ("D", "Kek fırında.")],
  "Metindeki süreç → ayran.", "Yoğurt, su, tuz, köpük, soğuk.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_salon", nesneler=[("sut_bardak", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("cay_takimi", 0.5, 0.75, 0.4)]),
      dict(bg="ap_salon", nesneler=[("corba_kase", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("kek", 0.5, 0.75, 0.35)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: ayran bardağı, çay, çorba, kek.", beceri="süreç sonucu")

# 2
Q("Tarif kartı · ürün", "kolay", "resim",
  "Read the recipe card in the picture.\n**What does the recipe make?**",
  "Menemen",
  [("Lemonade", "İçecek değil."), ("Fruit salad", "Yumurta, soğan, kızartma."), ("Chocolate cake", "Fırın, şeker yok.")],
  "Malzemeler + adımlar → yemek.", "Soğan, biber, domates, yumurta, tava.", "Menemen.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[]), (0.2, 0.08, 0.6, 0.5), T1),
  cizim="Mutfakta tarif kartı.", beceri="tariften ürün")

# 3
Q("Tarif kartı · sıra", "orta", "resim",
  "Read the recipe card again.\n**What do you do just before you add the eggs?**",
  "Cook the tomatoes for five minutes.",
  [("Chop the onion.", "İlk adım."), ("Serve with bread.", "Son adım."), ("Fry the peppers.", "Domatesten önce.")],
  "Yumurtadan hemen önceki adım.", "… domates ekle, 5 dk pişir → yumurta.", "Domatesi pişirmek.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[]), (0.2, 0.08, 0.6, 0.5), T1),
  cizim="Tarif kartı ve yumurtalar.", beceri="adım sırası")

# 4
Q("Ana fikir", "orta", "metin",
  "\"Have you ever wondered how honey reaches your table? First, bees collect nectar from flowers. They carry it to the hive and turn it into honey. Then beekeepers take the honeycombs out of the hive. Finally, the honey is separated from the wax and put into jars.\"\n**What is the text mainly about?**",
  "The process of making honey",
  [("Why bees are dangerous", "Tehlike yok."), ("How to plant flowers", "Çiçek dikimi yok."), ("The price of honey in markets", "Fiyat yok.")],
  "Ana fikir sürecin bütünü.", "Nektar → kovan → petek → kavanoz.", "Bal yapımı.", g=None, beceri="ana fikir")

# 5
Q("Adımlar · metin", "orta", "resim",
  "\"To make compost, collect fruit and vegetable peels. Put them in a big pot in the garden. Add some soil and water every week. After three months, you have natural food for your plants!\"\n**Which picture is NOT a step in the text?**",
  "Picture 3",
  [("Picture 1", "Kabuk toplama."), ("Picture 2", "Toprak ekleme."), ("Picture 4", "Sulama.")],
  "Her görsel metindeki adımla eşlenir.", "1 kabuk, 2 toprak, 3 market sepeti, 4 su.", "Market adımı yok.", kt="olumsuz",
  g=lambda n: adimlar(n, ["muz", "saksi_bos", "alisveris_sepeti", "sulama_kabi"]),
  cizim="Kompost adımları; 3. ilgisiz.", beceri="metin-görsel")

# 6
Q("Öncüllü", "orta", "metin",
  "\"Making Turkish delight takes time. First, sugar, water and lemon juice are boiled. Then starch is added slowly. The mixture is cooked for about two hours. After it cools, it is cut into small cubes and covered with powdered sugar.\"\nI. Turkish delight is made quickly.\nII. Starch is added to the boiling mixture.\nIII. It is cut after it cools.\n**Which of the statements above are true?**",
  "II and III",
  [("Only I", "Uzun sürüyor."), ("I and II", "I yanlış."), ("I, II and III", "I yanlış.")],
  "Öncüller metinle karşılaştırılır.", "İki saat, nişasta, soğuduktan sonra kesilir.", "II ve III.", g=None, beceri="ayrıntı doğrulama")

# 7
Q("Grafik · metin", "orta", "grafik",
  "\"For one cup of Turkish coffee, you need 70 ml of water, 7 grams of coffee and, if you like, 5 grams of sugar.\"\n**Which bar in the graph is NOT correct?**",
  "Coffee",
  [("Water", "70; doğru."), ("Sugar", "5; doğru."), ("None of them", "Kahve 17 gösteriyor.")],
  "Değerler metinle karşılaştırılır.", "Kahve çubuğu 17; 7 olmalı.", "Kahve.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [70, 17, 5], ["sut_bardak", "cay_takimi", "kup_seker"], 80, 8, adlar=["water (ml)", "coffee (g)", "sugar (g)"]),
  cizim="Türk kahvesi miktar grafiği (kahve hatalı).", beceri="metin-grafik")

# 8
Q("Başlık", "kolay", "metin",
  "Read the text and look at the steps.\n\"Wash the strawberries and cut them in half. Put them in a pot with sugar and lemon juice. Cook slowly for forty minutes. Pour the mixture into clean jars and close them.\"\n**What is the best title?**",
  "How to Make Strawberry Jam",
  [("Growing Strawberries at Home", "Yetiştirme yok."), ("A Visit to the Farm", "Ziyaret yok."), ("Healthy Breakfast Drinks", "İçecek değil.")],
  "Başlık = sürecin ürünü.", "Çilek + şeker + kavanoz.", "Reçel.",
  g=lambda n: adimlar(n, ["meyve_sepeti", "kup_seker", "corba_kase", "bal_kavanoz"], adlar=("wash & cut", "add sugar", "cook 40 min", "jars")), cizim="Süreç adımları.", beceri="başlık")

# 9
Q("Duyuru · süreç", "orta", "resim",
  "Read the notice on the school board.\n**What do students need to do FIRST?**",
  "Sign up in Room 5.",
  [("Bring an apron.", "İkinci adım."), ("Cook pizza with the chef.", "Etkinlik günü."), ("Pay for the pizza.", "Ücretsiz.")],
  "Duyurudaki ilk talimat.", "1) Oda 5'te kayıt 2) önlük getir 3) pişir.", "Kayıt olmak.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce", nesneler=[("pizza", 0.85, 0.85, 0.15)]), (0.18, 0.06, 0.64, 0.5),
                   "FREE PIZZA WORKSHOP! 1) Sign up in Room 5 by Friday. 2) Bring an apron on Saturday. 3) Cook pizza with our chef at 10 a.m."),
  cizim="Okul panosunda pizza atölyesi duyurusu.", beceri="duyuru süreci")

# 10
Q("Sözcük · süreç", "orta", "metin",
  "\"Melt the chocolate in a bowl over hot water. Then pour it on the cake.\"\n**What does 'melt' mean here?**",
  "make something solid become liquid with heat",
  [("cut something into small pieces", "chop."), ("put something in the fridge", "chill."), ("mix something quickly", "whisk.")],
  "Bağlam: sıcak su + dökmek.", "Çikolata sıvılaşıyor.", "Eritmek.", g=None, beceri="süreç fiili")

# 11
Q("Panel · sıra", "zor", "resim",
  "\"Olive oil production starts in autumn. Farmers pick the olives and take them to the factory. There, the olives are washed and crushed. The oil is then put into bottles.\"\n**Which order of pictures I–III matches the text?**",
  "II – III – I",
  [("I – II – III", "Şişe en sonda."), ("III – I – II", "Toplama önce."), ("II – I – III", "Fabrika şişeden önce.")],
  "Metin sırası görsellere uygulanır.", "I şişe, II zeytin ağacı/toplama, III fabrika.", "II – III – I.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_mutfak", nesneler=[("zeytinyagi_sise", 0.5, 0.8, 0.4)]), dict(bg="ap_koy", kisiler=[("dede", "yan_gosteren", 0.35, 0.9)], nesneler=[("zeytin", 0.72, 0.45, 0.25, "merkez")]),
      dict(bg="ap_sehir", nesneler=[("fabrika", 0.5, 0.85, 0.6)])]), 1800, 700,
      ogeler=[bant(3, 1, 0.14, ["I", "II", "III"])]),
  cizim="I şişe, II zeytin toplama, III fabrika.", beceri="süreç sırası")

# 12
Q("Mesaj · amaç", "orta", "resim",
  "Read Grandma's messages to Ece.\n**Why does Grandma write to Ece?**",
  "To explain how to make her special soup",
  [("To invite Ece to dinner", "Davet yok."), ("To ask Ece to buy vegetables", "Alışveriş isteği yok."), ("To say that the soup was bad", "Eleştiri yok.")],
  "Mesajların amacı.", "Adım adım çorba tarifi.", "Tarif açıklamak.",
  g=lambda n: sohbet_genis(n, "nine", "ece", [("sol", "Here is my tarhana soup recipe, dear!"), ("sol", "Mix 3 spoons of tarhana with cold water. Then add it to boiling water."),
                                              ("sol", "Stir it for ten minutes. Add butter and mint."), ("sag", "Thank you, Grandma! I'll try it tonight.")]),
  cizim="Nine–Ece mesajları.", beceri="metin amacı")

# 13
Q("Olumsuz kök", "orta", "metin",
  "\"Simit is one of Türkiye's favourite street foods. Bakers mix flour, water, salt and yeast. They shape the dough into rings, dip them in grape molasses and cover them with sesame seeds. Then they bake them in a hot oven.\"\n**Which ingredient is NOT mentioned?**",
  "Milk",
  [("Sesame seeds", "Var."), ("Grape molasses", "Var."), ("Yeast", "Var.")],
  "Malzeme listesi kontrolü.", "Süt yok.", "Süt.", kt="olumsuz", g=None, beceri="ayrıntı")

# 14
Q("Uzun şıklı · özet", "zor", "metin",
  "\"Paper can be recycled easily. Used paper is collected and taken to a factory. There it is mixed with water and becomes a soft pulp. The pulp is cleaned, pressed and dried. Finally, it becomes new paper.\"\n**Which sentence summarises the text best?**",
  "Old paper is collected, turned into pulp and made into new paper.",
  [("Paper factories use a lot of water and electricity every day.", "Ayrıntı/yeni bilgi."),
   ("People should stop using paper because it is harmful.", "Metinde yok."),
   ("Paper is made from trees in the forest.", "Geri dönüşüm anlatılıyor.")],
  "Özet sürecin ana adımlarını kapsar.", "Toplama → hamur → yeni kâğıt.", "Doğru özet.", g=None, beceri="özet", uzun=True)

# 15
Q("Tablo · metin", "orta", "resim",
  "\"For our class picnic, Elif makes sandwiches, Kerem brings fruit juice, and Ali prepares a salad. Nobody bakes a cake.\"\nThe table shows who does what. (Rows from top: Elif, Kerem, Ali)\n**Which row is WRONG?**",
  "Kerem's row",
  [("Elif's row", "Sandviç ✓."), ("Ali's row", "Salata ✓."), ("No row is wrong", "Kerem'de kek ✓.")],
  "Her satır metinle karşılaştırılır.", "Kerem satırında kek ✓; metinde kimse kek yapmıyor.", "Kerem.",
  g=lambda n: tablo(n, ["elif", "kerem", "ali"], ["sandvic", "meyve_suyu", "salata", "kek"],
                    [["tik", "carpi", "carpi", "carpi"], ["carpi", "tik", "carpi", "tik"], ["carpi", "carpi", "tik", "carpi"]]),
  cizim="Piknik görev tablosu (Kerem satırı hatalı).", beceri="metin-tablo")

# 16
Q("Çıkarım", "zor", "metin",
  "\"Never put metal plates in the microwave. Use only glass or special plastic dishes. Cover the food so it doesn't dry out, and always stir it halfway through.\"\n**Who is this text probably for?**",
  "People who want to use a microwave safely",
  [("People who want to buy a new oven", "Satın alma yok."), ("Chefs who work in big restaurants", "Genel güvenlik talimatı."), ("Children who learn to wash dishes", "Bulaşık yok.")],
  "Metnin hedef kitlesi.", "Mikrodalga kullanım talimatı.", "Güvenli kullanım.", g=None, beceri="çıkarım")

# 17
Q("Sahne · metin", "kolay", "resim",
  "\"In the morning, Grandpa milks the cow. Grandma boils the milk and adds a little yoghurt. She waits until the next day, and the milk becomes yoghurt.\"\n**What is Grandpa doing in the picture?**",
  "The first step of making yoghurt",
  [("The last step of making yoghurt", "Sağım ilk adım."), ("Boiling the milk", "Nine kaynatıyor."), ("Buying yoghurt from the market", "Çiftlikte.")],
  "Görsel + metin sırası.", "Dede inekle; sağım.", "İlk adım.",
  g=lambda n: sahne(n, dict(bg="ap_ciftlik", kisiler=[("dede", "yan_duz", 0.35, 0.9)], nesneler=[("inek", 0.68, 0.9, 0.4), ("sut", 0.48, 0.92, 0.1)])),
  cizim="Çiftlikte inek ve dede; süt kovası.", beceri="süreçte konum")

# 18
Q("Paragraf · amaç", "orta", "metin",
  "\"Our school garden needs your help! Every Friday we plant vegetables. When they grow, we pick them and cook a meal together in the school kitchen. Join us!\"\n**What is the writer trying to do?**",
  "Encourage students to join a garden activity",
  [("Sell vegetables to students", "Satış yok."), ("Complain about the school kitchen", "Şikâyet yok."), ("Explain how to cook pasta", "Makarna yok.")],
  "'Join us!' çağrı.", "Bahçe ve yemek etkinliği.", "Katılım çağrısı.", g=None, beceri="yazar amacı")

# 19
Q("Kart · ayrıntı", "orta", "resim",
  "Read the label on the packet.\n**How long should you cook the pasta?**",
  "For eight to ten minutes",
  [("For two minutes", "Sos ısıtma süresi."), ("For one hour", "Metinde yok."), ("Until the water is cold", "Kaynar su.")],
  "Etiketteki süre bilgisi.", "'Cook for 8–10 minutes.'", "8–10 dakika.",
  g=lambda n: ilan(n, dict(bg="ap_market", nesneler=[("makarna_kase", 0.85, 0.85, 0.15)]), (0.18, 0.08, 0.6, 0.45),
                   "HOW TO COOK: Boil 1 litre of water. Add the pasta and a pinch of salt. Cook for 8–10 minutes. Drain. Heat the sauce for 2 minutes and serve."),
  cizim="Markette makarna paketi talimatı.", beceri="etiket okuma")

# 20
Q("Karşılaştırma", "zor", "metin",
  "\"Both tea and coffee are popular in Türkiye. Tea leaves are dried and then brewed in a double teapot. Coffee beans are roasted, ground very finely and cooked in a small pot called a cezve.\"\n**Which of the following is correct?**",
  "Coffee beans are ground, but tea leaves are not.",
  [("Tea is cooked in a cezve.", "Çaydanlık."), ("Tea leaves are roasted.", "Kurutulur."), ("Coffee is brewed in a double teapot.", "Cezve.")],
  "İki süreç karşılaştırılır.", "Çay: kurut, demle; kahve: kavur, öğüt, cezvede pişir.", "Kahve öğütülür.", g=None, beceri="iki süreç karşılaştırma")

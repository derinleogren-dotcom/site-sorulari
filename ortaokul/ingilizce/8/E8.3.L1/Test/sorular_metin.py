# E8.3.L1 · 20 soru (süreç betimlemelerinin ana fikrini anlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]
BS = (0.5, 0.04, 0.46, 0.2, 0.55, 0.33)

# 1
Q("Adımlar · ana fikir", "kolay", "resim",
  "Listen to (read) Grandma Ayla.\n\"First, crack two eggs into a bowl. Then, add some milk and salt. Mix them well. Finally, cook them in a pan with a little butter.\"\n**What is Grandma Ayla making?**",
  "An omelette",
  [("A cake", "Un, şeker, fırın yok."), ("A salad", "Pişirme var; salata değil."), ("A cup of tea", "Yumurta, tava; çay değil.")],
  "Malzemeler + yöntem → yemeğin adı.", "Yumurta, süt, tuz, tava, tereyağı.", "Omlet.",
  g=lambda n: adimlar(n, ["yumurta", "sut_bardak", "kasik", "tereyagi_paket"], kisi=("nine", "yan_gosteren")),
  cizim="Omlet adımları; nine şef.", beceri="sürecin konusunu bulma")

# 2
Q("Görsel seçenek", "orta", "resim",
  "Listen to (read) Emre.\n\"This is my favourite summer drink. First, I squeeze some fresh oranges. Then I add a spoon of honey and some cold water. I mix it well, pour it into a glass with ice and add a straw.\"\n**Which picture shows the final product?**",
  "A",
  [("B", "Çorba sıcak yemek."), ("C", "Çay demlenir; meyve yok."), ("D", "Salata karıştırılmaz, bardağa dökülmez.")],
  "Süreç sonunda ortaya çıkan ürün.", "Portakal + bal + su → pipetli bardakta içecek.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_mutfak", nesneler=[("meyve_suyu", 0.5, 0.75, 0.4)]), dict(bg="ap_mutfak", nesneler=[("corba_kase", 0.5, 0.75, 0.35)]),
      dict(bg="ap_mutfak", nesneler=[("cay_takimi", 0.5, 0.75, 0.4)]), dict(bg="ap_mutfak", nesneler=[("salata", 0.5, 0.75, 0.35)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: meyveli içecek, çorba, çay, salata.", beceri="sürecin sonucunu bulma")

# 3
Q("Sıralama", "orta", "resim",
  "Listen to (read) Defne describing how she makes a sandwich. The pictures are mixed.\n\"First, I take two slices of bread. Next, I spread some butter on them. After that, I put some cheese on one slice. Finally, I add some tomato and close the sandwich.\"\n**Which is the correct order of the pictures?**",
  "II – IV – I – III",
  [("I – II – III – IV", "Peynir ekmekten önce olmaz."), ("II – I – IV – III", "Tereyağı peynirden önce."), ("IV – II – I – III", "İlk adım ekmek.")],
  "Sıralama sözcükleri adımları dizer.", "I peynir, II ekmek, III sandviç, IV tereyağı.", "II – IV – I – III.",
  g=lambda n: adimlar(n, ["peynir_dilim", "ekmek", "sandvic", "tereyagi_paket"], adlar=("I", "II", "III", "IV")),
  cizim="Karışık sandviç adımları I–IV.", beceri="süreç sırası")

# 4
Q("Ana fikir", "orta", "metin",
  "Listen to (read) the radio programme.\n\"Today we're going to learn how to make Turkish tea. Boil the water in the bottom pot. Put the tea leaves in the top pot. Pour some boiling water on the leaves and wait for fifteen minutes. Then serve it in small glasses.\"\n**What is the programme mainly about?**",
  "How to prepare tea in the Turkish way",
  [("Where to buy the best tea leaves", "Satın alma yok."), ("Why tea is good for our health", "Sağlık yok."), ("The history of Turkish tea", "Tarih yok.")],
  "Ana fikir sürecin bütünüdür.", "Çay demleme adımları.", "Türk çayı yapımı.", g=None, beceri="ana fikir")

# 5
Q("Konuşma · ürün", "kolay", "resim",
  "Listen to (read) the dialogue in the kitchen.\n**Ece:** What are you making, Grandma?\n**Grandma:** Look, I mixed flour, eggs, sugar and butter. Now I'm putting it in the oven for forty minutes.\n**What is Grandma making?**",
  "A cake",
  [("A salad", "Fırın; salata değil."), ("Lemonade", "İçecek değil."), ("Soup", "Un, şeker; fırın.")],
  "Malzemeler + fırın → kek.", "Un, yumurta, şeker, tereyağı, fırın.", "Kek.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("ece", "yan_duz", 0.3, 0.9), ("nine", "yan_gosteren", 0.7, 0.9, True)])),
  cizim="Mutfakta Ece ve nine; masada kek.", beceri="ürünü bulma")

# 6
Q("Öncüllü", "orta", "metin",
  "Listen to (read) Kerem.\n\"Making ayran is very easy. Put some yoghurt in a jug. Add cold water and a pinch of salt. Whisk it until it gets foamy. Serve it cold.\"\nI. Kerem uses hot water.\nII. Ayran needs yoghurt and salt.\nIII. You should serve ayran cold.\n**Which of the statements above are true?**",
  "II and III",
  [("Only I", "Soğuk su."), ("I and II", "I yanlış."), ("I, II and III", "I yanlış.")],
  "Her öncül metinle karşılaştırılır.", "Soğuk su, yoğurt, tuz, soğuk servis.", "II ve III.", g=None, beceri="ayrıntı doğrulama")

# 7
Q("Eksik adım", "orta", "resim",
  "Listen to (read) Ali's description of making pasta. One step is missing in the pictures.\n\"First, boil some water. Then, add the pasta and cook it for ten minutes. After that, drain the water. Finally, add some tomato sauce and cheese.\"\n**Which step is missing in picture 3?**",
  "Drain the water.",
  [("Boil some water.", "1. adım."), ("Add the pasta.", "2. adım."), ("Add tomato sauce and cheese.", "4. adım.")],
  "Boş kutu metindeki eksik adımdır.", "1 su, 2 makarna, 3 boş, 4 sos/peynir.", "Suyunu süzmek.",
  g=lambda n: adimlar(n, ["corba_kase", "makarna_kase", None, "peynir_dilim"], adlar=("boil water", "add pasta", "?", "sauce & cheese")),
  cizim="Makarna adımları; 3. kutu boş.", beceri="eksik adım")

# 8
Q("Konuşmacı tutumu", "orta", "metin",
  "Listen to (read) Zeynep.\n\"I tried to bake cookies yesterday. I didn't read the recipe carefully, and I put salt instead of sugar! Next time, I'll follow the instructions step by step.\"\n**What is the main message?**",
  "It is important to follow a recipe carefully.",
  [("Salt is better than sugar in cookies.", "Hata olarak anlatılıyor."), ("Zeynep never bakes cookies.", "Dün denedi."), ("Cookies are difficult to buy.", "Satın alma yok.")],
  "Konuşmanın dersi/ana mesajı.", "Tarifi okumadan hata yaptı.", "Tarife dikkat.", g=None, beceri="ana mesaj")

# 9
Q("Panel · uygunsuz", "orta", "resim",
  "Listen to (read) the instructions for making a fruit salad.\n\"Wash the fruit. Peel the bananas and oranges. Cut everything into small pieces. Put them in a bowl and add some honey.\"\n**Which ingredient is NOT used in the instructions?**",
  "Carrots",
  [("Bananas", "Kullanılıyor."), ("Oranges", "Kullanılıyor."), ("Honey", "Kullanılıyor.")],
  "Malzeme listesi metinle karşılaştırılır.", "Muz, portakal, bal; havuç yok.", "Havuç.", kt="olumsuz",
  g=lambda n: adimlar(n, ["muz", "portakal", "havuc", "bal_kavanoz"], adlar=("bananas", "oranges", "carrots", "honey")),
  cizim="4 malzeme kutusu.", beceri="malzeme ayıklama")

# 10
Q("Konuşma balonu", "kolay", "resim",
  "Listen to (read) Dad. He is explaining the first step of a recipe.\n**Which sentence completes his speech bubble?**",
  "First, wash the vegetables carefully.",
  [("Finally, serve the soup hot.", "İlk adım değil."), ("I bought a new car yesterday.", "Tarifle ilgisiz."), ("Wash the vegetables, isn't it?", "Dil bilgisi hatalı.")],
  "'first step' + görsel: sebze yıkama.", "Musluk ve sebzeler.", "İlk adım.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.35, 0.9)], nesneler=[("sebze_tabak", 0.62, 0.72, 0.15), ("musluk_lavabo_acik", 0.8, 0.75, 0.25)], balon=[BS]),
                    ogeler=[balon(*BS[:4], "?")]),
  cizim="Mutfakta baba; sebze ve musluk.", beceri="ilk adım")

# 11
Q("Grafikli", "orta", "grafik",
  "Listen to (read) the cooking teacher.\n\"For our pizza, we need 300 grams of flour, 200 grams of cheese, 150 grams of tomato sauce and 50 grams of olives.\"\nThe graph shows the amounts.\n**Which bar is WRONG?**",
  "Cheese",
  [("Flour", "300; doğru."), ("Tomato sauce", "150; doğru."), ("Olives", "50; doğru.")],
  "Her çubuk metindeki miktarla karşılaştırılır.", "Peynir çubuğu 100 gösteriyor; 200 olmalı.", "Peynir.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [300, 100, 150, 50], ["ekmek", "peynir_dilim", "corba_kase", "zeytin"], 320, 8, adlar=["flour (g)", "cheese (g)", "sauce (g)", "olives (g)"]),
  cizim="Pizza malzeme grafiği (peynir hatalı).", beceri="miktar dinleme")

# 12
Q("Diyalog · çıkarım", "orta", "resim",
  "Listen to (read) the dialogue.\n**Can:** How long do I boil the eggs, Mum?\n**Mum:** For about ten minutes if you want them hard. Then put them in cold water.\n**What is Can probably going to do?**",
  "Boil eggs for breakfast",
  [("Make a cake with Mum", "Kek söz konusu değil."), ("Fry some potatoes", "Patates yok."), ("Buy eggs from the market", "Pişirme sorusu.")],
  "Diyalogdan amaç çıkarılır.", "Can yumurta haşlamayı soruyor.", "Yumurta haşlayacak.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("can", "yan_duz", 0.3, 0.9), ("anne", "yan_gosteren", 0.7, 0.9, True)])),
  cizim="Mutfakta Can, annesi ve yumurtalar.", beceri="çıkarım")

# 13
Q("Sözcük · yöntem", "kolay", "resim",
  "Listen to (read).\n\"Put the potatoes in hot oil and cook them until they are golden.\"\n**Which cooking word describes this step?**",
  "fry",
  [("boil", "Suda pişirme."), ("bake", "Fırında."), ("chop", "Doğrama.")],
  "Sıcak yağda pişirme = fry.", "Patates + yağ.", "fry.",
  g=lambda n: adimlar(n, ["patates", "zeytinyagi_sise"], adlar=("potatoes", "hot oil"), W=1400, H=900),
  cizim="Patates ve yağ.", beceri="pişirme fiili")

# 14
Q("Konuşmacı amacı", "orta", "metin",
  "Listen to (read) the announcement.\n\"Attention, students! Our cooking club is preparing 'aşure' for Muharram. Bring some dried beans, wheat or dried fruit on Friday. We'll cook it together and share it with our neighbours.\"\n**What is the purpose of the announcement?**",
  "To ask students to bring ingredients for a shared dish",
  [("To give a recipe for aşure", "Tarif adımları yok."), ("To sell aşure to neighbours", "Paylaşılacak; satılmıyor."), ("To close the cooking club", "Kulüp etkin.")],
  "Duyurunun amacı.", "Malzeme getirme çağrısı.", "Malzeme istemek.", g=None, beceri="amaç")

# 15
Q("Uzun şıklı · özet", "zor", "metin",
  "Listen to (read) Grandma.\n\"To make stuffed peppers, first we prepare the filling: rice, onion, tomato and some spices. Then we fill the peppers and put them in a pot. We add some water and olive oil, and cook them slowly for about forty minutes.\"\n**Which sentence summarises the process best?**",
  "The peppers are filled with a rice mixture and cooked slowly in a pot.",
  [("The peppers are cut into pieces and fried in oil.", "Doğranmıyor, kızartılmıyor."),
   ("Rice is boiled alone and served with raw peppers.", "Biber dolduruluyor."),
   ("Peppers, rice and onions are baked in the oven for an hour.", "Tencerede, 40 dakika.")],
  "Özet sürecin ana adımlarını kapsar.", "İç hazırla → doldur → tencerede pişir.", "Doğru özet.", g=None, beceri="süreç özeti", uzun=True)

# 16
Q("Doğru bilgi", "orta", "resim",
  "Listen to (read) the steps for making orangeade, and look at the pictures.\n\"Squeeze four oranges. Add one litre of water and five spoons of sugar. Stir well and add some ice.\"\n**Which of the following is correct?**",
  "You need more spoons of sugar than oranges.",
  [("You need five oranges and four spoons of sugar.", "Ters."), ("You should heat the water first.", "Isıtma yok."), ("Ice is added at the beginning.", "Sonda.")],
  "Sayılar karşılaştırılır.", "4 portakal, 5 kaşık şeker.", "Şeker sayısı fazla.",
  g=lambda n: adimlar(n, ["portakal", "sut_bardak", "kup_seker", "kar_kristal"], adlar=("squeeze", "add water", "add sugar", "add ice")),
  cizim="Portakal içeceği adımları.", beceri="ayrıntı karşılaştırma")

# 17
Q("Diyalog tamamlama", "zor", "metin",
  "**Ali:** Can you tell me how to make popcorn?\n**Sara:** (1) ______\n**Ali:** And then?\n**Sara:** (2) ______\n**Which of the following completes the dialogue?**",
  "(1) Sure. First, heat some oil in a pot and add the corn. (2) Cover the pot and wait until the popping stops.",
  [("(1) Sure. First, heat some oil in a pot and add the corn. (2) I bought popcorn at the cinema.", "(2) Adım değil."),
   ("(1) No, I don't like it. (2) Cover the pot and wait until the popping stops.", "(1) reddedip anlatmaya devam çelişir."),
   ("(1) Sure. First, heat some oil in a pot and add the corn. (2) Popcorn is very popular in the USA.", "(2) Bilgi; adım değil.")],
  "Her yanıt sürecin bir adımını vermeli.", "'And then?' bir sonraki adımı ister.", "Adım – adım.", g=None, beceri="süreç diyalogu", uzun=True)

# 18
Q("Olumsuz kök", "orta", "metin",
  "Listen to (read) the tips.\n\"Before you start cooking, wash your hands. Read the whole recipe first. Prepare all the ingredients. Never leave the kitchen when the oven is on.\"\n**Which tip is NOT mentioned?**",
  "Use a sharp knife for vegetables.",
  [("Wash your hands.", "Var."), ("Read the recipe first.", "Var."), ("Don't leave the kitchen when the oven is on.", "Var.")],
  "Listedeki her öneri metinle karşılaştırılır.", "Bıçak önerisi yok.", "Bıçak.", kt="olumsuz", g=None, beceri="ayrıntı")

# 19
Q("Konuşma · sonraki adım", "zor", "resim",
  "Listen to (read) Mum.\n\"OK, the cake is in the oven. It needs forty minutes. While we wait, let's wash the bowls and spoons.\"\n**What will they do next?**",
  "They will clean the things they used.",
  [("They will take the cake out of the oven.", "40 dakika beklenecek."), ("They will buy more flour.", "Söylenmiyor."), ("They will eat the cake immediately.", "Pişmedi.")],
  "Beklerken yapılacak iş.", "Kâse ve kaşıkları yıkamak.", "Temizlik.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("anne", "yan_gosteren", 0.35, 0.9), ("zeynep", "yan_duz", 0.7, 0.9, True)], nesneler=[("saat_duvar", 0.15, 0.25, 0.12, "merkez")])),
  cizim="Mutfakta anne ve Zeynep; duvar saati.", beceri="sonraki adım")

# 20
Q("Başlık", "orta", "metin",
  "Listen to (read).\n\"You need a big pot, some water, a cup of lentils, an onion, a carrot and some spices. Boil everything for thirty minutes, then blend it until it's smooth. Serve it hot with lemon.\"\n**What is the best title for this description?**",
  "How to Make Lentil Soup",
  [("My Favourite Restaurant", "Restoran yok."), ("Healthy Carrots", "Ayrıntı."), ("A Trip to the Market", "Pazar yok.")],
  "Başlık sürecin bütününü verir.", "Mercimek, haşlama, blender, sıcak servis.", "Mercimek çorbası.", g=None, beceri="başlık")

# E8.3.SP1 · 20 soru (bir süreci basitçe betimleme).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())

import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
# 1
Q("Adımlar → anlatım", "kolay", "resim",
  "Look at the steps. Mert is describing how he makes a cheese sandwich.\n**Which description matches the pictures?**",
  "First, I take two slices of bread. Then I put some butter and cheese on one slice. Finally, I add tomatoes and close it.",
  [("First, I put cheese in the oven. Then I add bread.", "Fırın yok; sıra yanlış."), ("First, I add tomatoes. Then I take the bread.", "Sıra ters."),
   ("I buy a sandwich from the canteen.", "Yapım anlatılmıyor.")],
  "Görsel sırası = anlatım sırası.", "1 ekmek, 2 tereyağı, 3 peynir, 4 sandviç.", "Doğru anlatım.",
  g=lambda n: adimlar(n, ["ekmek", "tereyagi_paket", "peynir_dilim", "sandvic"], adlar=("bread", "butter", "cheese", "tomato & close"), kisi=("emre", "on_gosteren")),
  cizim="Sandviç adımları; Mert.", beceri="görselden süreç anlatma", uzun=True)

# 2
Q("Bağlaç", "kolay", "metin",
  "\"______ you boil the water, put the tea leaves in the teapot.\"\n**Which word completes the description?**",
  "After",
  [("Because", "Neden değil."), ("But", "Zıtlık yok."), ("Or", "Seçenek değil.")],
  "Zaman sırası: 'After + yan cümle'.", "Önce su kaynar, sonra çay.", "After.", g=None, beceri="sıralama bağlacı")

# 3
Q("Eksik adım", "orta", "resim",
  "Defne is explaining how to make popcorn. Look at the steps; step 3 is missing.\n\"Step 1: Heat some oil in a pot. Step 2: Add the corn. Step 3: ______. Step 4: Put the popcorn in a bowl and add salt.\"\n**What should Defne say for step 3?**",
  "Cover the pot and wait until the popping stops.",
  [("Wash the corn in cold water.", "Yağa konduktan sonra yıkanmaz."), ("Eat the popcorn with your friends.", "Son adımdan sonra."), ("Buy some corn from the market.", "1. adımdan önce.")],
  "Adımlar arasındaki mantıksal geçiş.", "Yağ → mısır → ? → kâse + tuz.", "Kapak kapatıp beklemek.",
  g=lambda n: O8.adim_misir(GD, n),
  cizim="Patlamış mısır adımları; 3. boş.", beceri="eksik adımı anlatma")

# 4
Q("Görsel seçenek", "orta", "resim",
  "Ayşe says: \"To make this, you need a big pot. You put lentils, an onion and a carrot in water and boil them for half an hour. Then you blend them and serve it hot with lemon.\"\n**Which picture shows what Ayşe is describing?**",
  "A",
  [("B", "Salata pişirilmez."), ("C", "Kek fırında yapılır."), ("D", "Makarna; mercimek değil.")],
  "Malzeme ve yöntem → çorba.", "Mercimek, haşlama, blender, limon.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_salon", nesneler=[("corba_kase", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("salata", 0.5, 0.75, 0.35)]),
      dict(bg="ap_salon", nesneler=[("kek", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("makarna_kase", 0.5, 0.75, 0.35)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: çorba, salata, kek, makarna.", beceri="anlatımla ürün")

# 5
Q("Hata bulma", "orta", "metin",
  "Kerem describes how to make a fruit salad.\n(I) First, wash the fruit carefully. (II) Next, peel and chop it into small pieces. (III) After that, fry the fruit in hot oil. (IV) Finally, put it in a bowl and add some yoghurt.\n**Which step is NOT logical?**",
  "III",
  [("I", "Mantıklı."), ("II", "Mantıklı."), ("IV", "Mantıklı.")],
  "Meyve salatası kızartılmaz.", "III: kızartma.", "III.", kt="olumsuz", g=None, beceri="süreç mantığı")

# 6
Q("Grafik → anlatım", "orta", "grafik",
  "The graph shows the amounts Grandma uses for her cookie recipe.\n**Which description is correct?**",
  "We need 300 grams of flour, 150 grams of butter and 100 grams of sugar.",
  [("We need 300 grams of sugar and 100 grams of flour.", "Ters."), ("We need the same amount of butter and sugar.", "150 ve 100."), ("We need 150 grams of flour.", "Un 300.")],
  "Çubuk değerleri anlatıma aktarılır.", "un 300, tereyağı 150, şeker 100.", "Doğru miktarlar.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [300, 150, 100], ["ekmek", "tereyagi_paket", "kup_seker"], 320, 8, adlar=["flour (g)", "butter (g)", "sugar (g)"]),
  cizim="Kurabiye malzeme grafiği.", beceri="miktar anlatma")

# 7
Q("Edilgen yapı", "zor", "metin",
  "Our teacher is describing how chocolate is made.\n\"First, cocoa beans ______ from the trees. Then they ______ in the sun.\"\n**Which pair completes the description?**",
  "are picked – are dried",
  [("pick – dry", "Etken; özne çekirdek."), ("are picking – are drying", "Süreç edilgen."), ("picked – dried", "Yardımcı fiil eksik.")],
  "Süreç anlatımında edilgen: are + V3.", "Çekirdekler toplanır, kurutulur.", "are picked – are dried.", g=None, beceri="edilgen süreç")

# 8
Q("Sahne · ilk adım", "kolay", "resim",
  "Look at the picture. Can's mum is starting to make soup. She describes the first step.\n**What does she say?**",
  "First, I wash and chop the vegetables.",
  [("Finally, I serve the soup hot.", "İlk adım değil."), ("I bought a new pot last year.", "Süreç değil."), ("Soup is my favourite food.", "Beğeni.")],
  "İlk adım + sebzeler.", "Tezgâhta sebzeler.", "Sebzeleri yıkayıp doğramak.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("can", "yan_duz", 0.25, 0.9), ("anne", "yan_gosteren", 0.6, 0.9)], nesneler=[("sebze_tabak", 0.85, 0.58, 0.13)])),
  cizim="Mutfakta Can, annesi; tezgâhta sebzeler.", beceri="ilk adım")

# 9
Q("Sıralama", "orta", "metin",
  "Put Zeynep's description of making ayran in order.\na) Then, add some cold water and a little salt.\nb) Finally, pour it into glasses and serve it cold.\nc) First, put two cups of yoghurt in a jug.\nd) Next, whisk it until it is foamy.\n**Which is the correct order?**",
  "c – a – d – b",
  [("a – c – d – b", "'First' başta."), ("c – d – a – b", "Su eklenmeden çırpılmaz."), ("c – a – b – d", "'Finally' sonda.")],
  "Sıralama sözcükleri.", "First → Then → Next → Finally.", "c – a – d – b.", g=None, beceri="süreç sırası")

# 10
Q("Mesaj · tarif", "orta", "resim",
  "Read Elif's message to Ali.\n**Which of the following is correct about her description?**",
  "She bakes the potatoes for forty minutes.",
  [("She fries the potatoes in oil.", "Fırında pişiriyor."), ("She doesn't use any salt.", "Tuz ekliyor."), ("She boils the potatoes first.", "Haşlama yok.")],
  "Mesajdaki adımlar okunur.", "Kes, yağ+tuz ekle, 40 dk fırın.", "40 dakika fırın.",
  g=lambda n: sohbet_genis(n, "elif", "ali", [("sol", "My oven potatoes are easy! Cut the potatoes into pieces."), ("sol", "Add some olive oil, salt and pepper."), ("sol", "Bake them for forty minutes. That's it!"), ("sag", "Thanks, Elif!")]),
  cizim="Elif'in tarif mesajı.", beceri="tarif anlatımı")

# 11
Q("Panel · anlatım", "zor", "resim",
  "Look at pictures I–III. Yusuf describes how he grows a plant.\n**Which description is correct?**",
  "First, I fill a pot with soil. Then I plant the seed. Finally, I water it.",
  [("First, I water the plant. Then I buy a pot.", "Sıra yanlış."), ("First, I plant the seed. Then I fill a pot with soil.", "Sıra ters."), ("I buy apples from the market.", "Süreç değil.")],
  "Panel sırası.", "I saksı, II tohum, III sulama.", "Doğru anlatım.",
  g=lambda n: adimlar(n, ["saksi_bos", "tohum_cimlenme", "sulama_kabi"], adlar=("I", "II", "III"), W=1400, H=900),
  cizim="Fidan dikme adımları.", beceri="süreç anlatma", uzun=True)

# 12
Q("Emir kipi", "kolay", "metin",
  "Look at the picture. Ece is giving instructions for making tea.\n**Which sentence is correct for her description?**",
  "Pour the boiling water into the teapot.",
  [("Pours the boiling water into the teapot.", "Emir kipi yalın fiil."), ("To pour the boiling water into the teapot.", "Emir değil."), ("Pouring the boiling water into the teapot.", "Emir değil.")],
  "Talimat: yalın fiil.", "Emir kipi.", "Pour…",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("ece", "on_gosteren", 0.3, 0.9)], nesneler=[("cay_takimi", 0.68, 0.62, 0.18)])), cizim="Mutfakta Ece ve çaydanlık.", beceri="emir kipi")

# 13
Q("Uygun olmayan", "orta", "resim",
  "Look at the picture. Mum is describing how she makes pizza.\n**Which sentence does NOT belong in her description?**",
  "My favourite colour is red.",
  [("First, I prepare the dough.", "Uygun."), ("Then I add tomato sauce and cheese.", "Uygun."), ("Finally, I bake it for fifteen minutes.", "Uygun.")],
  "Süreç birliği.", "Mutfakta anne; masada pizza.", "İlgisiz cümle.", kt="olumsuz",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("anne", "yan_gosteren", 0.3, 0.9)], nesneler=[("pizza", 0.68, 0.6, 0.15), ("peynir_dilim", 0.85, 0.6, 0.08)])),
  cizim="Mutfakta anne ve pizza.", beceri="paragraf birliği")

# 14
Q("Miktar", "orta", "resim",
  "Look at the ingredients for pancakes. Kerem describes them.\n**Which sentence is correct?**",
  "We need two eggs, a glass of milk and some flour.",
  [("We need four eggs and two glasses of milk.", "Miktarlar farklı."), ("We need some cheese and tomatoes.", "Peynir/domates yok."), ("We need a lot of sugar and salt.", "Görselde yok.")],
  "Görseldeki malzeme ve miktar.", "2 yumurta, 1 bardak süt, un.", "Doğru cümle.",
  g=lambda n: adimlar(n, ["yumurta_ikili", "sut_bardak", "ekmek"], adlar=("2 eggs", "1 glass of milk", "flour"), W=1400, H=900),
  cizim="Krep malzemeleri.", beceri="malzeme anlatma")

# 15
Q("Uzun şıklı · en iyi anlatım", "zor", "metin",
  "**Which is the clearest description of how to make lemonade?**",
  "First, squeeze four lemons. Next, add a litre of water and some sugar. Then stir it well. Finally, add ice and serve.",
  [("Lemonade is my favourite drink, and I drink it every summer with my friends.", "Süreç yok."),
   ("Add ice. Squeeze lemons. Stir. Add water.", "Sıra karışık, bağlaç yok."),
   ("You need lemons, but I don't remember the rest of the recipe.", "Eksik.")],
  "Net süreç: sıralı adım + bağlaç.", "Dört anlatım.", "Doğru anlatım.", g=None, beceri="açık anlatım", uzun=True)

# 16
Q("Sahne · süreç", "orta", "resim",
  "Look at the picture. Grandpa describes what he does with the olives in November.\n**Which sentence fits the picture?**",
  "We pick the olives from the trees and put them in baskets.",
  [("We plant olive trees in the desert.", "Çöl yok."), ("We fry the olives in a pan.", "Mutfak yok."), ("We buy olives from the supermarket.", "Bahçede topluyor.")],
  "Görseldeki eylem.", "Dede ağacın yanında, sepet.", "Zeytin toplama.",
  g=lambda n: sahne(n, dict(bg="ap_koy", kisiler=[("dede", "yan_gosteren", 0.4, 0.9)], nesneler=[("zeytin", 0.7, 0.45, 0.15, "merkez"), ("sepet", 0.78, 0.92, 0.15)])),
  cizim="Köyde zeytin ve sepetle dede.", beceri="süreç betimleme")

# 17
Q("Bağlaç seti", "orta", "metin",
  "\"______, crack the eggs. ______, add salt and pepper. ______, cook them in a pan.\"\n**Which words complete the description?**",
  "First – Then – Finally",
  [("Finally – Then – First", "Ters."), ("Then – First – Finally", "Sıra yanlış."), ("Because – So – But", "Sıralama değil.")],
  "Sıralama sözcükleri.", "Kırma → baharat → pişirme.", "First – Then – Finally.", g=None, beceri="sıralama sözcükleri")

# 18
Q("Süre", "kolay", "resim",
  "Look at the picture. Selin is explaining the cake recipe.\n\"Put the cake in the oven and bake it for ______.\"\n**Which completes her sentence?**",
  "forty minutes",
  [("four minutes", "Saat 40 dakikayı gösteriyor."), ("four hours", "Çok uzun."), ("forty seconds", "Çok kısa.")],
  "Görseldeki süre.", "Zamanlayıcı 40 dakika.", "40 dakika.",
  g=lambda n: adimlar(n, ["kek", "kum_saati"], adlar=("cake", "40 min"), W=1400, H=900),
  cizim="Kek ve 40 dk.", beceri="süre anlatma")

# 19
Q("Öncüllü", "orta", "metin",
  "Arda describes how he makes a smoothie: \"I put a banana, some strawberries and a glass of milk in the blender. I don't add sugar because the fruit is sweet. I blend it for one minute.\"\nI. Arda uses two kinds of fruit.\nII. He adds sugar to make it sweet.\nIII. He blends it for one minute.\n**Which of the statements above are true?**",
  "I and III",
  [("Only I", "III de doğru."), ("I and II", "Şeker yok."), ("II and III", "II yanlış.")],
  "Öncüller tek tek kontrol edilir.", "Muz + çilek; şeker yok; 1 dakika.", "I ve III.", g=None, beceri="ayrıntı")

# 20
Q("Başlık", "kolay", "metin",
  "Ahmet gives a short talk: \"You need flour, water, salt and yeast. Mix them and leave the dough for two hours. Then shape it and bake it at 220 degrees.\"\n**What is the best title for his talk?**",
  "How to Make Bread",
  [("How to Grow Wheat", "Tarla yok."), ("My Favourite Restaurant", "İlgisiz."), ("Healthy Breakfast Ideas", "Genel.")],
  "Başlık sürecin ürünü.", "Un, maya, hamur, fırın.", "Ekmek yapımı.", g=None, beceri="başlık")

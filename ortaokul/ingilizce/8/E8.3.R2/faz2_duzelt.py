# E8.3.R2 · 2. aşama
from kart8 import *
from faz2 import sec, govde

G = lambda no: govde("E8.3.R2", "Test", no)

T = {
 1: dict(kok="Elif finds a note from her sister on the kitchen counter before breakfast.\n\n**What does 'peel' in the note probably mean?**",
         g=lambda GD, n: sayfa(GD, n, "Healthy breakfast tip", "Peel the banana and throw the skin in the bin. Then slice the fruit and put it in your yoghurt.", tarih="from Ayşe", tur="not", W=1100, kenar_ikon="muz"),
         cizim="Mutfak notu: muzu soy, kabuğu çöpe at, dilimle, yoğurda koy.", uyaran="belge"),
 2: dict(kok="When Can comes home from school, he sees a note from his mum on the fridge.\n\n**What does 'leftovers' in Mum's note mean?**",
         g=lambda GD, n: sayfa(GD, n, "Lunch for Can", "There are some leftovers from last night's dinner in the fridge. Heat them up in the microwave for lunch!", tarih="Mum's note", tur="not", W=1100, kenar_ikon="makarna_kase"),
         cizim="Buzdolabı notu: dünkü akşam yemeğinden artanlar buzdolabında, mikrodalgada ısıt.", uyaran="belge"),
 3: dict(kok="The last step of a rice pudding recipe in a cookbook says:\n" + G(3) + "\n\n**Which of the statements are true according to the recipe?**"),
 4: dict(kok="Grandma's instructions for Turkish tea are on a card in the kitchen:\n" + G(4) + "\n\n**Which of the pictures A–D shows a 'kettle'?**"),
 5: dict(kok="A soup recipe on a cooking website has this tip:\n" + G(5) + "\n\n**Which word is closest in meaning to 'stir' in the tip?**"),
 6: dict(kok="The cooking club made a step card for homemade pizza, and the first step has a new word.\n\n**What does 'grate' on the step card mean?**",
         g=lambda GD, n: akis(GD, n, ["Step 1: grate the cheese", "Step 2: spread it on the pizza dough", "Step 3: bake"], baslik="Homemade pizza", ikonlar=["peynir_dilim", "pizza", "firin_kurek"], renk="turuncu", boy=34, W=1100),
         cizim="Pizza adım kartı: peyniri rendele, hamura yay, pişir.", uyaran="şema"),
 7: dict(kok="At the market, a seller warns a customer about his strawberries:\n" + G(7) + "\n\n**What does 'ripe' mean in the seller's words?**"),
 8: dict(kok="A health poster in the school canteen says: \"Perishable foods go bad quickly, so keep them in the fridge.\" The table on the poster shows which foods are perishable.\n\n**Which pair is perishable, according to the poster?**",
         g=lambda GD, n: tablo(GD, n, "Is it perishable?", ["", "milk", "chicken", "rice", "sugar"], [["perishable", "OK", "OK", "X", "X"], ["keep in the fridge", "OK", "OK", "X", "X"]], renk="mavi", ilk_gen=0.3, H=560),
         cizim="Bozulabilir gıda tablosu: süt ve tavuk evet, pirinç ve şeker hayır.", uyaran="tablo"),
 9: dict(kok="Zeynep writes about her grandma in her English notebook and adds a picture of her:\n" + G(9) + "\n\n**What is an 'apron', according to the text and the picture?**"),
 10: dict(kok="A pasta sauce recipe on a jar label says:\n" + G(10) + "\n\n**What does 'simmer' mean on the label?**"),
 11: dict(kok="At the supermarket, Mum asks Kerem to check the label on a milk carton.\n\n**What does 'expiry date' on the label mean?**",
          g=lambda GD, n: afis(GD, n, "FRESH MILK", [(None, "1 litre · full fat"), (None, "Keep in the fridge."), (None, "Expiry date: 20 March"), (None, "Do not drink after this date!")], renk="lacivert", kenar="kagit", ikonlar=["sut_bardak"], W=1100, H=760),
          cizim="Süt kutusu etiketi: buzdolabında sakla, son kullanma 20 Mart, bu tarihten sonra içme.", uyaran="belge"),
 12: dict(kok="Ali sends a message to his mum on his way home from football practice.\n\n**What does 'starving' mean in Ali's message?**",
          g=lambda GD, n: telefon(GD, n, "Mum", [("sag", "Mum, I'm starving! I haven't eaten anything since breakfast.", "18:30"), ("sol", "Dinner is almost ready. Wash your hands!", "18:32")], avatar_ad="anne", gen=0.94, W=800),
          cizim="Ali–anne telefon sohbeti: 'kahvaltıdan beri bir şey yemedim'.", uyaran="ekran"),
 13: dict(kok="A rice recipe in a cookbook has this tip:\n" + G(13) + "\n\n**Which of the following is NOT a correct guess about the words in the tip?**"),
 14: dict(kok="Class 8/D wrote about their food-tasting day: " + G(14) + " The graph shows the votes for 'delicious'.\n\n**Which dish do the students find 'bland', according to the text and the graph?**",
          g=lambda GD, n: cubuk(GD, n, "Food-tasting day · 'delicious' votes", ["lemon cake", "chicken pasta", "fruit salad", "spinach soup"], [16, 10, 8, 2], 18, 2, ikonlar=["i:kek", "i:makarna_kase", "i:meyve_sepeti", "i:corba_kase"], renk="yesil"),
          cizim="Başlıklı oylama grafiği: lemon cake 16, chicken pasta 10, fruit salad 8, spinach soup 2.", uyaran="grafik"),
 15: dict(kok="A travel guide explains how baklava is made:\n\"Baklava is made with very thin <u>layers</u> of dough. Cooks brush each layer with melted butter, add <u>crushed</u> walnuts, and then pour sweet <u>syrup</u> over it after baking.\"\n\n**What do the underlined words probably mean?**"),
 16: dict(kok="Mum took two photos of the same loaf of bread for Defne's science project:\n" + G(16) + "\n\n**What does 'stale' mean in Defne's project?**"),
 17: dict(kok="Can wants to help in the kitchen, and Dad gives him a warning:\n" + G(17) + "\n\n**What does 'slice' mean in Dad's warning?**"),
 18: dict(kok="Defne writes a post on her family blog every autumn.\n\n**What are 'pickles', according to Defne's blog post?**",
          g=lambda GD, n: sayfa(GD, n, "Pickle time again!", "Every autumn, my family makes pickles. We put cucumbers and peppers in jars with salty water and vinegar, then wait for two weeks. In winter, we eat them with our meals.",
                                tarih="Defne's family blog · October", tur="blog", W=1100, kenar_ikon="bal_kavanoz"),
          cizim="Defne'nin aile blogu: sonbaharda salatalık ve biber kavanozda tuzlu su ve sirkeyle turşu.", uyaran="belge"),
 19: dict(kok="A poster in the school cooking room gives advice to young cooks:\n" + G(19) + "\n\n**What does 'gather' mean on the poster?**"),
 20: dict(kok="Selin tells her friend about last night's dinner:\n" + G(20) + "\n\n**What does 'diluted' probably mean in Selin's sentence?**"),
}

O = {
 1: dict(kok="There is a note on the kitchen wall for the students of a cooking course.",
         g=lambda GD, n: sayfa(GD, n, "Cooking course · tip of the day", "When the pasta is ready, drain it: pour the pasta and hot water into a colander. The water goes out through the small holes, and the pasta stays inside.",
                               tarih="Chef Ahmet", tur="not", W=1100, kenar_ikon="makarna_kase"),
         cizim="Mutfak duvarındaki not: makarnayı süzgeçle süz, su deliklerden çıkar.", uyaran="belge"),
 2: dict(kok="A food magazine introduces a traditional Turkish dish:\n" + govde("E8.3.R2", "OYSS", 2)),
 3: dict(kok="After a birthday party, Zeynep sends some messages to Ayşe.",
         g=lambda GD, n: telefon(GD, n, "Zeynep", [("sol", "Your mum's carrot cake was scrumptious!", "21:05"), ("sol", "I ate three pieces. Can I have the recipe?", "21:05"), ("sag", "Haha, I'll ask her tonight!", "21:08")], avatar_ad="zeynep", gen=0.94, W=850),
         cizim="Zeynep–Ayşe telefon sohbeti: havuçlu kek 'scrumptious', üç dilim yedim.", uyaran="ekran"),
 4: dict(kok="A science worksheet about food has two pictures and a short text:\n" + govde("E8.3.R2", "OYSS", 4)),
 5: dict(kok="A school poster gives tips about food waste:\n" + govde("E8.3.R2", "OYSS", 5)),
}

# E8.3.SI1 · 20 soru (bir sürecin nasıl yapıldığı hakkında soru sorma ve yanıtlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]

# 1
Q("K2 En uygun yanıt", "kolay", "resim",
  "Zeynep sends a message to her grandma.\n**What is Grandma's best answer?**",
  "First, you need flour, sugar, eggs and butter.",
  [("I made it yesterday.", "Nasıl yapıldığı sorulmuş."), ("Yes, it is delicious.", "'How' sorusuna Yes ile yanıt verilmez."), ("It's in the fridge.", "Yer bildiriyor.")],
  "'How do you make…?' → malzeme/adım.", "Kurabiye tarifi soruluyor.", "Malzemelerle başlar.",
  g=lambda n: sohbet_genis(n, "zeynep", "nine", [("sol", "These cookies are delicious! How do you make them, Grandma?"), ("sag", "?")]),
  cizim="Mutfakta Zeynep ve nine; kurabiyeler.", beceri="süreç sorusuna yanıt")

# 2
Q("K2 En uygun soru", "kolay", "resim",
  "Kerem is messaging his dad.\n**Which question does Kerem ask in the second message?**",
  "How long do I cook the pasta?",
  [("What do you need for pasta?", "Yanıt süre bildiriyor."), ("Do you like pasta?", "Yanıt Yes/No değil."), ("Where is the pasta?", "Yanıt yer değil.")],
  "Yanıt süre → 'How long…?'", "Baba: 'For about ten minutes.'", "Süre sorusu.",
  g=lambda n: sohbet_genis(n, "kerem", "baba", [("sol", "Dad, I'm cooking pasta for dinner."), ("sol", "?"), ("sag", "For about ten minutes. Then drain the water.")]),
  cizim="Kerem, babası ve makarna.", beceri="süre sorusu")

# 3
Q("Sıralama", "orta", "resim",
  "Ali and Ece are messaging. The first and the last messages are given. Put a–d in order.\na) Sure! You need flour, milk, eggs and a little salt.\nb) OK, I've mixed everything. How do I cook them?\nc) Mix them all in a bowl.\nd) Then what?\n**Which is the correct order?**",
  "a – d – c – b",
  [("a – b – c – d", "Pişirme sorusu karıştırmadan önce olmaz."), ("c – a – d – b", "Malzemeler önce."), ("a – c – d – b", "'Then what?' karıştırmadan önce gelmeli.")],
  "Malzeme → 'Then what?' → adım → pişirme sorusu.", "İlk: 'Can you tell me how to make pancakes?' Son: 'Fry them in a hot pan.'", "a – d – c – b.",
  g=lambda n: sohbet_genis(n, "ali", "ece", [("sol", "Can you tell me how to make pancakes?"), ("sag", "......"), ("sol", "......"), ("sag", "......"), ("sol", "......"), ("sag", "Fry them in a hot pan for a minute on each side.")]),
  cizim="Ali–Ece mesajları.", beceri="süreç diyalogu sıralama")

# 4
Q("Adımlar · soru-yanıt", "orta", "resim",
  "Look at the steps for making a tomato salad.\n**Yusuf:** What do I do after I wash the tomatoes?\n**What is the best answer?**",
  "You chop them into small pieces.",
  [("You wash them again.", "Yıkama yapıldı."), ("You eat the salad.", "Son adım değil."), ("You buy some tomatoes.", "Yıkamadan önce.")],
  "Adım 2'den sonra adım 3.", "1 al, 2 yıka, 3 doğra, 4 yağ ekle.", "Doğramak.",
  g=lambda n: adimlar(n, ["alisveris_sepeti", "musluk_lavabo_acik", None, "zeytinyagi_sise"], adlar=("buy", "wash", "?", "add oil"), kisi=("yusuf", "on_gosteren")),
  cizim="Domates salatası adımları; 3. adım ?", beceri="sonraki adım sorusu")

# 5
Q("Uygunsuz yanıt", "orta", "resim",
  "Look at Defne's question to Can.\n**Which answer is NOT suitable?**",
  "I usually have breakfast at seven.",
  [("Boil some water, put a tea bag in a cup and pour the water.", "Uygun."), ("It's easy. You need hot water and some tea leaves.", "Uygun."), ("First, boil the water in a kettle.", "Uygun.")],
  "'How do you make tea?' süreç yanıtı ister.", "Soru: 'How do you make tea?'", "Rutin yanıtı uygun değil.", kt="olumsuz",
  g=lambda n: sohbet_genis(n, "defne", "can", [("sol", "How do you make tea, Can?"), ("sag", "?")]), cizim="Defne'nin sorusu.", beceri="süreç yanıtı")

# 6
Q("Grafikli", "orta", "grafik",
  "Elif asked her classmates: \"What do you put in your sandwich?\"\n**Teacher:** What is the most popular ingredient, Elif?\n**Which answer is correct according to the graph?**",
  "Cheese. Fourteen students put it in their sandwich.",
  [("Tomato. Most students like it.", "Domates 9."), ("Olives. Nobody likes them.", "Zeytin 3."), ("Butter and cheese are equally popular.", "Tereyağı 6, peynir 14.")],
  "En yüksek çubuk.", "peynir 14, domates 9, tereyağı 6, zeytin 3.", "Peynir.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [14, 9, 6, 3], ["peynir_dilim", "sebze_tabak", "tereyagi_paket", "zeytin"], 15, 15, adlar=["cheese", "tomato", "butter", "olives"]),
  cizim="Sandviç malzemesi grafiği.", beceri="grafikle yanıt")

# 7
Q("Çoklu boşluk", "orta", "resim",
  "Emre is helping his mum.\n**Emre:** (1) ______\n**Mum:** Two cups of rice and four cups of water.\n**Emre:** (2) ______\n**Mum:** About twenty minutes.\n**Which of the following completes the dialogue?**",
  "(1) How much rice and water do we need? (2) How long does it take?",
  [("(1) How much rice and water do we need? (2) When do we eat?", "(2) Süre yanıtı: 'How long'."), ("(1) Do we need rice? (2) How long does it take?", "(1) Yanıt miktar bildiriyor."),
   ("(1) Where is the rice? (2) How long does it take?", "(1) Yanıt yer değil.")],
  "Her soru yanıtın türüne uymalı.", "Miktar + süre.", "How much…? / How long…?",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("emre", "yan_duz", 0.3, 0.9), ("anne", "yan_gosteren", 0.7, 0.9, True)], nesneler=[("pirinc_kase", 0.5, 0.68, 0.1, "merkez")])),
  cizim="Emre, annesi ve pirinç.", beceri="miktar-süre soruları", uzun=True)

# 8
Q("Öncüllü", "orta", "metin",
  "**Ayşe:** How do you make your famous lemonade?\n**Mert:** I squeeze six lemons, add a litre of cold water and some sugar. I never add ice because my sister doesn't like it.\nI. Mert uses six lemons.\nII. Mert puts ice in the lemonade.\nIII. Mert uses cold water.\n**Which of the statements above are true?**",
  "I and III",
  [("Only I", "III de doğru."), ("I and II", "Buz koymuyor."), ("II and III", "II yanlış.")],
  "Her öncül diyalogla karşılaştırılır.", "6 limon, soğuk su, buz yok.", "I ve III.", g=None, beceri="bilgi doğrulama")

# 9
Q("Tavsiye isteme", "kolay", "resim",
  "Ece's first cake is burnt. She is very sad.\n**Which question should Ece ask her mum?**",
  "What did I do wrong? How long should I bake it?",
  [("Can I eat it now?", "Yanık kek; neden önemli."), ("Do you like my new dress?", "İlgisiz."), ("Where is the supermarket?", "İlgisiz.")],
  "Sorunu çözmek için süreç sorusu.", "Kek yanmış; Ece üzgün.", "Süre sorusu.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("ece", "on_uzgun", 0.35, 0.9), ("anne", "yan_duz", 0.75, 0.9, True)])),
  cizim="Üzgün Ece, annesi ve kek.", beceri="tavsiye sorusu")

# 10
Q("Tablo · konuşmacı", "orta", "resim",
  "The table shows which ingredients three people use in their omelette (✓) and which they don't (✗). (Rows from top: Ali, Elif, Kerem)\n**A:** Do you use carrots in your omelette?\n**B:** No, I don't. But I always add cheese.\n**A:** What about eggs?\n**B:** Of course! It's an omelette!\n**Who is B?**",
  "Elif",
  [("Ali", "Ali havuç kullanıyor."), ("Kerem", "Kerem peynir kullanmıyor."), ("Ali or Kerem", "Tek kişi.")],
  "Üç yanıt tabloyla eşlenir.", "Elif: havuç ✗, peynir ✓, yumurta ✓.", "Elif.",
  g=lambda n: tablo(n, ["ali", "elif", "kerem"], ["yumurta", "sebze_tabak", "peynir_dilim", "havuc"], [["tik", "tik", "tik", "tik"], ["tik", "tik", "tik", "carpi"], ["tik", "tik", "carpi", "carpi"]]),
  cizim="Omlet malzemesi tablosu.", beceri="diyalog-tablo")

# 11
Q("Panel · yanıt", "zor", "resim",
  "**Kerem:** How do you make a cheese toast?\n**Which answer matches the pictures I–IV?**",
  "Take two slices of bread and put cheese between them. Then toast it for three minutes and serve it.",
  [("Put cheese on the bread and eat it cold.", "Kızartma yok."),
   ("First, toast the bread for three minutes. Then put cheese on it.", "Peynir kızartmadan önce."),
   ("Make a cheese sandwich and keep it in the fridge.", "Kızartma yok.")],
  "Panel sırası adım sırasıdır.", "I ekmek, II peynir, III 3 dakika, IV tost.", "Doğru açıklama.",
  g=lambda n: adimlar(n, ["ekmek", "peynir_dilim", "saat_3", "sandvic"], adlar=("I bread", "II cheese", "III toast: 3 min", "IV serve")),
  cizim="Tost adımları I–III.", beceri="görselden süreç anlatma", uzun=True)

# 12
Q("Sözcük · soru", "orta", "metin",
  "**Ali:** I'm making soup. Should I ______ the vegetables before I put them in the pot?\n**Mum:** Yes, cut them into small pieces.\n**Which word completes Ali's question?**",
  "chop",
  [("boil", "Annenin yanıtı 'cut'."), ("fry", "Yanıt doğrama."), ("pour", "Sıvılar için.")],
  "Annenin yanıtı fiilin anlamını verir.", "'cut them into small pieces' = chop.", "chop.", g=None, beceri="süreç fiili")

# 13
Q("Uzun şıklı", "zor", "metin",
  "**Interviewer:** How do people make olive oil in your village?\n**Which answer explains the process most clearly?**",
  "First, we pick the olives. Then we wash them and crush them in a machine. After that, the oil is separated from the water.",
  [("We have many olive trees in our village, and they are very old.", "Süreç değil."), ("Olive oil is very healthy, so we use it every day.", "Fayda; süreç değil."),
   ("We pick the olives in November and sell them in the market.", "Yağ yapımı anlatılmıyor.")],
  "Süreç anlatımı sıralama sözcükleriyle adım verir.", "Dört yanıt.", "Adımlı yanıt.", g=None, beceri="süreç anlatma", uzun=True)

# 14
Q("Kibarlık", "kolay", "metin",
  "You want your friend to explain how to make a smoothie.\n**Which is the most polite question?**",
  "Could you tell me how to make a smoothie, please?",
  [("Tell me the smoothie now!", "Kaba."), ("Smoothie. How?", "Eksik."), ("Why do you make smoothies?", "Neden; nasıl değil.")],
  "Kibar istek: 'Could you…please?'", "İstek kalıbı.", "Kibar soru.", g=None, beceri="kibar istek")

# 15
Q("Mesaj · çıkarım", "orta", "resim",
  "Zeynep writes the first message, and Kerem answers it.\n**Which of the following is correct?**",
  "Kerem's recipe needs the oven for half an hour.",
  [("Kerem uses a frying pan.", "Fırın."), ("Zeynep explains the recipe to Kerem.", "Kerem anlatıyor."), ("The potatoes are boiled in water.", "Fırında pişiyor.")],
  "Mesajlardan bilgi çıkarılır.", "'Bake them in the oven for thirty minutes.'", "Fırında 30 dakika.",
  g=lambda n: sohbet_genis(n, "zeynep", "kerem", [("sol", "Your potatoes were delicious! How did you make them?"), ("sag", "Cut them, add olive oil and salt."), ("sag", "Then bake them in the oven for thirty minutes.")]),
  cizim="Zeynep–Kerem mesajları.", beceri="mesajdan bilgi")

# 16
Q("Eşleşme hatası", "orta", "metin",
  "**Which question–answer pair is NOT correct?**",
  "How many eggs do I need? – Mix them for two minutes.",
  [("How long do I bake it? – For forty minutes.", "Uygun."), ("What do I do next? – Add the sugar.", "Uygun."), ("Which pan should I use? – The big one.", "Uygun.")],
  "'How many' sayı ister.", "Dört çift.", "Uyumsuz çift.", kt="olumsuz", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 17
Q("Konuşma balonu", "kolay", "resim",
  "Ali and his dad are making bread. Ali has just put the dough in the tray and asks about the next step.\n**Which sentence completes Ali's speech bubble?**",
  "What should I do after I put the dough in the tray?",
  [("I don't like bread at all.", "Adım sorusu değil."), ("I bought this bread last week.", "Geçmiş; süreç değil."), ("Bread is cheap.", "Bilgi; soru değil.")],
  "Süreç içinde sonraki adımı sorma.", "Ali fırın tepsisi başında.", "Sonraki adım sorusu.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("ali", "yan_gosteren", 0.35, 0.9), ("baba", "yan_duz", 0.78, 0.9, True)], balon=[(0.44, 0.04, 0.3, 0.18, 0.38, 0.26)]),
                    ogeler=[balon(0.44, 0.04, 0.3, 0.18, "?")]),
  cizim="Mutfakta Ali ve babası.", beceri="sonraki adım")

# 18
Q("Olumsuz kök", "orta", "metin",
  "**Kerem:** How do you make Turkish coffee?\n**Ayşe:** Put one cup of cold water and a spoon of coffee in the pot. Add sugar if you like. Cook it slowly. Don't let it boil over!\n**Which of the following is NOT true?**",
  "You must always add sugar.",
  [("You need cold water.", "Doğru."), ("You cook it slowly.", "Doğru."), ("It shouldn't boil over.", "Doğru.")],
  "'if you like' isteğe bağlı.", "Şeker isteğe bağlı.", "Zorunlu değil.", kt="olumsuz", g=None, beceri="ayrıntı")

# 19
Q("Diyalog tamamlama", "zor", "metin",
  "**Elif:** I want to make a fruit salad. Any ideas?\n**Yusuf:** (1) ______\n**Elif:** Great! Do I need to cook anything?\n**Yusuf:** (2) ______\n**Which of the following completes the dialogue?**",
  "(1) Use bananas, apples and strawberries. (2) No, just wash and cut the fruit.",
  [("(1) Use bananas, apples and strawberries. (2) Yes, fry them for ten minutes.", "(2) Meyve salatası pişirilmez."),
   ("(1) I don't like fruit. (2) No, just wash and cut the fruit.", "(1) 'Great!' tepkisiyle çelişir."),
   ("(1) Use bananas, apples and strawberries. (2) I ate one yesterday.", "(2) Soruya yanıt değil.")],
  "Boşluklar önceki ve sonraki replikle uyumlu.", "Öneri + pişirme sorusuna yanıt.", "Uyumlu yanıtlar.", g=None, beceri="süreç bilgisi paylaşımı", uzun=True)

# 20
Q("Fikir paylaşma", "orta", "metin",
  "**Ece:** I think homemade bread is better than bread from the shop. What do you think?\n**Which answer exchanges an idea with a reason?**",
  "I agree, because it is fresh and has no chemicals.",
  [("I buy bread every morning.", "Rutin; görüş yok."), ("Bread is made from flour.", "Bilgi; görüş yok."), ("What time is it?", "İlgisiz.")],
  "Görüş + gerekçe.", "'What do you think?'", "Görüş + neden.", g=None, beceri="fikir paylaşma")

# E8.3.R1 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Read the recipe card.",
  [p("a", "What does the recipe make?", "Pancakes.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Write the FOUR steps in short phrases.", "mix flour, milk and eggs / heat the pan / pour the mixture / cook each side for a minute", 4,
     "Dört adım doğru sırada: 4 puan.", "Her doğru adım 1 puan.", "Yok: 0 puan."),
   p("c", "What can you serve them with?", "Honey or jam.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan.")],
  "Tarif kartını anlama.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[]), (0.18, 0.08, 0.64, 0.5),
                   "PANCAKES. Mix a cup of flour, a cup of milk and two eggs. Heat a little butter in a pan. Pour some of the mixture into the pan. Cook each side for one minute. Serve with honey or jam."),
  cizim="Mutfakta krep tarif kartı.", beceri="tarif okuma")

O("orta", "metin", "Read the text.\n\"How does chocolate get to your hands? Cocoa trees grow in hot countries. Farmers pick the cocoa pods and take out the beans. The beans are dried in the sun for a week. Then they are sent to factories, where they are roasted and turned into chocolate.\"",
  [p("a", "What is the text mainly about?", "How chocolate is made.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Where do cocoa trees grow?", "In hot countries.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "Put the process in order: roast the beans / pick the pods / dry the beans.", "pick the pods → dry the beans → roast the beans", 2, "Doğru sıra: 2 puan.", "Bir hata: 1 puan.", "Yanlış: 0 puan."),
   p("d", "Find TWO passive verbs in the text.", "are dried, are sent, are roasted", 1, "İki doğru: 1 puan.", "—", "Yok: 0 puan.")],
  "Süreç metninin genel anlamı.", beceri="ana fikir + sıra")

O("orta", "resim", "Read the messages between Kerem and Yusuf.",
  [p("a", "What is Kerem making?", "A fruit smoothie.", 1, "Doğru: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Which step is missing in Kerem's recipe, according to Yusuf?", "Adding honey.", 2, "Doğru adım: 2 puan.", "Kısmen doğru: 1 puan.", "Yanlış: 0 puan."),
   p("c", "Rewrite Kerem's process with the missing step and sequence words.", "First, cut the banana. Then add milk. After that, add honey. Finally, blend it.", 2, "Tam ve sıralı: 2 puan.", "Eksik: 1 puan.", "Yok: 0 puan.")],
  "Mesaj ve görsel adımları karşılaştırma.",
  g=lambda n: U.sohbet_genis(n, "kerem", "yusuf", [("sol", "My smoothie recipe: cut a banana and put it in the blender."), ("sol", "Add a glass of milk."), ("sol", "Blend it for one minute. Done!"), ("sag", "Didn't your mum say to add honey too?")]),
  cizim="Kerem–Yusuf mesajları.", beceri="eksik adım")

O("zor", "resim", "Read the text and look at the graph.\n\"In our class survey, most students said they help in the kitchen by setting the table. Fewer students wash the dishes. Only a few students cook.\"",
  [p("a", "Does the graph match the text? Explain with numbers.", "Yes. Setting the table 15, washing dishes 9, cooking 4.", 2, "Evet + sayılar: 2 puan.", "Yalnız evet: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write ONE sentence comparing two bars.", "More students set the table than wash the dishes.", 1, "Doğru karşılaştırma: 1 puan.", "—", "Yanlış: 0 puan."),
   p("c", "How do you help in the kitchen? Describe the process in 2 steps.", "First, I clear the table. Then I wash the dishes.", 2, "İki adım: 2 puan.", "Bir adım: 1 puan.", "Yok: 0 puan.")],
  "Metin-grafik uyumu.",
  g=lambda n: U.grafik_cubuk(f"{n:02d}", [15, 9, 4], ["catal", "musluk_lavabo_acik", "corba_kase"], 16, 16, adlar=["set the table", "wash dishes", "cook"]),
  cizim="Mutfakta yardım anketi.", beceri="grafik + metin")

O("zor", "metin", "Read the two texts.\nText A: \"Wash the rice. Fry it in butter for two minutes. Add hot water and salt. Cook on low heat for fifteen minutes.\"\nText B: \"Pick ripe tomatoes. Wash and cut them. Boil them, then put them through a sieve. Pour the sauce into jars.\"",
  [p("a", "What does each text describe?", "A: cooking rice (pilaf). B: making tomato sauce.", 2, "İki doğru: 2 puan.", "Bir doğru: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write ONE step that is similar in both processes.", "Washing the food. / Cooking with heat.", 1, "Uygun benzerlik: 1 puan.", "—", "Yok: 0 puan."),
   p("c", "Write a title for each text.", "How to Cook Rice / Homemade Tomato Sauce", 2, "İki uygun başlık: 2 puan.", "Bir başlık: 1 puan.", "Yok: 0 puan.")],
  "İki süreç metnini karşılaştırma.", beceri="karşılaştırma")

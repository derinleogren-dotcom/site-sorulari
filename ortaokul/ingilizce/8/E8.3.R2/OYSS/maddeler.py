# E8.3.R2 · 5 OYSS maddesi (TAM / KISMİ / SIFIR).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read().replace("GD,", "U.GD,").replace("K.", "U.K.").replace("etiketle(", "U.etiketle(").replace("kutu(", "U.kutu("))

O("kolay", "resim", "Read the note on the kitchen wall.",
  [p("a", "Guess the meaning of 'drain'. Write it in English or Turkish.", "remove the water / suyunu süzmek", 1, "Doğru anlam: 1 puan.", "—", "Yanlış: 0 puan."),
   p("b", "Which words in the note helped you? Write TWO.", "water, pasta, colander", 2, "İki ipucu: 2 puan.", "Bir ipucu: 1 puan.", "Yok: 0 puan."),
   p("c", "Guess the meaning of 'colander'.", "a bowl with holes / süzgeç", 2, "Doğru tahmin: 2 puan.", "Kısmen doğru: 1 puan.", "Yanlış: 0 puan.")],
  "Bağlamdan anlam tahmini.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[("makarna_kase", 0.85, 0.85, 0.15)]), (0.15, 0.06, 0.62, 0.42),
                   "When the pasta is ready, drain it: pour the pasta and hot water into a colander. The water goes out through the small holes, and the pasta stays inside."),
  cizim="Mutfakta not; makarna.", beceri="bağlamdan anlam")

O("orta", "metin", "Read the text.\n\"Mantı is a traditional Turkish dish. The dough is rolled out until it is very thin. Then it is cut into tiny squares. A small amount of minced meat is placed on each square, and the corners are pinched together.\"",
  [p("a", "Guess the meanings: 'rolled out', 'tiny', 'pinched'.", "made flat and thin / very small / pressed together with fingers", 3, "Üç doğru tahmin: 3 puan.", "Her doğru 1 puan.", "Yok: 0 puan."),
   p("b", "Write the clue for 'tiny' from the text.", "small amount / squares are small", 1, "Uygun ipucu: 1 puan.", "—", "Yok: 0 puan."),
   p("c", "Use 'tiny' in your own sentence.", "My cat has tiny paws.", 1, "Doğru kullanım: 1 puan.", "—", "Yok: 0 puan.")],
  "Çoklu sözcük tahmini.", beceri="sözcük tahmini")

O("orta", "resim", "Read the messages.",
  [p("a", "What does 'scrumptious' probably mean?", "very delicious", 2, "Doğru: 2 puan.", "'good' gibi genel: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write the clue that helped you.", "'I ate three pieces' / 'Can I have the recipe?'", 1, "Uygun ipucu: 1 puan.", "—", "Yok: 0 puan."),
   p("c", "Write a reply with a word that means the opposite.", "Really? I think it was awful!", 2, "Zıt anlamlı uygun yanıt: 2 puan.", "Yapı hatalı: 1 puan.", "Yok: 0 puan.")],
  "Mesajdan sözcük tahmini.",
  g=lambda n: U.sohbet_genis(n, "zeynep", "ayse", [("sol", "Your mum's carrot cake was scrumptious!"), ("sol", "I ate three pieces. Can I have the recipe?"), ("sag", "Haha, I'll ask her tonight!")]),
  cizim="Zeynep–Ayşe mesajları.", beceri="bağlamdan anlam")

O("zor", "resim", "Read the text and look at the pictures.\n\"Picture I shows a juicy orange. When you cut it, a lot of liquid comes out. Picture II shows a dry cracker. It has no liquid at all and breaks easily.\"",
  [p("a", "What does 'juicy' mean? What is its opposite in the text?", "full of liquid; dry", 2, "Anlam + zıt: 2 puan.", "Yalnız biri: 1 puan.", "Yanlış: 0 puan."),
   p("b", "Write TWO other foods that are juicy.", "watermelon, tomatoes", 2, "İki uygun örnek: 2 puan.", "Bir örnek: 1 puan.", "Yok: 0 puan."),
   p("c", "Guess 'cracker' from the text.", "a thin, dry biscuit", 1, "Uygun tahmin: 1 puan.", "—", "Yok: 0 puan.")],
  "Görsel + zıtlıkla anlam.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[dict(bg="ap_mutfak", nesneler=[("portakal", 0.5, 0.72, 0.3)]), dict(bg="ap_mutfak", nesneler=[("kurabiye", 0.5, 0.72, 0.3)])]), 1600, 800,
      ogeler=[bant(2, 1, 0.12, ["I", "II"])]),
  cizim="I portakal, II kraker.", beceri="zıtlıkla anlam")

O("zor", "metin", "Read the tips.\n\"Don't waste food! Store bread in a cloth bag, freeze ripe bananas for smoothies, and use leftover rice to make rice pudding. A thrifty cook throws away almost nothing.\"",
  [p("a", "Guess the meanings of 'store', 'waste' and 'thrifty'.", "keep / use badly or throw away / careful with money and food", 3, "Üç doğru: 3 puan.", "Her doğru 1 puan.", "Yok: 0 puan."),
   p("b", "Write ONE more tip for a thrifty cook.", "Make soup from old vegetables.", 2, "Uygun öneri: 2 puan.", "Kısmen: 1 puan.", "Yok: 0 puan.")],
  "Metinden sözcük tahmini ve uygulama.", beceri="sözcük + öneri")

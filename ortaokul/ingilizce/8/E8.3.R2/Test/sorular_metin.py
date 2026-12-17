# E8.3.R2 · 20 soru (metinden bilinmeyen sözcüklerin anlamını tahmin etme).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())


def kelime(n, bg, nesneler, metin, kx=(0.08, 0.06, 0.6, 0.34)):
    return ilan(n, dict(bg=bg, nesneler=nesneler), kx, metin)

# 1
Q("Bağlamdan anlam", "kolay", "resim",
  "Read the text in the picture.\n**What does 'peel' probably mean?**",
  "take the skin off",
  [("cook in water", "boil."), ("cut into two", "halve."), ("put in a bowl", "Anlam farklı.")],
  "Muz kabuğu çıkarılır, sonra yenir.", "Kabuk soyma.", "Soymak.",
  g=lambda n: kelime(n, "ap_mutfak", [("muz", 0.82, 0.85, 0.18)], "Peel the banana and throw the skin in the bin. Then slice the fruit and put it in your yoghurt."),
  cizim="Mutfakta not; muz.", beceri="bağlamdan anlam")

# 2
Q("Bağlamdan anlam", "orta", "resim",
  "Read the note on the fridge.\n**What does 'leftovers' mean?**",
  "food that is not eaten and remains after a meal",
  [("food that you buy at the market", "Anlam farklı."), ("drinks you have in the morning", "İçecek değil."), ("vegetables that grow in the garden", "Anlam farklı.")],
  "'from last night's dinner' + 'heat them up'.", "Dünden kalan yemek.", "Artık yemek.",
  g=lambda n: kelime(n, "ap_mutfak", [], "Mum's note: There are some leftovers from last night's dinner in the fridge. Heat them up in the microwave for lunch!", (0.3, 0.06, 0.6, 0.34)),
  cizim="Buzdolabında not.", beceri="bağlamdan anlam")

# 3
Q("Öncüllü", "orta", "metin",
  "\"Sprinkle some cinnamon on the rice pudding before you serve it. Just a little, because too much can make it bitter.\"\nI. 'Sprinkle' means to put small amounts on something.\nII. 'Bitter' describes a taste that is not sweet.\nIII. 'Serve' means to throw away.\n**Which of the statements above are true?**",
  "I and II",
  [("Only I", "II de doğru."), ("II and III", "III yanlış."), ("I, II and III", "III yanlış.")],
  "Bağlamdan çıkarım.", "Az miktar serpme; tat; sunmak.", "I ve II.", g=None, beceri="öncül değerlendirme")

# 4
Q("Görsel seçenek", "orta", "resim",
  "\"Fill the kettle with water and put it on the stove. When the water boils, pour it into the small teapot on top and add the tea leaves.\"\n**Which picture shows a 'kettle'?**",
  "A",
  [("B", "Kaşık."), ("C", "Çatal."), ("D", "Fırın küreği.")],
  "Su kaynatılan, üzerinde demlik olan kap.", "Çaydanlık.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_mutfak", nesneler=[("cay_takimi", 0.5, 0.75, 0.4)]), dict(bg="ap_mutfak", nesneler=[("kasik", 0.5, 0.75, 0.35)]),
      dict(bg="ap_mutfak", nesneler=[("catal", 0.5, 0.75, 0.35)]), dict(bg="ap_mutfak", nesneler=[("firin_kurek", 0.5, 0.8, 0.45)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: çaydanlık, kaşık, çatal, fırın küreği.", beceri="sözcük-görsel")

# 5
Q("Eş anlam", "kolay", "metin",
  "\"Stir the soup with a wooden spoon so it doesn't burn at the bottom of the pot.\"\n**Which word is closest in meaning to 'stir'?**",
  "mix",
  [("cut", "Kesme."), ("taste", "Tatma."), ("freeze", "Dondurma.")],
  "Kaşıkla döndürme = karıştırma.", "Dibi tutmasın diye.", "mix.", g=None, beceri="eş anlam")

# 6
Q("Adımlar · sözcük", "orta", "resim",
  "\"Step 1: Grate the cheese. Step 2: Spread it on the pizza dough. Step 3: Bake.\"\nLook at the pictures.\n**What does 'grate' mean?**",
  "cut into very small thin pieces",
  [("put into the oven", "bake."), ("make something cold", "chill."), ("pour some liquid", "pour.")],
  "Rendelenmiş peynir hamura yayılır.", "Peynir → küçük parçalar → hamur.", "Rendelemek.",
  g=lambda n: adimlar(n, ["peynir_dilim", "pizza", "firin_kurek"], adlar=("1 grate", "2 spread", "3 bake"), W=1400, H=900),
  cizim="Pizza adımları.", beceri="bağlamdan anlam")

# 7
Q("Zıt anlam", "orta", "metin",
  "\"These strawberries are ripe and sweet, but those green ones are unripe. Don't eat them yet!\"\n**What does 'ripe' mean?**",
  "ready to eat",
  [("very small", "Boyut değil."), ("very cheap", "Fiyat değil."), ("too old to eat", "Zıt değil; 'unripe' yeşil.")],
  "'unripe' yeşil ve yenmemeli → ripe = olgun.", "Tatlı vs yeşil.", "Olgun.", g=None, beceri="zıt anlamla çıkarım")

# 8
Q("Tablo · sözcük", "orta", "resim",
  "\"The table shows which ingredients are perishable (✓) and which are not (✗). Perishable foods go bad quickly, so keep them in the fridge.\" (Columns: milk, chicken, rice, sugar)\n**Which pair is perishable?**",
  "milk and chicken",
  [("rice and sugar", "✗."), ("chicken and sugar", "Şeker ✗."), ("milk and rice", "Pirinç ✗.")],
  "Tanım metinde verilmiş: çabuk bozulan.", "Süt ✓, tavuk ✓, pirinç ✗, şeker ✗.", "Süt ve tavuk.",
  g=lambda n: tablo(n, ["kerem"], ["sut_bardak", "tavuk_but", "pirinc_kase", "kup_seker"], [["tik", "tik", "carpi", "carpi"]], H=600),
  cizim="Bozulabilir gıda tablosu.", beceri="tanım bulma")

# 9
Q("Sahne · sözcük", "orta", "resim",
  "\"Grandma always wears an apron when she cooks. It keeps her clothes clean.\"\n**What is an 'apron'?**",
  "a piece of clothing you wear over your clothes in the kitchen",
  [("a big pot for soup", "Giyilmez."), ("a kind of oven", "Giyilmez."), ("a recipe book", "Giyilmez.")],
  "'wears' + 'keeps clothes clean'.", "Mutfakta nine.", "Önlük.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("nine", "yan_gosteren", 0.4, 0.9)], nesneler=[("corba_kase", 0.75, 0.62, 0.1)])),
  cizim="Mutfakta yemek yapan nine.", beceri="bağlamdan anlam")

# 10
Q("Sözcük türü", "orta", "metin",
  "\"Simmer the sauce on low heat for twenty minutes. Don't let it boil hard.\"\n**What does 'simmer' mean?**",
  "cook slowly just below boiling",
  [("cook very fast on high heat", "Zıt."), ("serve cold", "Isı var."), ("cut into pieces", "Pişirme fiili.")],
  "'low heat' + 'don't boil strongly'.", "Kısık ateş.", "Hafif ateşte pişirmek.", g=None, beceri="bağlamdan anlam")

# 11
Q("Etiket · sözcük", "orta", "resim",
  "Read the label on the milk carton.\n**What does 'expiry date' mean?**",
  "the last day the food is safe to use",
  [("the day the cow was born", "Mantıksız."), ("the price of the milk", "Fiyat değil."), ("the day the shop opens", "Mağaza değil.")],
  "'Do not drink after…'", "Son kullanma tarihi.", "Son kullanma.",
  g=lambda n: kelime(n, "ap_market", [("sut", 0.85, 0.88, 0.15)], "FRESH MILK. Keep in the fridge. Expiry date: 20 March. Do not drink after this date!", (0.15, 0.06, 0.6, 0.36)),
  cizim="Markette süt etiketi.", beceri="etiket sözcüğü")

# 12
Q("Mesaj · sözcük", "orta", "resim",
  "Read the messages.\n**What does 'starving' mean in Ali's message?**",
  "very hungry",
  [("very tired", "Yemek bağlamı."), ("very full", "Zıt."), ("very happy", "Bağlamla uyumsuz.")],
  "'I haven't eaten since breakfast' + 'What's for dinner?'", "Çok aç.", "Aç.",
  g=lambda n: sohbet_genis(n, "ali", "anne", [("sol", "Mum, I'm starving! I haven't eaten anything since breakfast."), ("sag", "Dinner is almost ready. Wash your hands!")]),
  cizim="Ali–anne mesajı.", beceri="bağlamdan anlam")

# 13
Q("Olumsuz kök", "orta", "metin",
  "\"Rinse the rice in cold water two or three times. This removes the starch and makes the rice less sticky.\"\n**Which of the following is NOT a correct guess?**",
  "'Rinse' means to cook something in oil.",
  [("'Rinse' means to wash with water.", "Doğru."), ("'Sticky' describes something that sticks together.", "Doğru."), ("'Removes' means takes away.", "Doğru.")],
  "Bağlam: soğuk su ile yıkama.", "Yağ yok.", "Yanlış tahmin.", kt="olumsuz", g=None, beceri="tahmin değerlendirme")

# 14
Q("Grafik · sözcük", "zor", "grafik",
  "\"Our class tried four dishes and voted. Most students found the lemon cake delicious, but many thought the spinach soup was bland – it had no taste at all.\"\n**Which dish do students find 'bland'?**",
  "Spinach soup",
  [("Lemon cake", "Lezzetli."), ("Chicken pasta", "Metinde 'bland' denmiyor."), ("Fruit salad", "Metinde 'bland' denmiyor.")],
  "Tanım: 'it had no taste at all'.", "Ispanak çorbası en az oy.", "Ispanak çorbası.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [16, 10, 8, 2], ["kek", "makarna_kase", "meyve_sepeti", "corba_kase"], 18, 18, adlar=["lemon cake", "chicken pasta", "fruit salad", "spinach soup"]),
  cizim="Yemek oylaması grafiği.", beceri="tanımdan anlam")

# 15
Q("Uzun şıklı", "zor", "metin",
  "\"Baklava is made with very thin layers of dough. Cooks brush each layer with melted butter, add crushed walnuts, and then pour sweet syrup over it after baking.\"\n**What do the underlined words probably mean?** (layers / crushed / syrup)",
  "layers = flat sheets on top of each other; crushed = broken into small pieces; syrup = thick sweet liquid",
  [("layers = small balls; crushed = cooked in water; syrup = hot oil", "Bağlamla uyumsuz."),
   ("layers = kinds of fruit; crushed = fresh; syrup = cold milk", "Uyumsuz."),
   ("layers = plates; crushed = frozen; syrup = salty water", "'sweet syrup'.")],
  "Her sözcük cümlesindeki ipucuyla.", "İnce katmanlar, kırılmış ceviz, tatlı şerbet.", "Doğru set.", g=None, beceri="çoklu sözcük", uzun=True)

# 16
Q("Panel · sözcük", "orta", "resim",
  "\"In picture I, the bread is fresh. In picture II, the same bread is stale – it is hard and dry because it is a week old.\"\n**What does 'stale' mean?**",
  "not fresh anymore",
  [("very soft and warm", "Taze ekmek."), ("very expensive", "Fiyat değil."), ("made at home", "Yer değil.")],
  "'hard and dry … a week old'.", "Bayat.", "Bayat.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[dict(bg="ap_mutfak", nesneler=[("ekmek", 0.5, 0.75, 0.35)]), dict(bg="ap_mutfak", nesneler=[("ekmek", 0.5, 0.75, 0.35)])]), 1600, 800,
                    ogeler=[bant(2, 1, 0.12, ["I fresh", "II one week later"])]),
  cizim="I taze ekmek, II bir hafta sonra.", beceri="karşıtlıkla anlam")

# 17
Q("Sözcük ailesi", "orta", "metin",
  "Look at the picture. Dad is talking to Can.\n\"This knife is very sharp. Be careful when you slice the bread – you can easily cut your finger.\"\n**What does 'slice' mean?**",
  "cut into thin flat pieces",
  [("bake in the oven", "Bıçak bağlamı."), ("wash with water", "Uyumsuz."), ("buy from a bakery", "Uyumsuz.")],
  "'knife' + 'cut'.", "Dilimlemek.", "Dilimlemek.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("baba", "yan_gosteren", 0.35, 0.9)], nesneler=[("ekmek", 0.72, 0.6, 0.15)])), cizim="Mutfakta baba ve ekmek.", beceri="bağlamdan anlam")

# 18
Q("Sahne · sözcük", "orta", "resim",
  "\"Every autumn, my family makes pickles. We put cucumbers and peppers in jars with salty water and vinegar, then wait for two weeks.\"\n**What are 'pickles'?**",
  "vegetables kept in salty water and vinegar",
  [("fresh fruit juice", "Sirke + tuzlu su."), ("a kind of bread", "Kavanozda sebze."), ("a sweet dessert", "Tuzlu.")],
  "Tanım cümlede.", "Kavanozda sebze.", "Turşu.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("anne", "yan_gosteren", 0.3, 0.9)], nesneler=[("sebze_tabak", 0.75, 0.62, 0.12)])),
  cizim="Mutfakta anne, kavanoz ve sebzeler.", beceri="tanımdan anlam")

# 19
Q("Sözcük · amaç", "zor", "metin",
  "\"Before you start cooking, gather all the ingredients on the counter. This way, you won't need to search for anything while the pan is hot.\"\n**What does 'gather' mean?**",
  "bring things together in one place",
  [("throw things away", "Zıt."), ("cook things quickly", "Pişirme değil."), ("buy things online", "Uyumsuz.")],
  "'all … on the counter' + 'won't need to search'.", "Toplamak.", "Bir araya getirmek.", g=None, beceri="bağlamdan anlam")

# 20
Q("En iyi tahmin", "orta", "metin",
  "\"The soup was too salty, so Mum diluted it with some water.\"\n**What does 'diluted' probably mean?**",
  "made it weaker by adding liquid",
  [("made it hotter", "Isı değil."), ("made it saltier", "Zıt."), ("threw it away", "Su eklendi.")],
  "Çok tuzlu → su eklemek → hafifletmek.", "Seyreltmek.", "Seyreltti.", g=None, beceri="neden-sonuçtan anlam")

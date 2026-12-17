# E8.2.SP1 · 20 soru (tercih, beğeni ve beğenmeme ifade etme).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]

# 1
Q("K2 En uygun yanıt", "kolay", "resim",
  "Ayşe and Yusuf are in the school concert hall. Look at the picture.\n**What is Yusuf's best answer?**",
  "Yes, I love it! Live music is great.",
  [("No, I'm not. I'm at home.", "Konserde olduğu görülüyor; soru beğeni."), ("I went to a concert last year.", "Geçmiş olay; beğeni sorusuna yanıt değil."),
   ("It's on Saturday evening.", "Zaman bildiriyor; soru beğeni.")],
  "'Do you like…?' → beğeni yanıtı.", "Sahnede konser; Ayşe soruyor.", "Seviyor.",
  g=lambda n: sahne(n, dict(bg="ap_sahne", kisiler=[("ayse", "yan_duz", 0.3, 0.9), ("yusuf", "yan_duz", 0.7, 0.9, True)], nesneler=[("gitar", 0.5, 0.55, 0.2, "merkez")], balon=B2b),
                    ogeler=[balon(*B2b[0][:4], "Do you like rock concerts, Yusuf?"), balon(*B2b[1][:4], "?")]),
  cizim="Sahne önünde Ayşe ve Yusuf.", beceri="beğeni bildirme")

# 2
Q("Tablo · konuşmacı", "orta", "resim",
  "The table shows what three teenagers like (✓) and dislike (✗). (Rows from top: Kerem, Zeynep, Ali)\n**Speaker:** \"I enjoy reading, but I can't stand video games. I don't like painting, either.\"\n**Who is the speaker?**",
  "Zeynep",
  [("Kerem", "Kerem resim yapmayı seviyor."), ("Ali", "Ali bilgisayar oyunlarını seviyor."), ("Kerem and Ali", "Üç koşulu yalnız bir kişi sağlıyor.")],
  "Her cümle tablodaki bir hücreyle doğrulanır.", "Zeynep: kitap ✓, bilgisayar ✗, boya ✗.", "Zeynep.",
  g=lambda n: tablo(n, ["kerem", "zeynep", "ali"], ["kitap_acik", "bilgisayar", "boya_paleti", "futbol_topu"],
                    [["tik", "carpi", "tik", "tik"], ["tik", "carpi", "carpi", "tik"], ["carpi", "tik", "carpi", "tik"]]),
  cizim="3 genç × 4 etkinlik beğeni tablosu.", beceri="beğeni-tablo eşleme")

# 3
Q("Grafikli", "orta", "grafik",
  "40 teenagers were asked: \"What do you prefer doing at weekends?\"\n**Which of the following is correct?**",
  "More teenagers prefer cycling to watching TV.",
  [("Most teenagers prefer reading books.", "Kitap 6; en yüksek değil."), ("Watching TV is the most popular activity.", "TV 8; bisiklet 14."),
   ("The same number of teenagers prefer reading and playing games.", "Oyun 12, kitap 6.")],
  "Çubuk boyları karşılaştırılır.", "bisiklet 14, oyun 12, TV 8, kitap 6.", "Bisiklet > TV.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [14, 12, 8, 6], ["bisiklet", "bilgisayar", "televizyon", "kitap_acik"], 15, 15, adlar=["cycling", "computer games", "TV", "reading"]),
  cizim="Hafta sonu tercih grafiği.", beceri="tercih grafiği")

# 4
Q("Öncüllü", "orta", "metin",
  "Kerem says: \"I'm crazy about basketball, so I play it every day. I don't mind doing homework, but I really hate getting up early.\"\nI. Kerem loves basketball.\nII. Kerem dislikes homework very much.\nIII. Kerem doesn't like getting up early.\n**Which of the statements above are true?**",
  "I and III",
  [("Only I", "III de doğru."), ("I and II", "'don't mind' çok sevmemek değil; nötr."), ("II and III", "II yanlış, I doğru.")],
  "'crazy about' = çok sevmek; 'don't mind' = nötr; 'hate' = nefret.", "Üç ifade derecelendirilir.", "I ve III.", g=None, beceri="beğeni derecesi")

# 5
Q("K2 En uygun yanıt", "kolay", "resim",
  "Look at Emre's face and the bowl.\n**Mum:** Do you want some more salad, Emre?\n**What does Emre probably say?**",
  "No, thanks. I don't like vegetables much.",
  [("Yes, please! Salad is my favourite.", "Yüz ifadesi hoşnutsuz."), ("I'm eating pizza now.", "Tabakta salata var."), ("Salad is at the market.", "İlgisiz.")],
  "Yüz ifadesi + kibar ret.", "Emre'nin önünde salata, yüzü asık.", "Beğenmediğini söyler.",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("emre", "yan_uzgun_otur", 0.35, 0.92), ("anne", "yan_gosteren", 0.75, 0.9, True)], nesneler=[("salata", 0.52, 0.72, 0.13)])),
  cizim="Mutfakta salata önünde hoşnutsuz Emre ve annesi.", beceri="beğenmeme bildirme")

# 6
Q("Uzun şıklı", "zor", "metin",
  "**Interviewer:** Do you prefer spending time outdoors or at home, Ece?\n**Which answer expresses a preference AND gives a reason?**",
  "I prefer being outdoors because I can breathe fresh air and meet my friends.",
  [("I usually spend my free time at home with my family.", "Alışkanlık; tercih ve neden yok."),
   ("I prefer being outdoors, and I go to the park every Sunday.", "Tercih var; neden yok, sıklık var."),
   ("Because fresh air is good for people's health.", "Neden var; tercih açıkça yok.")],
  "'prefer … because …' hem tercih hem neden.", "İki öğe aranıyor.", "prefer + because.", g=None, beceri="tercih + gerekçe", uzun=True)

# 7
Q("Görsel seçenek", "orta", "resim",
  "**Ali:** What do you like doing in winter, Defne?\n**Defne:** I enjoy outdoor activities. I love making snowmen with my little brother.\n**Which picture shows Defne's favourite activity?**",
  "B",
  [("A", "Kitap okumak; dış mekân değil."), ("C", "Yaz aktivitesi."), ("D", "Kapalı mekân, bilgisayar.")],
  "'making snowmen' → kardan adam.", "Yanıt kardan adamı anlatıyor.", "B.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_salon", kisiler=[("defne", "yan_oturan", 0.4, 0.9)], nesneler=[("kitap_acik", 0.72, 0.65, 0.15, "merkez")]),
      dict(bg="ap_dag", kisiler=[("defne", "yan_duz", 0.35, 0.9)], nesneler=[("kardan_adam", 0.72, 0.9, 0.45)]),
      dict(bg="ap_sahil", kisiler=[("defne", "yan_yuzen", 0.5, 0.75)]),
      dict(bg="ap_yatak_oda", kisiler=[("defne", "yan_oturan", 0.35, 0.9)], nesneler=[("bilgisayar", 0.72, 0.75, 0.3)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: okuma, kardan adam, yüzme, bilgisayar.", beceri="beğeniyi görselle eşleme")

# 8
Q("Mesaj · çıkarım", "orta", "resim",
  "Zeynep writes the first message, and Elif answers it.\n**Which of the following is correct?**",
  "Elif would rather stay at home than go to the shopping mall.",
  [("Both girls love going to the shopping mall.", "Elif AVM'den hoşlanmıyor."), ("Zeynep prefers watching films at home.", "Ev tercihi Elif'in."),
   ("Elif enjoys crowded places.", "'I can't stand crowded places' diyor.")],
  "'I'd rather…' ve 'can't stand' ifadeleri tercih/beğenmeme bildirir.", "Elif: kalabalığa dayanamıyor, evde film tercih ediyor.", "Elif evde kalmayı tercih ediyor.",
  g=lambda n: sohbet_genis(n, "zeynep", "elif", [("sol", "Let's go to the shopping mall on Saturday! I love shopping."), ("sag", "Sorry, I can't stand crowded places."),
                                                ("sag", "I'd rather stay at home and watch a film. Do you want to join me?")]),
  cizim="Zeynep–Elif mesajları.", beceri="tercih çıkarımı")

# 9
Q("Uygunsuz yanıt", "kolay", "resim",
  "Look at Can's question to Kerem.\n**Which answer is NOT suitable?**",
  "Twice a week, after school.",
  [("I prefer football. It's more exciting.", "Tercih; uygun."), ("Basketball, because I'm very tall!", "Tercih + neden; uygun."), ("I like both, but football is my favourite.", "Tercih; uygun.")],
  "'Which do you prefer…?' tercih yanıtı ister; sıklık değil.", "Soru: 'Which do you prefer, football or basketball?'", "Sıklık yanıtı uygun değil.", kt="olumsuz",
  g=lambda n: sohbet_genis(n, "can", "kerem", [("sol", "Which do you prefer, football or basketball?"), ("sag", "?")]), cizim="Can'ın sorusu.", beceri="tercih sorusuna yanıt")

# 10
Q("Çoklu boşluk", "orta", "resim",
  "Kerem and Yusuf are in the classroom at break time.\n**Kerem:** (1) ______\n**Yusuf:** No, I don't. It's too sweet for me.\n**Kerem:** (2) ______\n**Yusuf:** Fruit juice, please. I really like it.\n**Which of the following completes the dialogue?**",
  "(1) Do you like fizzy drinks? (2) What would you like to drink, then?",
  [("(1) Do you like fizzy drinks? (2) Where do you buy your drinks?", "(2) Yanıt yer değil, içecek."),
   ("(1) What's your favourite drink? (2) What would you like to drink, then?", "(1) 'No, I don't' yanıtına uymaz."),
   ("(1) Did you drink cola yesterday? (2) What would you like to drink, then?", "(1) Yanıt geniş zaman 'don't'.")],
  "Her soru ardından gelen yanıta uymalı.", "No, I don't + nedeni; içecek seçimi.", "(1) Do you like…? (2) What would you like…?",
  g=lambda n: sahne(n, dict(bg="ap_sinif", kisiler=[("kerem", "yan_duz", 0.3, 0.9), ("yusuf", "yan_duz", 0.7, 0.9, True)], nesneler=[("gazoz_kutu", 0.5, 0.65, 0.08, "merkez"), ("meyve_suyu", 0.58, 0.65, 0.08, "merkez")])),
  cizim="Kerem ve Yusuf; gazoz ve meyve suyu.", beceri="beğeni soru-yanıtı", uzun=True)

# 11
Q("Sıralama ölçeği", "orta", "resim",
  "The numbers show how Elif feels about four activities: 1 love, 2 like, 3 don't mind, 4 hate.\n**Which sentence does Elif say?**",
  "I don't mind sweeping the floor, but I hate ironing clothes.",
  [("I love ironing clothes, and I like painting.", "Ütü 'hate'."), ("I hate sweeping the floor.", "Yer süpürme 'don't mind'."),
   ("I like playing the guitar more than painting.", "Gitar 'like', resim 'love'; ters.")],
  "Her sayı bir beğeni derecesidir.", "boya 1, gitar 2, süpürge 3, ütü 4.", "Süpürme don't mind, ütü hate.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.3, 0.72, 0.4, 4, 1, {(0, 0): "boya_paleti", (1, 0): "gitar", (2, 0): "supurge", (3, 0): "utu"}),
                            kisiler=[("elif", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.3, 0.72, 0.08)]), ogeler=gunler(0.25, 0.3, 0.72, 0.08, adlar=("1", "2", "3", "4"))),
  cizim="Elif ve 1–4 numaralı etkinlikler.", beceri="beğeni derecesi")

# 12
Q("Bağlam · neden", "kolay", "resim",
  "**Ece:** Why don't you come to the beach with us, Grandma?\n**Grandma:** I'd rather stay in the shade. I can't stand hot weather.\n**Why doesn't Grandma want to go?**",
  "Because she doesn't like hot weather.",
  [("Because she can't swim.", "Yüzme söylenmiyor."), ("Because she is very busy.", "Meşguliyet geçmiyor."), ("Because she prefers the mountains.", "Dağdan söz edilmiyor.")],
  "'can't stand' = hiç sevmemek.", "Sahilde şemsiye altında nine.", "Sıcağı sevmiyor.",
  g=lambda n: sahne(n, dict(bg="ap_sahil", kisiler=[("ece", "on_el_sallayan", 0.3, 0.9), ("nine", "yan_oturan", 0.72, 0.9, True)], nesneler=[("semsiye_acik", 0.75, 0.55, 0.4, "merkez"), ("gunes_gozlugu", 0.5, 0.85, 0.08)])),
  cizim="Sahilde Ece ve şemsiye altında nine.", beceri="beğenmeme nedeni")

# 13
Q("Röportaj · grafik", "zor", "resim",
  "Yusuf asked his classmates about their favourite free-time activity. The graph shows the results.\n**Which of the following is NOT correct?**",
  "Reading is more popular than music.",
  [("Football is more popular than chess.", "Futbol 16, satranç 8."), ("Fewer students prefer reading than music.", "Kitap 10, müzik 14."),
   ("Twice as many students chose football as chess.", "16 = 2 × 8.")],
  "İki karşılaştırma ayrı ayrı yapılır.", "football 16, chess 8; music 14, reading 10.", "Kitap 10 < müzik 14.", kt="olumsuz",
  g=lambda n: grafik_cubuk(f"{n:02d}", [16, 8, 14, 10], ["futbol_topu", "satranc", "radyo", "kitap_acik"], 18, 18, adlar=["football", "chess", "music", "reading"]),
  cizim="İkili tercih grafiği.", beceri="tercih karşılaştırma")

# 14
Q("Konuşma balonu", "kolay", "resim",
  "Ali is talking about how he goes to school. Look at the picture.\n**Which sentence completes Ali's speech bubble?**",
  "I prefer cycling to walking. It's much faster.",
  [("I hate bikes. They are boring.", "Bisikletle mutlu görünüyor."), ("I'd rather take the bus to school.", "Bisikletiyle gelmiş, mutlu."), ("I always walk to school.", "Bisikletiyle geliyor.")],
  "Görsel tercih edilen etkinliği gösterir.", "Ali bisikletinin yanında el sallıyor.", "Bisikleti tercih ediyor.",
  g=lambda n: sahne(n, dict(bg="ap_park", kisiler=[("ali", "on_el_sallama", 0.4, 0.9)], nesneler=[("bisiklet", 0.68, 0.92, 0.3)], balon=[(0.55, 0.04, 0.42, 0.2, 0.45, 0.33)]),
                    ogeler=[balon(0.55, 0.04, 0.42, 0.2, "?")]),
  cizim="Parkta bisikletli Ali.", beceri="tercih bildirme")

# 15
Q("Eş anlam", "orta", "metin",
  "\"Zeynep is fond of animals. She spends hours with her cat.\"\n**Which sentence has the closest meaning to the underlined part?** (is fond of)",
  "Zeynep likes animals a lot.",
  [("Zeynep is afraid of animals.", "Korku; anlam farklı."), ("Zeynep doesn't mind animals.", "Nötr; 'fond of' güçlü beğeni."), ("Zeynep can't stand animals.", "Zıt anlam.")],
  "'be fond of' = çok sevmek.", "Kediyle saatler geçiriyor.", "Çok seviyor.", g=None, beceri="beğeni eş anlamı")

# 16
Q("Eşleşme hatası", "orta", "metin",
  "**Which question–answer pair is NOT correct?**",
  "Would you rather go skating or skiing? – Yes, I would.",
  [("What kind of music do you like? – I'm into pop music.", "Uygun."), ("Do you enjoy cooking? – Not really. I prefer eating!", "Uygun."),
   ("How do you feel about horror films? – I hate them. They scare me.", "Uygun.")],
  "'…or…?' tercih sorusuna 'Yes/No' verilmez.", "Dört çift.", "'or' sorusu seçim ister.", kt="olumsuz", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 17
Q("Boşluk", "kolay", "metin",
  "\"I'm not keen ______ team sports. I prefer playing tennis ______ my brother.\"\n**Which pair completes the sentence?**",
  "on – with",
  [("in – to", "'keen on' kalıbı."), ("about – at", "Kalıplar yanlış."), ("of – for", "'keen on'.")],
  "'be keen on' + 'play with someone'.", "İki edat.", "on – with.", g=None, beceri="beğeni kalıbı")

# 18
Q("Paragraf · çıkarım", "zor", "metin",
  "Read Selin's post.\n\"I'm a real bookworm. I'd rather read a novel than watch a film, because books let me imagine everything. My brother is just the opposite: he can't sit still for more than ten minutes and loves extreme sports.\"\n**Which of the following can we understand from the text?**",
  "Selin and her brother have different interests.",
  [("Selin hates watching films.", "Tercih bildiriyor; nefret demiyor."), ("Her brother enjoys reading novels.", "Tersini söylüyor."),
   ("Selin does extreme sports with her brother.", "Metinde yok.")],
  "'just the opposite' farkı gösterir.", "Selin okuma; kardeşi ekstrem spor.", "Farklı ilgi alanları.", g=None, beceri="çıkarım", uzun=True)

# 19
Q("Kibar ret", "orta", "metin",
  "**Defne:** Let's go to the horror film tonight!\n**Kerem doesn't like horror films. Which is the most polite reply?**",
  "Sorry, horror films aren't my cup of tea. How about a comedy?",
  [("No! That's a terrible idea.", "Kaba."), ("Yes, sure! I love them.", "Beğenmediğine çelişir."), ("I watched a film last night.", "Ret ve tercih yok.")],
  "Kibar ret + alternatif öneri.", "Kerem korku filmi sevmiyor.", "'not my cup of tea' + öneri.", g=None, beceri="kibarca beğenmeme")

# 20
Q("Diyalog tamamlama", "zor", "metin",
  "**Ayşe:** What do you think about camping, Emre?\n**Emre:** (1) ______\n**Ayşe:** Oh, why not?\n**Emre:** (2) ______\n**Which of the following completes the dialogue?**",
  "(1) Honestly, I'm not a big fan of it. (2) I hate insects, and I prefer sleeping in a comfortable bed.",
  [("(1) I absolutely love it! (2) I hate insects, and I prefer sleeping in a comfortable bed.", "(1) 'why not?' olumsuz yanıt bekler."),
   ("(1) Honestly, I'm not a big fan of it. (2) We went camping last summer.", "(2) Neden bildirmiyor."),
   ("(1) Honestly, I'm not a big fan of it. (2) Because I love nature and fresh air.", "(2) Olumlu neden; çelişir.")],
  "Her boşluk önceki ve sonraki repliğe uymalı.", "'why not?' olumsuz görüşü izler.", "(1) olumsuz görüş (2) neden.", g=None, beceri="görüş + gerekçe", uzun=True)

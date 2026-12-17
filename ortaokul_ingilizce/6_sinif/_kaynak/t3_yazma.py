from kit6 import *

MODEL = ("**My Best Friend**\nMy best friend is Elif. She is tall and slim. She has got long brown hair and big brown eyes. "
         "She usually wears jeans and a green jacket. She is kind and funny. She always helps me with Maths. I like her because she is very friendly.")
# 1
Q("W1", "K2 Hazırlık", "kolay",
  "Can is going to write about his grandfather. He makes a word list first.\n\n**Which list is the most useful?**",
  "old, short, grey hair, glasses, kind",
  [("pencil, ruler, eraser, bag", "Okul eşyası."),
   ("beach, sea, sun, swim", "Tatil."),
   ("Monday, Tuesday, Friday", "Günler.")],
  "Betimleme yazısı öncesi görünüş ve kişilik sözcükleri.", "Konu: grandfather.", "Görünüş sözcükleri.",
  g=SC(dict(bg="ap_salon", kisiler=[("can", "yan_duz", 0.25, 0.62), ("dede", "on_duz", 0.62, 0.62)])), tarif="Can ve dedesi salonda.", beceri="yazmaya hazırlık")
# 2
Q("W2", "K10 Model metin", "orta",
  "Read Ece's model text.\n\n**What does Elif usually wear?**",
  "Jeans and a green jacket",
  [("A red dress", "Metinde yok."),
   ("A skirt and a T-shirt", "Metinde yok."),
   ("A blue coat", "Metinde yok.")],
  "Model metinden ayrıntı bulunur.", "She usually wears jeans and a green jacket.", "Kot ve yeşil ceket.",
  g=BELGE("Model Text", MODEL, ["kalem"], kisi="ece", renk="#E1F0FA"), uyaran="belge", tarif="Ece'nin model metni.", beceri="model metni anlama")
# 3
Q("W2", "K1 Öncüllü", "orta",
  "Read the model text again.\n\n**I.** It describes appearance.\n**II.** It describes personality.\n**III.** It gives the friend's address.\n\n**Which are in the model text?**",
  "I and II",
  [("Only I", "Kişilik de var."),
   ("II and III", "Adres yok."),
   ("I, II and III", "Adres yok.")],
  "Betimleme metninin bölümleri.", "tall, slim / kind, funny.", "I ve II.",
  g=BELGE("Model Text", MODEL, ["kitap_acik"], kisi="ece", renk="#FFF0C9"), uyaran="belge", tarif="Model metin (sarı).", beceri="metin yapısı")
# 4
Q("W3", "K7 Sıralama", "orta",
  "Defne is planning a paragraph about her cousin.\n\n(1) She likes wearing colourful dresses.\n(2) My cousin's name is Zeynep.\n(3) I love her because she is cheerful.\n(4) She has got curly black hair.\n\n**Which is the best order?**",
  "2 – 4 – 1 – 3",
  [("1 – 2 – 3 – 4", "Önce tanıtım."),
   ("2 – 3 – 4 – 1", "Gerekçe sonda."),
   ("4 – 2 – 1 – 3", "Ad önce.")],
  "Tanıtım, görünüş, giyim, duygu sırası.", "Paragraf planı.", "2-4-1-3.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("defne", "yan_oturan", 0.3, 0.58), ("zeynep", "on_mutlu", 0.7, 0.62)])), tarif="Defne ve kuzeni Zeynep.", beceri="içerik düzenleme")
# 5
Q("W4", "K2 En uygun", "kolay",
  "Kerem is writing about his favourite clothes.\n\n**Which is the best topic sentence?**",
  "My favourite clothes are my blue T-shirt and my red trainers.",
  [("I have Maths on Monday.", "Konu dışı."),
   ("My sister is tall.", "Konu dışı."),
   ("It is sunny today.", "Konu dışı.")],
  "Konu cümlesi ana fikri verir.", "favourite clothes.", "Giysi cümlesi.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("kerem", "on_mutlu", 0.35, 0.62)], nesneler=[("tisort", 0.7, 0.55, 0.14, "merkez"), ("spor_ayakkabi", 0.82, 0.8, 0.1, "merkez")])), tarif="Kerem ve giysileri.", beceri="konu cümlesi")
# 6
Q("W5", "K7 Düzeltme", "orta",
  "Yusuf's draft: \"my brother have got short hair and he wear glasses\"\n\n**Which is the correct version?**",
  "My brother has got short hair, and he wears glasses.",
  [("My brother have got short hair, and he wears glasses.", "has got."),
   ("my brother has got short hair and he wear glasses.", "Büyük harf, wears."),
   ("My brother has got short hair, and he wearing glasses.", "wears.")],
  "Büyük harf, özne-yüklem uyumu düzeltilir.", "Taslak hataları.", "Doğru biçim.",
  g=BELGE("Yusuf's Draft", "my brother have got short hair and he wear glasses", ["kalem"], kisi="yusuf", renk="#FCE4EC"), uyaran="belge", tarif="Yusuf'un taslağı.", beceri="taslak düzeltme", uzun=True)
# 7
Q("W4", "K3 Görsel betimleme", "orta",
  "Look at the picture. Ali is writing about the boy.\n\n**Which sentence describes him correctly?**",
  "He is wearing a blue coat, a red scarf and a woolly hat.",
  [("He is wearing shorts and a T-shirt.", "Kış giysisi."),
   ("He is wearing a dress and sandals.", "Yanlış."),
   ("He is wearing a raincoat and boots.", "Mont, atkı, bere.")],
  "Görsele uygun betimleme.", "Mavi mont, kırmızı atkı, bere.", "Kış giysileri.",
  g=SC(dict(bg="ap_sokak", kisiler=[("kerem", "on_montlu_bereli", 0.5, 0.62)])), tarif="Parkta montlu, bereli çocuk.", beceri="betimleme yazma", uzun=True)
# 8
Q("W4", "K4 Tamamlama", "orta",
  "Zeynep is writing a profile card.\n\nName: Emre · Hair: short, black · Eyes: brown · Personality: hard-working\n\n**Which sentence fits the card?**",
  "Emre has got short black hair and brown eyes. He is hard-working.",
  [("Emre has got long blond hair. He is lazy.", "Karta aykırı."),
   ("Emre has got blue eyes. He is shy.", "Karta aykırı."),
   ("Emre has got short black hair. He is lazy.", "hard-working.")],
  "Karttaki bilgi cümleye dönüştürülür.", "Profil kartı.", "Doğru cümle.",
  g=TABLO(["Name", "Hair", "Eyes", "Personality"], [["Emre", "short, black", "brown", "hard-working"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Emre'nin profil kartı.", beceri="bilgi aktarma", uzun=True)
# 9
Q("W5", "K2 Bağlaç", "orta",
  "\"Elif is shy. ___ she is very friendly with her best friends.\"\n\n**Which word completes the sentence best?**",
  "But",
  [("And", "Zıtlık var."),
   ("Because", "Neden değil."),
   ("So", "Sonuç değil.")],
  "Zıtlık bağlacı.", "shy ↔ friendly.", "But.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("elif", "on_mutlu", 0.4, 0.62), ("defne", "on_mutlu", 0.6, 0.62)])), tarif="Elif arkadaşıyla gülüyor.", beceri="bağlaç kullanma")
# 10
Q("W3", "K1 Öncüllü", "zor",
  "Ece is writing about her mother. She wants a clear paragraph.\n\n**I.** Write appearance sentences together.\n**II.** Add a sentence about the weather.\n**III.** Finish with why she loves her mother.\n\n**Which should she do?**",
  "I and III",
  [("Only II", "Konu dışı."),
   ("I and II", "Hava konu dışı."),
   ("I, II and III", "II konu dışı.")],
  "Paragraf bütünlüğü.", "Konu: mother.", "I ve III.",
  g=SC(dict(bg="ap_salon", kisiler=[("anne", "on_duz", 0.55, 0.62), ("ece", "yan_duz", 0.3, 0.62)])), tarif="Ece ve annesi.", beceri="paragraf planlama")
# 11
Q("W6", "K11 Grafik", "orta",
  "The teacher checked 6A's descriptions and made a chart.\n\n**Which is true?**",
  "Most students need help with personality words.",
  [("Most students need help with clothes words.", "En az."),
   ("Appearance and clothes have the same number.", "8 ≠ 4."),
   ("Nobody needs help with appearance.", "8 kişi.")],
  "Grafik yorumlanır.", "personality 12, appearance 8, clothes 4.", "Kişilik en çok.",
  g=CUBUK([8, 12, 4], ["gunes_gozlugu", "kitap_acik", "tisort"], 14, 7, adlar=["appearance", "personality", "clothes"], baslik="We need help with…"), uyaran="grafik", tarif="Yardım grafiği.", beceri="yansıtma")
# 12
Q("W2", "K10 Model metin", "orta",
  "Read the lost-pet notice.\n\n**What is the missing information?**",
  "The cat's colour",
  [("The cat's name", "Pamuk."),
   ("The phone number", "Var."),
   ("The place", "Park.")],
  "Duyuruda eksik bilgi bulunur.", "Name, place, phone var; renk yok.", "Renk.",
  g=BELGE("LOST CAT!", "Name: Pamuk\nLast seen: Green Park\nShe has got a long tail and a small pink nose.\nCall: 555 01 23", ["kedi"], renk="#FFE5CC"), uyaran="belge", tarif="Kayıp kedi ilanı.", beceri="model metin")
# 13
Q("W1", "K3 Görsel", "kolay",
  "Defne looks at the picture before she writes.\n\n**What is she going to write about?**",
  "What we wear on a sunny beach day",
  [("A rainy day at school", "Sahil, güneş."),
   ("A winter holiday in the snow", "Yaz."),
   ("A visit to the doctor", "Yok.")],
  "Görsel yazının konusunu verir.", "Sahil, güneş gözlüğü, şapka.", "Sahil giysileri.",
  g=SC(dict(bg="ap_sahil", kisiler=[("defne", "on_mutlu", 0.4, 0.62)], nesneler=[("gunes_sapkasi", 0.7, 0.75, 0.1, "merkez"), ("gunes_gozlugu", 0.82, 0.8, 0.08, "merkez")])), tarif="Sahilde Defne, şapka ve gözlük.", beceri="konu belirleme")
# 14
Q("W5", "K7 Düzeltme", "orta",
  "\"She is wearing a dress red and shoes black.\"\n\n**What is the problem in this sentence?**",
  "The adjectives must come before the nouns.",
  [("The verb must be \"wear\".", "is wearing doğru."),
   ("\"She\" must be \"Her\".", "Özne doğru."),
   ("It needs a question mark.", "Soru değil.")],
  "Sıfat isimden önce gelir.", "dress red → red dress.", "Sıfat sırası.",
  g=SC(dict(bg="ap_salon", kisiler=[("ece", "on_duz", 0.4, 0.62)], nesneler=[("elbise", 0.7, 0.5, 0.18, "merkez")])), tarif="Ece ve kırmızı elbise.", beceri="taslak düzeltme", uzun=True)
# 15
Q("W4", "K12 Bağlam", "zor",
  "Your new e-pal Tom is coming to Türkiye. He asks: \"How can I find you at the airport?\"\n\n**Which reply is the most helpful?**",
  "I'm tall and I've got curly brown hair. I'll wear a yellow jacket.",
  [("I like football and pizza.", "Tanıma bilgisi yok."),
   ("My school is big.", "İlgisiz."),
   ("I'm twelve and I have a sister.", "Tanınmaya yetmez.")],
  "Amaca uygun betimleme.", "Havalimanında tanınma.", "Görünüş + giysi.",
  g=SOHBET("emre", "can", [("sag", "How can I find you at the airport?"), ("sol", "______")]), uyaran="metin", tarif="E-posta arkadaşıyla sohbet.", beceri="amaca uygun yazma", uzun=True)
# 16
Q("W6", "K2 Yansıtma", "orta",
  "**Which sentence shows reflection on writing?**",
  "I described my friend well, but next time I will add more personality words.",
  [("My friend has got green eyes.", "Bilgi."),
   ("I'm wearing a jumper.", "Bilgi."),
   ("My sister is funny.", "Bilgi.")],
  "Yansıtma = değerlendirme + hedef.", "next time.", "Değerlendirme cümlesi.",
  uyaran="metin", uzun=True, beceri="yansıtma")
# 17
Q("W3", "K8 Eşleştirme", "orta",
  "Ali is making notes for a paragraph about his dad.\n\nAppearance: ___ · Clothes: suit · Personality: patient\n\n**Which note fits \"Appearance\"?**",
  "tall, with a beard",
  [("kind and calm", "Kişilik."),
   ("a tie and shoes", "Giyim."),
   ("plays chess", "Hobi.")],
  "Not başlıklarına göre bilgi gruplama.", "Appearance = görünüş.", "Uzun, sakallı.",
  g=SC(dict(bg="ap_salon", kisiler=[("baba", "on_duz", 0.55, 0.62), ("ali", "yan_duz", 0.3, 0.62)])), tarif="Ali ve babası.", beceri="not alma")
# 18
Q("W5", "K2 Noktalama", "kolay",
  "**Which sentence is punctuated correctly?**",
  "Zeynep has got a cat, a dog and an owl.",
  [("zeynep has got a cat a dog and an owl", "Büyük harf, virgül, nokta."),
   ("Zeynep has got a cat a dog, and an owl", "Virgül yeri, nokta."),
   ("Zeynep, has got a cat a dog and an owl.", "Gereksiz virgül.")],
  "Büyük harf, virgül, nokta.", "Liste virgülü.", "Doğru cümle.",
  g=TABLO(["Zeynep's pets", ""], [["!kedi:cat", "@tik"], ["!kopek:dog", "@tik"], ["!baykus:owl", "@tik"]], ikon_sutun=0, punto=34, renk="#E1F0FA"), uyaran="tablo", tarif="Zeynep'in hayvanları.", beceri="noktalama")
# 19
Q("W4", "K4 Tamamlama", "orta",
  "Look at the picture. Emre writes: \"Today I feel ill. I've got ___. I should stay in bed.\"\n\n**Which completes it?**",
  "a temperature",
  [("a new bike", "Hastalık değil."),
   ("long hair", "Görünüş."),
   ("a party", "Uyumsuz.")],
  "Bağlama uygun sözcük.", "Termometre, yatak.", "Ateş.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("emre", "yan_uyuyan", 0.45, 0.62)], nesneler=[("termometre", 0.72, 0.4, 0.3, "merkez")])), tarif="Emre yatakta, termometre.", beceri="bağlama uygun yazma")
# 20
Q("W6", "K1 Öncüllü", "orta",
  "Can checks his description before he gives it to the teacher.\n\n**I.** Did I use capital letters?\n**II.** Did I use \"has got\" correctly?\n**III.** Is my handwriting the biggest in class?\n\n**Which questions are useful for checking?**",
  "I and II",
  [("Only III", "Gereksiz."),
   ("II and III", "III gereksiz."),
   ("I, II and III", "III gereksiz.")],
  "Öz değerlendirme kontrol listesi.", "Yazım ve dil bilgisi.", "I ve II.",
  g=TABLO(["My checklist", "Yes / No"], [["capital letters", "[  ]"], ["has got / have got", "[  ]"], ["full stops", "[  ]"]], punto=34, renk="#FFF0C9"), uyaran="tablo", tarif="Kontrol listesi.", beceri="öz değerlendirme")

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta",
   "Look at the picture. **Write** a paragraph (4–5 sentences) about this person.",
   [P("**Write** the paragraph. Include appearance, clothes and personality.", "This is my grandmother. She is short and she has got grey hair. She is wearing a long skirt and glasses. She is kind and patient.", 10, "İçerik 4, dil 4, düzen 2 puan.")],
   "Görselden betimleme.", g=SC(dict(bg="ap_salon", kisiler=[("nine", "on_duz", 0.5, 0.62)], nesneler=[("cay_takimi", 0.75, 0.8, 0.1, "merkez")])),
   tarif="Nine salonda.", beceri="paragraf yazma")
OY("W5", "OYSS (görselli)", "orta",
   "Your friend wants to buy you a T-shirt. **Write** a message.",
   [P("**Write** 3 sentences: your size, your favourite colour and why.", "I'm medium size. My favourite colour is green. I like it because it's the colour of nature.", 6, "Her bilgi 2 puan.")],
   "Bilgi aktaran mesaj.", g=SOHBET("ayse", "zeynep", [("sag", "I want to buy you a T-shirt. Tell me about it!"), ("sol", "______")]), tarif="Ayşe-Zeynep mesajı.", beceri="mesaj yazma")
OY("W2", "OYSS (görselli)", "kolay",
   "Read the model text. **Answer** the questions.",
   [P("**Write** two words about Elif's appearance.", "tall, slim (long brown hair, big brown eyes)", 2),
    P("**Write** one word about her personality.", "kind / funny / friendly", 1)],
   "Model metin.", g=BELGE("Model Text", MODEL, ["kalem"], kisi="ece", renk="#D9F0D3"), uyaran="belge", tarif="Model metin (yeşil).", beceri="model anlama")
OY("W3", "OYSS (bağlam)", "orta",
   "You are going to write about your best friend.",
   [P("**Write** notes under three headings: appearance, clothes, personality.", "Appearance: short, curly hair; Clothes: jeans, cap; Personality: funny", 3, "Her başlık 1 puan.")],
   "Plan oluşturma.", uyaran="metin", beceri="içerik düzenleme")
OY("W6", "OYSS (bağlam)", "orta",
   "Think about your paragraph about your best friend.",
   [P("**Write** one strength of your writing.", "I used many adjectives.", 2),
    P("**Write** one goal for next time.", "I will use \"but\" and \"because\".", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")

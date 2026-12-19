from kit6 import *

MODEL = ("**My Best Friend**\nMy best friend is Elif. She is tall and slim. She has got long brown hair and big brown eyes. "
         "She usually wears jeans and a green jacket. She is kind and funny. She always helps me with Maths. I like her because she is very friendly.")
# 1
Q("W1", "K2 Hazırlık", "kolay",
  "Can is going to write about his grandfather for the school magazine. First, he fills in a card about him, and then he makes a word list.\n\n**Which word list matches the information on Can's card?**",
  "old, short, grey hair, glasses, kind",
  [("pencil, ruler, eraser, bag", "Okul eşyası."),
   ("beach, sea, sun, swim", "Tatil."),
   ("Monday, Tuesday, Friday", "Günler.")],
  "Betimleme yazısı öncesi görünüş ve kişilik sözcükleri.", 'Kart: 72 yaşında, kısa boylu, gri saçlı, gözlüklü, nazik.', "Görünüş sözcükleri.",
  g=KARTLAR([("dede", "My Grandfather · Hasan", [("Age:", "72"), ("Height:", "short"), ("Hair:", "grey"), ("Wears:", "glasses"), ("Personality:", "kind")], "kalem")], su=1, W=900, H=760, punto=40, renk="#FFF3C4"), tarif="Can'ın dedesi için hazırladığı bilgi kartı.", beceri="yazmaya hazırlık",
  surum=2,
  uyaran='belge')
# 2
Q("W2", "K10 Model metin", "orta",
  "In the writing lesson, Ms Kaya gives the class Ece's paragraph as a model text.\n\n**According to the model text, what does Elif usually wear?**",
  "Jeans and a green jacket",
  [("A red dress", "Metinde yok."),
   ("A skirt and a T-shirt", "Metinde yok."),
   ("A blue coat", "Metinde yok.")],
  "Model metinden ayrıntı bulunur.", "She usually wears jeans and a green jacket.", "Kot ve yeşil ceket.",
  g=BELGE("Model Text", MODEL, ["kalem"], kisi="ece", renk="#E1F0FA"), uyaran="belge", tarif="Ece'nin model metni.", beceri="model metni anlama",
  surum=2)
# 3
Q("W2", "K1 Öncüllü", "orta",
  "Kerem has written a paragraph about his cousin, and Ms Kaya puts it on the board as a second model.\n\n**I.** It describes appearance.\n**II.** It describes personality.\n**III.** It gives the cousin's address.\n\n**Which of the statements are true for Kerem's text?**",
  "I and II",
  [("Only I", "Kişilik de var."),
   ("II and III", "Adres yok."),
   ("I, II and III", "Adres yok.")],
  "Betimleme metninin bölümleri.", 'Metinde görünüş (short, curly red hair, green eyes) ve kişilik (cheerful, generous) var; adres yok.', "I ve II.",
  g=BELGE("My Cousin Selin", "My cousin's name is Selin. She is short and she has got curly red hair. Her eyes are green. She often wears colourful T-shirts and a cap. She is cheerful and generous. She always shares her books with me. I love her because she is a great friend.", ["kitap_acik"], kisi="kerem", renk="#FFF0C9", punto=46), uyaran='belge', tarif="Kerem'in kuzeni Selin hakkındaki model metni.", beceri="metin yapısı",
  surum=2)
# 4
Q("W3", "K7 Sıralama", "orta",
  "Defne is planning a paragraph about her cousin Zeynep. She follows the plan on her worksheet.\n\n(1) She likes wearing colourful dresses.\n(2) My cousin's name is Zeynep.\n(3) I love her because she is cheerful.\n(4) She has got curly black hair.\n\n**Which order follows the paragraph plan?**",
  "2 – 4 – 1 – 3",
  [("1 – 2 – 3 – 4", "Önce tanıtım."),
   ("2 – 3 – 4 – 1", "Gerekçe sonda."),
   ("4 – 2 – 1 – 3", "Ad önce.")],
  "Tanıtım, görünüş, giyim, duygu sırası.", 'Plan: kim → görünüş → giysi → neden. (2) kim, (4) görünüş, (1) giysi, (3) neden.', "2-4-1-3.",
  g=BELGE("Paragraph Plan", "Step 1: Who is the person?\nStep 2: What does he / she look like?\nStep 3: What does he / she wear?\nStep 4: Why do you love him / her?", ["kalem"], kisi="defne", renk="#E1F0FA", punto=50), tarif='Dört adımlı paragraf planı çalışma kâğıdı.', beceri="içerik düzenleme",
  surum=2,
  uyaran='belge')
# 5
Q("W4", "K2 En uygun", "kolay",
  "Kerem is writing about his favourite clothes for the class blog. He wants a good first sentence.\n\n**Which topic sentence is the best for Kerem's paragraph?**",
  "My favourite clothes are my blue T-shirt and my red trainers.",
  [("I have Maths on Monday.", "Konu dışı."),
   ("My sister is tall.", "Konu dışı."),
   ("It is sunny today.", "Konu dışı.")],
  "Konu cümlesi ana fikri verir.", "favourite clothes.", "Giysi cümlesi.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("kerem", "on_mutlu", 0.55, 0.62)], nesneler=[("tisort", 0.2, 0.6, 0.13), ("spor_ayakkabi", 0.75, 0.93, 0.08)])), tarif="Kerem ve giysileri.", beceri="konu cümlesi",
  surum=2)
# 6
Q("W5", "K7 Düzeltme", "orta",
  "Yusuf wrote a sentence about his brother, but his draft has some mistakes.\n\n**Which is the correct version of Yusuf's draft?**",
  "My brother has got short hair, and he wears glasses.",
  [("My brother have got short hair, and he wears glasses.", "has got."),
   ("my brother has got short hair and he wear glasses.", "Büyük harf, wears."),
   ("My brother has got short hair, and he wearing glasses.", "wears.")],
  "Büyük harf, özne-yüklem uyumu düzeltilir.", "Taslak hataları.", "Doğru biçim.",
  g=BELGE("Yusuf's Draft", "my brother have got short hair and he wear glasses", ["kalem"], kisi="yusuf", renk="#FCE4EC"), uyaran="belge", tarif="Yusuf'un taslağı.", beceri="taslak düzeltme", uzun=True,
  surum=2)
# 7
Q("W4", "K3 Görsel betimleme", "orta",
  'Ali and his classmates are waiting to cross the street on a cold morning. Ali is writing about Ayşe for his class blog.\n\n**Which sentence describes Ayşe according to the picture?**',
  'She is wearing a brown coat, a brown skirt and boots.',
  [('She is wearing a pink coat and pink boots.', "Bu Ece'nin giysileri."),
      ('She is wearing a red jacket, a white T-shirt and jeans.', "Bu Defne'nin giysileri."),
      ('She is wearing a dark blue coat and jeans.', "Bu Yusuf'un giysileri.")],
  'Görseldeki kişinin giysilerini doğru sözcüklerle betimleme.', 'Ayşe: kahverengi mont, kahverengi etek, bot, bere, atkı.', 'Kahverengi mont, etek ve bot.',
  g=SC(dict(bg="ap_sokak", kisiler=[("ece", "on_montlu_bereli", 0.14, 0.62), ("ayse", "on_montlu_bereli", 0.38, 0.62), ("yusuf", "on_montlu_bereli", 0.62, 0.62), ("defne", "on_duz", 0.86, 0.62)], ham=AD_ETIKET([("Ece", 0.14, 0.965), ("Ayşe", 0.38, 0.965), ("Yusuf", 0.62, 0.965), ("Defne", 0.86, 0.965)])[0]), AD_ETIKET([("Ece", 0.14, 0.965), ("Ayşe", 0.38, 0.965), ("Yusuf", 0.62, 0.965), ("Defne", 0.86, 0.965)])[1]), tarif='Soğuk sabah, karşıya geçmeyi bekleyen dört öğrenci; adları altta.', beceri="betimleme yazma", uzun=True,
  surum=2,
  uyaran='gorsel')
# 8
Q("W4", "K4 Tamamlama", "orta",
  "Zeynep is writing a profile of her classmate Emre for the class newspaper. She uses her profile card.\n\n**Which sentence fits the information on Zeynep's card?**",
  "Emre has got short black hair and brown eyes. He is hard-working.",
  [("Emre has got long blond hair. He is lazy.", "Karta aykırı."),
   ("Emre has got blue eyes. He is shy.", "Karta aykırı."),
   ("Emre has got short black hair. He is lazy.", "hard-working.")],
  "Karttaki bilgi cümleye dönüştürülür.", "Profil kartı.", "Doğru cümle.",
  g=TABLO(["Name", "Hair", "Eyes", "Personality"], [["Emre", "short, black", "brown", "hard-working"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Emre'nin profil kartı.", beceri="bilgi aktarma", uzun=True,
  surum=2)
# 9
Q("W5", "K2 Bağlaç", "orta",
  'Elif\'s classmates wrote two facts about her on a card. Ece wants to join the two facts in one sentence:\n\n"Elif is shy in class. ___ she is very friendly with her best friends."\n\n**Which word joins the two facts on the card best?**',
  "But",
  [("And", "Zıtlık var."),
   ("Because", "Neden değil."),
   ("So", "Sonuç değil.")],
  "Zıtlık bağlacı.", 'Kart: sınıfta utangaç; yakın arkadaşlarıyla çok samimi — zıt bilgi.', "But.",
  g=KARTLAR([("elif", "All about Elif", [("Hair:", "brown"), ("In class:", "shy and quiet"), ("With best friends:", "very friendly, talks a lot"), ("Hobby:", "drawing")], "kalem")], su=1, W=900, H=700, punto=40, renk="#E2F7D5"), tarif='Elif hakkında iki zıt bilgi içeren kart.', beceri="bağlaç kullanma",
  surum=2,
  uyaran='belge')
# 10
Q("W3", "K1 Öncüllü", "zor",
  'Ece is writing about her mother. She puts her plan notes on the board, and Ms Kaya gives her some advice.\n\n**I.** Write the two appearance notes together.\n**II.** Add the note about the weather.\n**III.** Finish with the note about why she loves her mother.\n\n**Which pieces of advice help Ece write a clear paragraph?**',
  "I and III",
  [("Only II", "Konu dışı."),
   ("I and II", "Hava konu dışı."),
   ("I, II and III", "II konu dışı.")],
  "Paragraf bütünlüğü.", 'Notlar: iki görünüş notu, bir hava notu (konu dışı), bir sevme nedeni.', "I ve III.",
  g=PANO("Ece's Notes · My Mother", [("anne_on_duz", "She has got long black hair.", "#FFF6B3"), ("gunes_disk", "It is sunny today.", "#D7F0FF"), (None, "She is tall and slim.", "#E2F7D5"), ("hediye_kutusu", "I love her because she always helps me.", "#FDE2E4")]), tarif="Ece'nin annesi hakkındaki plan notları panosu.", beceri="paragraf planlama",
  surum=2,
  uyaran='belge')
# 11
Q("W6", "K11 Grafik", "orta",
  "Ms Kaya checked 6A's descriptions and made a chart of the words students need help with.\n\n**Which statement is true according to the chart?**",
  "Most students need help with personality words.",
  [("Most students need help with clothes words.", "En az."),
   ("Appearance and clothes have the same number.", "8 ≠ 4."),
   ("Nobody needs help with appearance.", "8 kişi.")],
  "Grafik yorumlanır.", "personality 12, appearance 8, clothes 4.", "Kişilik en çok.",
  g=CUBUK([8, 12, 4], ["gunes_gozlugu", "kitap_acik", "tisort"], 14, 7, adlar=["appearance", "personality", "clothes"], baslik="We need help with…"), uyaran="grafik", tarif="Yardım grafiği.", beceri="yansıtma",
  surum=2)
# 12
Q("W2", "K10 Model metin", "orta",
  'Defne\'s cat is lost, and she has written a notice for the street. Her mum says: "People can\'t find Pamuk with this notice."\n\n**What is missing in Defne\'s notice?**',
  "The cat's colour",
  [("The cat's name", "Pamuk."),
   ("The phone number", "Var."),
   ("The place", "Park.")],
  "Duyuruda eksik bilgi bulunur.", "Name, place, phone var; renk yok.", "Renk.",
  g=BELGE("LOST CAT!", "Name: Pamuk\nLast seen: Green Park\nShe has got a long tail and a small pink nose.\nCall: 555 01 23", ["kedi"], renk="#FFE5CC"), uyaran="belge", tarif="Kayıp kedi ilanı.", beceri="model metin",
  surum=2)
# 13
Q("W1", "K3 Görsel", "kolay",
  'Defne is choosing a picture for her paragraph in the class magazine.\n\n**What is Defne going to write about, according to the picture?**',
  "What we wear on a sunny beach day",
  [("A rainy day at school", "Sahil, güneş."),
   ("A winter holiday in the snow", "Yaz."),
   ("A visit to the doctor", "Yok.")],
  "Görsel yazının konusunu verir.", "Sahil, güneş gözlüğü, şapka.", "Sahil giysileri.",
  g=SC(dict(bg="ap_sahil", kisiler=[("defne", "on_mutlu", 0.4, 0.62)], nesneler=[("gunes_sapkasi", 0.7, 0.75, 0.1, "merkez"), ("gunes_gozlugu", 0.82, 0.8, 0.08, "merkez")])), tarif="Sahilde Defne, şapka ve gözlük.", beceri="konu belirleme",
  surum=2)
# 14
Q("W5", "K7 Düzeltme", "orta",
  'Ece wrote a sentence about her new red dress in her diary: "She is wearing a dress red and shoes black."\n\n**What is the problem in Ece\'s sentence?**',
  "The adjectives must come before the nouns.",
  [("The verb must be \"wear\".", "is wearing doğru."),
   ("\"She\" must be \"Her\".", "Özne doğru."),
   ("It needs a question mark.", "Soru değil.")],
  "Sıfat isimden önce gelir.", "dress red → red dress.", "Sıfat sırası.",
  g=SC(dict(bg="ap_salon", kisiler=[("ece", "on_duz", 0.45, 0.62)])), tarif="Ece ve kırmızı elbise.", beceri="taslak düzeltme", uzun=True,
  surum=2)
# 15
Q("W4", "K12 Bağlam", "zor",
  "Your new e-pal Tom is coming to Türkiye, and you are meeting him at the airport. He sends you an e-mail.\n\n**Which reply answers Tom's e-mail best?**",
  "I'm tall and I've got curly brown hair. I'll wear a yellow jacket.",
  [("I like football and pizza.", "Tanıma bilgisi yok."),
   ("My school is big.", "İlgisiz."),
   ("I'm twelve and I have a sister.", "Tanınmaya yetmez.")],
  "Amaca uygun betimleme.", 'Tom havaalanında onu nasıl tanıyacağını soruyor → görünüş ve giysi bilgisi gerekli.', "Görünüş + giysi.",
  g=EPOSTA("tom@mail.com", "you", "See you on Saturday!", "Hi!\nMy plane lands at 3 pm on Saturday. I'm very excited!\nBut we have never met. How can I find you at the airport?\nTom", renk="#D7F0FF", ikonlar=["ucak"]), uyaran='belge', tarif="Tom'un havaalanı e-postası.", beceri="amaca uygun yazma", uzun=True,
  surum=2)
# 16
Q("W6", "K2 Yansıtma", "orta",
  "After the writing lesson, Ms Kaya asks the students to think about their own paragraphs.\n\n**Which student's sentence shows reflection on his or her writing?**",
  "I described my friend well, but next time I will add more personality words.",
  [("My friend has got green eyes.", "Bilgi."),
   ("I'm wearing a jumper.", "Bilgi."),
   ("My sister is funny.", "Bilgi.")],
  "Yansıtma = değerlendirme + hedef.", "next time.", "Değerlendirme cümlesi.",
  uyaran="metin", uzun=True, beceri="yansıtma",
  surum=2)
# 17
Q("W3", "K8 Eşleştirme", "orta",
  'Ali is making notes for a paragraph about his dad. He uses the card in his family album:\n\nAppearance: ___ · Clothes: a checked shirt · Personality: patient\n\n**Which note goes under "Appearance" according to the card?**',
  'tall, with a moustache',
  [('short, with a beard', 'Kartta uzun boylu ve bıyıklı.'),
      ('tall, with long hair', 'Kartta saçı kısa.'),
      ('patient and kind', 'Kişilik; görünüş değil.')],
  "Not başlıklarına göre bilgi gruplama.", 'Kart: uzun boylu, bıyıklı, kısa saçlı; ekose gömlek; sabırlı.', 'Uzun, bıyıklı.',
  g=KARTLAR([("baba", "My Dad · Murat", [("Height:", "tall"), ("Hair:", "short, black"), ("Face:", "a moustache"), ("Clothes:", "a checked shirt"), ("Personality:", "patient")], "kamera")], su=1, W=900, H=780, punto=38, renk="#D7F0FF"), tarif='Aile albümünden babanın bilgi kartı.', beceri="not alma",
  surum=2,
  uyaran='belge')
# 18
Q("W5", "K2 Noktalama", "kolay",
  'Zeynep made a table of her pets for her paragraph "My Animal Friends".\n\n**Which sentence is punctuated correctly and matches Zeynep\'s table?**',
  "Zeynep has got a cat, a dog and an owl.",
  [('zeynep has got a cat a dog and an owl', 'Büyük harf ve virgül yok.'),
      ('Zeynep has got a cat, a dog and a fish.', 'Noktalama doğru ama tabloda balık yok (X).'),
      ('Zeynep, has got a cat a dog and an owl.', 'Özneden sonra virgül olmaz; liste virgülü eksik.')],
  "Büyük harf, virgül, nokta.", 'Tablo: kedi, köpek, baykuş var; balık yok.', "Doğru cümle.",
  g=TABLO(["Zeynep's pets", "Yes / No"], [["!kedi:cat", "@tik"], ["!kopek:dog", "@tik"], ["!baykus:owl", "@tik"], ["!balik:fish", "@carpi"]], ikon_sutun=0, punto=34, renk="#E1F0FA"), uyaran="tablo", tarif="Zeynep'in evcil hayvan tablosu (balık yok).", beceri="noktalama",
  surum=2)
# 19
Q("W4", "K4 Tamamlama", "orta",
  'Emre is ill at home today, and he is writing a message to his teacher:\n\n"Today I feel ill. I\'ve got ___. I should stay in bed."\n\n**Which word completes Emre\'s message according to the picture?**',
  "a temperature",
  [("a new bike", "Hastalık değil."),
   ("long hair", "Görünüş."),
   ("a party", "Uyumsuz.")],
  "Bağlama uygun sözcük.", "Termometre, yatak.", "Ateş.",
  g=SC(HASTA_ODASI("emre", x=0.225)), tarif="Emre yatakta, termometre.", beceri="bağlama uygun yazma",
  surum=2)
# 20
Q("W6", "K1 Öncüllü", "orta",
  'Can checks his description before he gives it to Ms Kaya. He looks at the checklist on the classroom wall.\n\n**I.** Did I use capital letters and full stops?\n**II.** Did I use "has got" correctly?\n**III.** Is my handwriting the biggest in class?\n\n**Which of Can\'s questions come from the class checklist?**',
  "I and II",
  [("Only III", "Gereksiz."),
   ("II and III", "III gereksiz."),
   ("I, II and III", "III gereksiz.")],
  "Öz değerlendirme kontrol listesi.", "Liste: büyük harf/nokta, has got/have got, sıfat-isim sırası, düzgün yazı. 'En büyük yazı' yok.", "I ve II.",
  g=ILAN("6A Writing Checklist", "Before you give your paper:\n1. Capital letters and full stops\n2. has got / have got\n3. Adjectives before nouns\n4. Neat handwriting", sahne=dict(bg="ap_sinif", kisiler=[("ogrt_k", "on_gosteren", 0.5, 0.8)]), renk="#FFF0C9", punto=44), uyaran='belge', tarif='Sınıf duvarındaki yazma kontrol listesi.', beceri="öz değerlendirme",
  surum=2)

# ---------------- OYSS
OY("W4", "OYSS (görselli)", "orta",
   'Defne is visiting her grandmother, and she takes a photo of her for the family album. **Write** a paragraph (4–5 sentences) about the woman in the picture.',
   [P("**Write** the paragraph. Include appearance, clothes and personality.", "This is my grandmother. She is short and she has got grey hair. She is wearing a long skirt and glasses. She is kind and patient.", 10, "İçerik 4, dil 4, düzen 2 puan.")],
   "Görselden betimleme.", g=SC(dict(bg="ap_salon", kisiler=[("nine", "on_duz", 0.5, 0.62)], nesneler=[("cay_takimi", 0.75, 0.8, 0.1, "merkez")])),
   tarif="Nine salonda.", beceri="paragraf yazma",
  surum=2)
OY("W5", "OYSS (görselli)", "orta",
   'Your friend Ayşe wants to buy you a T-shirt from the shop in the poster. She asks you about it in a message.',
   [P("**Write** 3 sentences: your size, your favourite colour and why.", "I'm medium size. My favourite colour is green. I like it because it's the colour of nature.", 6, "Her bilgi 2 puan.")],
   "Bilgi aktaran mesaj.", g=ILAN("T-SHIRT SHOP", "Sizes: S · M · L\nColours: green, blue, yellow, red\nPrice: 250 TL\nOpen: every day 10.00–20.00", ikonlar=["tisort"], renk="#E2F7D5", alt="Tell your friends your size and colour!"), tarif='Tişört mağazası afişi: bedenler, renkler, fiyat.', beceri="mesaj yazma",
  surum=2,
  uyaran='belge')
OY("W2", "OYSS (görselli)", "kolay",
   'The school magazine has a page called "Friend of the Week". This week the page is about Elif. **Answer** the questions.',
   [P("**Write** two words about Elif's appearance.", "tall, slim (brown hair, brown eyes)", 2),
    P("**Write** one word about her personality.", "kind / funny / friendly", 1)],
   "Model metin.", g=ILAN("Friend of the Week: Elif", "• tall and slim\n• brown hair, brown eyes\n• a yellow jumper and dark trousers\n• kind, funny and friendly\n• helps her friends with Maths", sahne=dict(bg="ap_okul_bahce", kisiler=[("elif", "on_mutlu", 0.5, 0.6)]), renk="#FFF6B3"), uyaran='belge', tarif="Okul dergisi 'Haftanın Arkadaşı: Elif' sayfası.", beceri="model anlama",
  surum=2)
OY("W3", "OYSS (bağlam)", "orta",
   'Ms Kaya\'s class is making a "Best Friends" wall. You are going to write about your best friend.',
   [P("**Write** notes under three headings: appearance, clothes, personality.", "Appearance: short, curly hair; Clothes: jeans, cap; Personality: funny", 3, "Her başlık 1 puan.")],
   "Plan oluşturma.", uyaran="metin", beceri="içerik düzenleme",
  surum=2)
OY("W6", "OYSS (bağlam)", "orta",
   'Ms Kaya asks the class to look back at their paragraphs about their best friends.',
   [P("**Write** one strength of your writing.", "I used many adjectives.", 2),
    P("**Write** one goal for next time.", "I will use \"but\" and \"because\".", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma",
  surum=2)

from kit6 import *

# 1
Q("S1", "K5 Hazırlık", "kolay",
  'Ms Kaya gives Elif a speaking task card. Elif is going to describe her favourite cartoon character to the class.\n\n**What should she prepare first for the task on the card?**',
  "A list of words about the character's appearance and personality",
  [("A list of her lessons", "Konu dışı."),
   ("Her school timetable", "Konu dışı."),
   ("A map of her town", "Konu dışı.")],
  "Konuşma öncesi sözcük hazırlığı.", "Karakter betimleme.", "Görünüş/kişilik listesi.",
  g=BELGE("Speaking Task · My Favourite Cartoon Character", "**Talk for one minute.**\n• appearance: hair, eyes, clothes\n• personality: two adjectives\n• why you like the character", ["televizyon", "boya_kalemi"], kisi="ogrt_k", renk="#FDE2E4"), tarif='Konuşma görev kartı: görünüş, kişilik, neden sevdiğin.', beceri="konuşmaya hazırlık", uzun=True,
  surum=2,
  uyaran='belge')
# 2
Q("S2", "K2 Betimleme", "orta",
  'The teacher asks Elif: "What does your sister look like?" Elif has a card about her sister in her family album.\n\n**Which answer is the best and matches the card?**',
  "She's tall and she's got long curly hair.",
  [("She's twelve years old.", 'Yaş görünüş sorusunun cevabı değil.'),
      ("She's short and she's got long curly hair.", 'Kartta uzun boylu (tall).'),
      ("She's tall and she's got short straight hair.", 'Kartta uzun kıvırcık saç.')],
  "look like = görünüş.", 'Kart: height tall; hair long, curly; eyes green.', "Boy ve saç.",
  g=KARTLAR([(None, "My sister · Defne", [("Age:", "12"), ("Height:", "tall"), ("Hair:", "long, curly"), ("Eyes:", "green"), ("Likes:", "tennis")], "kamera")], su=1, W=900, H=720, punto=40, renk="#E5DCF5"), tarif='Albüm kartı: kız kardeş Defne (12, uzun boylu, uzun kıvırcık saç, yeşil göz).', beceri="betimleme",
  surum=2,
  uyaran='belge')
# 3
Q("S2", "K2 Kişilik", "orta",
  'Can asks Kerem: "What is your best friend like?" Kerem shows him his friendship card.\n\n**Which is the best answer to Can\'s question?**',
  "He's friendly and very funny.",
  [("He's got brown eyes.", "Görünüş."),
   ("He's wearing a cap.", "Giyim."),
   ("He's in 6B.", "Sınıf.")],
  "What is … like? = kişilik.", "Kişilik sorusu.", "Arkadaş canlısı, komik.",
  g=KARTLAR([("yusuf", "Kerem's best friend: Yusuf", [("Looks:", "brown eyes, short hair"), ("Personality:", "friendly, very funny"), ("Hobby:", "football")], "futbol_topu")], su=1, W=900, H=760, punto=38, renk="#D9F0D3"), uyaran='belge', tarif="Arkadaşlık kartı: Yusuf'un görünüşü, kişiliği (friendly, funny), hobisi.", beceri="kişilik anlatma",
  surum=2)
# 4
Q("S3", "K7 Diyalog sıralama", "orta",
  'Ece meets Can in the school corridor, but the lines of their dialogue are mixed on the cards.\n\n**Which is the correct order of the cards?**',
  "2 – 4 – 1 – 3",
  [("4 – 2 – 1 – 3", "Önce soru."),
   ("2 – 1 – 4 – 3", "Öneri sorun sonrası."),
   ("2 – 4 – 3 – 1", "Teşekkür sonda.")],
  "Soru-sorun-öneri-teşekkür.", "Diyalog akışı.", "2-4-1-3.",
  g=PANO("Ece and Can · Mixed Dialogue", [("can_on_duz", "(1) Oh, I'm sorry. You should see a doctor.", "#D7F0FF"), ("can_on_duz", "(2) What's wrong, Ece?", "#D7F0FF"), ("ece_on_duz", "(3) Thanks, I will.", "#FDE2E4"), ("ece_on_duz", "(4) I've got a terrible headache.", "#FDE2E4")]), tarif='Panoda dört karışık diyalog kartı (Can mavi, Ece pembe).', beceri="diyalog",
  surum=2,
  uyaran='belge')
# 5
Q("S5", "K2 Öneri", "orta",
  'It is a snowy day, and Yusuf is waiting at the bus stop in a T-shirt. He says: "I\'m so cold!"\n\n**What should his friend say?**',
  "You should wear your coat and scarf.",
  [("You should eat ice cream.", "Soğuk."),
   ("You should wear shorts.", "Ters."),
   ("You should open the window.", "Ters.")],
  "should ile uygun öneri.", "Soğuk, kar.", "Mont ve atkı.",
  g=SC(dict(bg="ap_sokak", kisiler=[("yusuf", "on_uzgun", 0.4, 0.62), ("defne", "yan_konusan", 0.68, 0.62)], nesneler=[("mont", 0.85, 0.75, 0.1, "merkez")])), tarif="Yusuf üşüyor.", beceri="öneri verme",
  surum=2)
# 6
Q("S4", "K10 Sunum", "orta",
  'Zeynep is presenting her "Who Am I?" poster to the class.\n\n**Which sentence is NOT suitable for her talk?**',
  "My brother's bike is broken.",
  [("I've got short black hair.", "Uygun."),
   ("I'm hard-working and helpful.", "Uygun."),
   ("I usually wear jeans and trainers.", "Uygun.")],
  "Sunum konusu dışı cümle.", "Who am I?", "Kardeşin bisikleti.",
  g=ILAN("Who Am I? · Zeynep", "• I've got long black hair and brown eyes.\n• I'm friendly and hard-working.\n• I love drawing and swimming.\n• My hero is my grandmother.", sahne=dict(bg="ap_sinif", kisiler=[("zeynep", "on_gosteren", 0.5, 0.8)]), renk="#FFF3C4"), tarif="Zeynep'in 'Who Am I?' afişi: görünüş, kişilik, hobiler, kahraman.", beceri="sunum",
  surum=2,
  uyaran='belge')
# 7
Q("S3", "K6 Mesaj ↔ yanıt", "orta",
  'Kerem\'s family made a height chart on the wall at home. Can asks: "Is your dad tall?"\n\n**Which reply is correct according to the height chart?**',
  "No, he isn't. He's quite short.",
  [("Yes, he has.", "be fiili."),
   ("No, he doesn't.", "be fiili."),
   ("Yes, he's got.", "Yanlış kısa yanıt.")],
  "Kısa yanıt be fiiline göre.", "Boy çizelgesi: anne en uzun; baba Kerem'den biraz uzun, anneden kısa.", "No, he isn't.",
  g=SC(dict(zemin_renk="#EEE", ham=[lambda W, H: K.boy_siralamasi(W, H, ["anne", "baba", "kerem"], [0.78, 0.6, 0.56])] + AD_ETIKET([("Mum", 0.167, 0.965), ("Dad", 0.5, 0.965), ("Kerem", 0.833, 0.965)])[0]), AD_ETIKET([("Mum", 0.167, 0.965), ("Dad", 0.5, 0.965), ("Kerem", 0.833, 0.965)])[1]), tarif='Aile boy çizelgesi: anne, baba, Kerem yan yana.', beceri="kısa yanıt",
  surum=2,
  uyaran='grafik')
# 8
Q("S1", "K3 Görsel", "kolay",
  'Defne is going to talk about a picture in the speaking exam.\n\n**Which sentence should she start with?**',
  "In this picture, a girl is wearing a jacket and holding an umbrella.",
  [("In this picture, it is very sunny.", "Yağmur."),
   ("In this picture, a boy is swimming.", "Yok."),
   ("In this picture, there is a cat.", "Yok.")],
  "Görsel betimleme açılışı.", "Yağmurlu, şemsiye.", "Yağmurluk ve şemsiye.",
  g=SC(dict(bg="ap_sokak", kisiler=[("ayse", "yan_semsiyeli", 0.5, 0.62)])), tarif="Yağmurda şemsiyeli kız.", beceri="görsel anlatma", uzun=True,
  surum=2)
# 9
Q("S6", "K6 Duygu", "orta",
  'Ali gets his Maths exam paper back today, and he looks sad.\n\n**Which is the kindest thing to say to Ali?**',
  "Don't worry. You can do better next time.",
  [("Ha ha, you're bad at Maths!", "Kaba."),
   ("I don't care.", "Kaba."),
   ("Give me your pen.", "İlgisiz.")],
  "Empati ve destek.", "Üzgün arkadaş.", "Teselli.",
  g=BELGE("Maths Exam · Ali Demir (6B)", "Score: **45 / 100**\nTeacher's note: Study fractions again. You can do it!", ["hesap_makinesi"], kisi="ali", renk="#FDE2E4", punto=56), tarif="Ali'nin matematik sınav kâğıdı: 45/100 ve öğretmen notu.", beceri="duygu ifade etme",
  surum=2,
  uyaran='belge')
# 10
Q("S4", "K11 Grafik", "orta",
  'Emre asked his class: "What is the best quality in a friend?" Now he is presenting the chart.\n\n**Which sentence should Emre say?**',
  "Most students think a friend should be honest.",
  [("Most students think a friend should be funny.", "Funny 6."),
   ("Nobody thinks a friend should be kind.", "Kind 8."),
   ("Kind and funny have the same number.", "8 ≠ 6.")],
  "Grafikten sözlü rapor.", "honest 12, kind 8, funny 6.", "Dürüst en çok.",
  g=CUBUK([12, 8, 6], None, 14, 7, adlar=["honest", "kind", "funny"], baslik="The best quality in a friend"), uyaran="grafik", tarif="Arkadaş özelliği anketi.", beceri="sunum",
  surum=2)
# 11
Q("S5", "K1 Öncüllü", "zor",
  "Your friend Kerem has got a cold. His card and today's weather are on the screen.\n\n**I.** You should drink warm water.\n**II.** You should stay in bed.\n**III.** You shouldn't go outside without a coat.\n**IV.** You should eat lots of ice cream.\n\n**Which pieces of advice are suitable for Kerem today?**",
  "I, II and III",
  [("Only I", "II ve III de."),
   ("II and IV", "IV uygun değil."),
   ("I, II, III and IV", "IV uygun değil.")],
  "should/shouldn't ile sağlık önerisi.", "Soğuk algınlığı.", "I, II, III.",
  g=KARTLAR([("kerem", "Kerem", [("Problem:", "a cold"), ("Throat:", "sore"), ("Temperature:", "38 °C")], "ilac_seti"), (None, "Weather Today", [("Sky:", "snowy"), ("Outside:", "2 °C")], "kardan_adam")], su=2, H=640, punto=38), tarif="Kerem'in hastalık kartı (soğuk algınlığı, 38 °C) ve hava durumu kartı (karlı, 2 °C).", beceri="öneri verme",
  surum=2,
  uyaran='belge')
# 12
Q("S2", "K8 Model", "orta",
  'Ayşe has a shopping list in her pocket. In a clothes shop, the assistant asks: "Can I help you?"\n\n**What does Ayşe say?**',
  "Yes, please. I'm looking for a red jumper.",
  [("No, I'm a student.", "Uygunsuz."),
   ("I'm fine, thanks.", "Hal sorusu değil."),
   ("It's on Monday.", "İlgisiz.")],
  "Mağaza diyaloğu.", "Can I help you?", "Kazak arıyorum.",
  g=BELGE("Ayşe's Shopping List", "• a red jumper (size S)\n• black socks\n• a birthday card for Ece", ["alisveris_sepeti"], kisi="ayse", renk="#FFF3C4", punto=54), tarif="Ayşe'nin alışveriş listesi: kırmızı kazak, siyah çorap, doğum günü kartı.", beceri="alışveriş konuşması",
  surum=2,
  uyaran='belge')
# 13
Q("S3", "K2 Soru", "orta",
  "You want to learn about your new classmate's hair for a class game.\n\n**Which question do you ask?**",
  "Have you got long or short hair in your photo?",
  [("What do you do on Sundays?", "Konu dışı."),
   ("Where do you live?", "Konu dışı."),
   ("When is your birthday?", "Konu dışı.")],
  "Amaca uygun soru.", "Saç.", "Saç sorusu.",
  uyaran="metin", beceri="soru sorma", uzun=True,
  surum=2)
# 14
Q("S6", "K3 Tablo", "orta",
  'Defne fills in a feelings chart every day this week.\n\n**What can Defne say about her week?**',
  "I felt happy on Monday, but I was tired on Friday.",
  [("I was sad on Monday.", "Mutlu."),
   ("I felt happy on Friday.", "Yorgun."),
   ("I was angry all week.", "Yok.")],
  "Tablodan duygu anlatımı.", "Mon happy, Fri tired.", "Doğru cümle.",
  g=TABLO(["Day", "Feeling"], [["Monday", "happy"], ["Wednesday", "calm"], ["Friday", "tired"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Duygu tablosu.", beceri="duygu ifade etme", uzun=True,
  surum=2)
# 15
Q("S1", "K2 Hazırlık", "orta",
  'Can is going to talk about "My Hero" in class, and the teacher gives him a task card.\n\n**Which plan is the best for the task card?**',
  "Who the hero is → what he/she looks like → why I admire him/her",
  [("My lessons → my bag → my desk", "Konu dışı."),
   ("Only the hero's name", "Eksik."),
   ("The weather → my pet → my hero", "Dağınık.")],
  "Konuşma planı.", "My Hero.", "Kim-nasıl-neden.",
  g=BELGE("Speaking Task · My Hero", "**Time:** two minutes\n1. Who is your hero?\n2. What does he or she look like?\n3. Why do you admire him or her?", ["kupa"], kisi="can", renk="#D7F0FF", punto=54), tarif="'My Hero' görev kartı: süre ve üç adım.", beceri="planlama", uzun=True,
  surum=2,
  uyaran='belge')
# 16
Q("S2", "K2 Anlamadığını söyleme", "kolay",
  "In the lesson, the teacher uses a new word, and Kerem doesn't understand it.\n\n**What should Kerem say in the empty speech bubble?**",
  "Sorry, what does \"generous\" mean?",
  [("I'm generous.", "Anlamadığı sözcük."),
   ("Goodbye!", "Uygunsuz."),
   ("Be quiet!", "Kaba.")],
  "Açıklama isteme.", "Yeni sözcük.", "Ne demek?",
  g=SAHNE_BALON(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.2, 0.72), ("kerem", "yan_oturan", 0.75, 0.55, True)], ham=[MASA_HAM(0.6, 0.66, 0.3)]), [(0.02, 0.03, 0.46, 0.24, 0.22, 0.3, "Ayşe is very generous. She always shares her lunch."), (0.55, 0.05, 0.4, 0.22, 0.74, 0.36, "______")], ad_etiket=[("Kerem", 0.78, 0.95)]), tarif="Öğretmen 'generous' sözcüğünü kullanıyor; Kerem'in balonu boş.", beceri="açıklama isteme",
  surum=2)
# 17
Q("S5", "K2 En uygun", "orta",
  'Zeynep is going to the beach on a sunny day. Elif sees her bag.\n\n**What should Elif tell her?**',
  "Don't forget your sun hat and sunglasses!",
  [("Don't forget your gloves!", "Kış."),
   ("Take your woolly hat!", "Kış."),
   ("You should wear a coat!", "Sıcak.")],
  "Duruma uygun hatırlatma.", "Sahil, güneş.", "Şapka, gözlük.",
  g=SC(dict(bg="ap_sahil", kisiler=[("zeynep", "on_duz", 0.4, 0.62), ("elif", "yan_konusan", 0.15, 0.62)], nesneler=[("gunes_sapkasi", 0.7, 0.78, 0.1, "merkez"), ("gunes_gozlugu", 0.82, 0.82, 0.08, "merkez")])), tarif="Sahilde Zeynep, Elif.", beceri="öneri verme",
  surum=2)
# 18
Q("S4", "K10 Anlatım", "zor",
  "Ece is going to describe her grandmother, and she has speaking notes on a card.\n\n**Which sentence uses all the notes on Ece's card?**",
  "My grandmother is short, she's got grey hair, and she's very kind.",
  [("My grandmother is tall and she's got blond hair.", "Notlara aykırı."),
   ("My grandmother is kind.", "Eksik."),
   ("My grandmother has got grey hair and she is lazy.", "kind.")],
  "Notlardan sözlü anlatım.", 'Not kartı (görselde): short, grey hair, kind.', "Tüm notlar.",
  g=BELGE("Speaking Notes", "• short\n• grey hair\n• kind", ["kalem"], kisi="ece", renk="#FFF0C9"), uyaran="belge", tarif="Ece'nin notları.", beceri="anlatım", uzun=True,
  surum=2)
# 19
Q("S6", "K2 Yansıtma", "orta",
  'After her talk, Elif thinks about her speaking.\n\n**Which sentence is a self-assessment?**',
  "I spoke clearly, but I need to look at the audience more.",
  [("My friend is tall.", "Bilgi."),
   ("Today is Tuesday.", "Bilgi."),
   ("I'm wearing a jacket.", "Bilgi.")],
  "Öz değerlendirme.", "need to … more.", "Değerlendirme cümlesi.",
  uyaran="metin", uzun=True, beceri="yansıtma",
  surum=2)
# 20
Q("S3", "K8 Telefon", "orta",
  'Ayşe calls Defne: "Let\'s meet at the park. How can I find you?" Defne is already in the park.\n\n**Which is the best answer from Defne?**',
  "I'm wearing a red jacket and blue jeans.",
  [('I like the park.', 'Nasıl bulunacağını söylemiyor.'),
      ("I'm twelve.", 'Yaş, tarif değil.'),
      ("I'm wearing a pink dress and white shoes.", "Resimde Defne kırmızı ceket ve kot giyiyor; pembe Ece'de.")],
  "Amaca uygun yanıt.", "Tanınma.", "Giysi tarifi.",
  g=SC(dict(bg="ap_park", kisiler=[("ece", "on_duz", 0.25, 0.55), ("defne", "yan_telefon", 0.55, 0.56), ("zeynep", "on_duz", 0.8, 0.55)], ham=AD_ETIKET([("Defne", 0.55, 0.95)])[0]), AD_ETIKET([("Defne", 0.55, 0.95)])[1]), tarif='Parkta üç kız; telefonla konuşan Defne kırmızı ceketli, adı etiketli.', beceri="telefon konuşması",
  surum=2)

# ---------------- OYSS
OY("S4", "OYSS (görselli)", "orta",
   'You are going to describe a person in the picture to your class.',
   [P("**Write** three sentences you will say: appearance, clothes, personality.", "He has got a moustache and short hair. He is wearing a cap, a checked shirt and boots. He is hard-working.", 6, "Her cümle 2 puan.")],
   "Sözlü betimleme hazırlığı.", g=SC(dict(bg="ap_tarla", kisiler=[("ciftci", "on_duz", 0.5, 0.62)])), tarif="Tarlada bir çiftçi.", beceri="betimleme",
  surum=2)
OY("S5", "OYSS (görselli)", "orta",
   'Your friend Kerem sends you a message after lunch. **Write** what you say to him.',
   [P("**Write** two pieces of advice with should / shouldn't.", "You should drink some tea. You shouldn't eat junk food.", 4, "Her öneri 2 puan.")],
   "Öneri.", g=SOHBET("kerem", "ali", [("sol", "I've got a terrible stomachache!"), ("sol", "Yesterday I ate two burgers, a big bag of chips and three ice creams."), ("sag", "______")], renk="#FDE2E4"), tarif="Kerem'in mesajı: mide ağrısı ve dün yedikleri; yanıt balonu boş.", beceri="öneri verme",
  surum=2)
OY("S2", "OYSS (görselli)", "kolay",
   "Ayşe's profile card is on the class website. Your friend asks you about her.",
   [P("**Write** the answer to: \"What does Ayşe look like?\"", "She has got long brown hair and green eyes.", 2),
    P("**Write** the answer to: \"What is she like?\"", "She is helpful and shy.", 2)],
   "Görünüş ve kişilik.", g=TABLO(["Ayşe", ""], [["Hair", "long, brown"], ["Eyes", "green"], ["Personality", "helpful, shy"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Ayşe'nin profil kartı.", beceri="betimleme",
  surum=2)
OY("S3", "OYSS (bağlam)", "orta",
   'On Saturday, you go to a clothes shop because you want a new T-shirt.',
   [P("**Write** what you say to the shop assistant (two sentences).", "Hello. I'm looking for a blue T-shirt, size medium.", 2),
    P("**Write** a question about the price.", "How much is it?", 2)],
   "Mağaza diyaloğu.", uyaran="metin", beceri="alışveriş konuşması",
  surum=2)
OY("S6", "OYSS (bağlam)", "orta",
   'Today you talked about your best friend in class.',
   [P("**Write** one thing you did well.", "I used many adjectives.", 2),
    P("**Write** one thing to improve.", "I will speak more slowly.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma",
  surum=2)

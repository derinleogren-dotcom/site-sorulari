from kit6 import *

# 1
Q("S1", "K5 Hazırlık", "kolay",
  "Elif is going to describe her favourite cartoon character to the class.\n\n**What should she prepare first?**",
  "A list of words about the character's appearance and personality",
  [("A list of her lessons", "Konu dışı."),
   ("Her school timetable", "Konu dışı."),
   ("A map of her town", "Konu dışı.")],
  "Konuşma öncesi sözcük hazırlığı.", "Karakter betimleme.", "Görünüş/kişilik listesi.",
  g=SC(dict(bg="ap_yatak_oda", masa=[(0.35, 0.64, 0.42)], kisiler=[("elif", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.5, 0.645, 0.07)])), tarif="Elif masada hazırlanıyor.", beceri="konuşmaya hazırlık", uzun=True)
# 2
Q("S2", "K2 Betimleme", "orta",
  "The teacher asks: \"What does your sister look like?\"\n\n**Which is the best answer?**",
  "She's tall and she's got long curly hair.",
  [("She's twelve years old.", "Yaş."),
   ("She likes reading.", "İlgi."),
   ("She's at home now.", "Yer.")],
  "look like = görünüş.", "Görünüş sorusu.", "Boy ve saç.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.25, 0.62), ("zeynep", "on_konusan", 0.65, 0.62)])), tarif="Öğretmen soru soruyor.", beceri="betimleme")
# 3
Q("S2", "K2 Kişilik", "orta",
  "Can asks: \"What is your best friend like?\"\n\n**Which is the best answer?**",
  "He's friendly and very funny.",
  [("He's got brown eyes.", "Görünüş."),
   ("He's wearing a cap.", "Giyim."),
   ("He's in 6B.", "Sınıf.")],
  "What is … like? = kişilik.", "Kişilik sorusu.", "Arkadaş canlısı, komik.",
  g=SOHBET("can", "emre", [("sol", "What is your best friend like?"), ("sag", "______")]), uyaran="metin", tarif="Can-Emre sohbet.", beceri="kişilik anlatma")
# 4
Q("S3", "K7 Diyalog sıralama", "orta",
  "(1) Oh, I'm sorry. You should see a doctor.\n(2) What's wrong, Ece?\n(3) Thanks, I will.\n(4) I've got a terrible headache.\n\n**Which is the correct order?**",
  "2 – 4 – 1 – 3",
  [("4 – 2 – 1 – 3", "Önce soru."),
   ("2 – 1 – 4 – 3", "Öneri sorun sonrası."),
   ("2 – 4 – 3 – 1", "Teşekkür sonda.")],
  "Soru-sorun-öneri-teşekkür.", "Diyalog akışı.", "2-4-1-3.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("ece", "on_uzgun", 0.4, 0.62), ("ali", "yan_konusan", 0.65, 0.62)])), tarif="Ece üzgün, Ali soruyor.", beceri="diyalog")
# 5
Q("S5", "K2 Öneri", "orta",
  "Look at the picture. Yusuf says: \"I'm so cold!\"\n\n**What should his friend say?**",
  "You should wear your coat and scarf.",
  [("You should eat ice cream.", "Soğuk."),
   ("You should wear shorts.", "Ters."),
   ("You should open the window.", "Ters.")],
  "should ile uygun öneri.", "Soğuk, kar.", "Mont ve atkı.",
  g=SC(dict(bg="ap_sokak", kisiler=[("yusuf", "on_uzgun", 0.4, 0.62), ("defne", "yan_konusan", 0.68, 0.62)], nesneler=[("mont", 0.85, 0.75, 0.1, "merkez")])), tarif="Yusuf üşüyor.", beceri="öneri verme")
# 6
Q("S4", "K10 Sunum", "orta",
  "Zeynep is presenting her \"Who Am I?\" poster.\n\n**Which sentence is NOT suitable for her talk?**",
  "My brother's bike is broken.",
  [("I've got short black hair.", "Uygun."),
   ("I'm hard-working and helpful.", "Uygun."),
   ("I usually wear jeans and trainers.", "Uygun.")],
  "Sunum konusu dışı cümle.", "Who am I?", "Kardeşin bisikleti.",
  g=SC(dict(bg="ap_sinif", kisiler=[("zeynep", "yan_gosteren", 0.25, 0.62)], nesneler=[("pano_bos", 0.62, 0.4, 0.4, "merkez")])), tarif="Zeynep poster sunuyor.", beceri="sunum")
# 7
Q("S3", "K6 Mesaj ↔ yanıt", "orta",
  "Kerem: \"Is your dad tall?\"\n\n**Which reply is correct?**",
  "No, he isn't. He's quite short.",
  [("Yes, he has.", "be fiili."),
   ("No, he doesn't.", "be fiili."),
   ("Yes, he's got.", "Yanlış kısa yanıt.")],
  "Kısa yanıt be fiiline göre.", "Is…?", "No, he isn't.",
  g=SC(dict(bg="ap_salon", kisiler=[("baba", "on_duz", 0.6, 0.62), ("kerem", "yan_duz", 0.3, 0.62)])), tarif="Kerem ve bir baba.", beceri="kısa yanıt")
# 8
Q("S1", "K3 Görsel", "kolay",
  "Defne wants to talk about the picture.\n\n**Which sentence should she start with?**",
  "In this picture, a girl is wearing a jacket and holding an umbrella.",
  [("In this picture, it is very sunny.", "Yağmur."),
   ("In this picture, a boy is swimming.", "Yok."),
   ("In this picture, there is a cat.", "Yok.")],
  "Görsel betimleme açılışı.", "Yağmurlu, şemsiye.", "Yağmurluk ve şemsiye.",
  g=SC(dict(bg="ap_sokak", kisiler=[("ayse", "yan_semsiyeli", 0.5, 0.62)])), tarif="Yağmurda şemsiyeli kız.", beceri="görsel anlatma", uzun=True)
# 9
Q("S6", "K6 Duygu", "orta",
  "Ali got a bad mark in the Maths exam today.\n\n**Which is the kindest thing to say?**",
  "Don't worry. You can do better next time.",
  [("Ha ha, you're bad at Maths!", "Kaba."),
   ("I don't care.", "Kaba."),
   ("Give me your pen.", "İlgisiz.")],
  "Empati ve destek.", "Üzgün arkadaş.", "Teselli.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ali", "on_uzgun", 0.4, 0.62), ("elif", "yan_konusan", 0.68, 0.62)])), tarif="Üzgün Ali, Elif konuşuyor.", beceri="duygu ifade etme")
# 10
Q("S4", "K11 Grafik", "orta",
  "Emre surveyed his class: \"What is the best quality in a friend?\" He is presenting the chart.\n\n**Which sentence should he say?**",
  "Most students think a friend should be honest.",
  [("Most students think a friend should be funny.", "Funny 6."),
   ("Nobody thinks a friend should be kind.", "Kind 8."),
   ("Kind and funny have the same number.", "8 ≠ 6.")],
  "Grafikten sözlü rapor.", "honest 12, kind 8, funny 6.", "Dürüst en çok.",
  g=CUBUK([12, 8, 6], ["kitap_acik", "kurabiye", "futbol_topu"], 14, 7, adlar=["honest", "kind", "funny"], baslik="The best quality in a friend"), uyaran="grafik", tarif="Arkadaş özelliği anketi.", beceri="sunum")
# 11
Q("S5", "K1 Öncüllü", "zor",
  "Your friend has got a cold. You give advice.\n\n**I.** You should drink warm water.\n**II.** You should stay in bed.\n**III.** You shouldn't go outside without a coat.\n**IV.** You should eat lots of ice cream.\n\n**Which pieces of advice are suitable?**",
  "I, II and III",
  [("Only I", "II ve III de."),
   ("II and IV", "IV uygun değil."),
   ("I, II, III and IV", "IV uygun değil.")],
  "should/shouldn't ile sağlık önerisi.", "Soğuk algınlığı.", "I, II, III.",
  g=SC(dict(bg="ap_yatak_oda", kisiler=[("can", "yan_uyuyan", 0.45, 0.62)], nesneler=[("termometre", 0.75, 0.42, 0.25, "merkez")])), tarif="Can hasta yatakta.", beceri="öneri verme")
# 12
Q("S2", "K8 Model", "orta",
  "In a shop, the assistant asks: \"Can I help you?\"\n\n**What does Ayşe say?**",
  "Yes, please. I'm looking for a red jumper.",
  [("No, I'm a student.", "Uygunsuz."),
   ("I'm fine, thanks.", "Hal sorusu değil."),
   ("It's on Monday.", "İlgisiz.")],
  "Mağaza diyaloğu.", "Can I help you?", "Kazak arıyorum.",
  g=SC(dict(bg="ap_market", kisiler=[("esnaf", "on_duz", 0.65, 0.62), ("ayse", "yan_duz", 0.3, 0.62)])), tarif="Mağazada Ayşe.", beceri="alışveriş konuşması")
# 13
Q("S3", "K2 Soru", "orta",
  "You want to learn about your new classmate's hair.\n\n**Which question do you ask?**",
  "Have you got long or short hair in your photo?",
  [("What do you do on Sundays?", "Konu dışı."),
   ("Where do you live?", "Konu dışı."),
   ("When is your birthday?", "Konu dışı.")],
  "Amaca uygun soru.", "Saç.", "Saç sorusu.",
  uyaran="metin", beceri="soru sorma", uzun=True)
# 14
Q("S6", "K3 Tablo", "orta",
  "Look at Defne's feelings chart for the week.\n\n**What can Defne say?**",
  "I felt happy on Monday, but I was tired on Friday.",
  [("I was sad on Monday.", "Mutlu."),
   ("I felt happy on Friday.", "Yorgun."),
   ("I was angry all week.", "Yok.")],
  "Tablodan duygu anlatımı.", "Mon happy, Fri tired.", "Doğru cümle.",
  g=TABLO(["Day", "Feeling"], [["Monday", "happy"], ["Wednesday", "calm"], ["Friday", "tired"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Duygu tablosu.", beceri="duygu ifade etme", uzun=True)
# 15
Q("S1", "K2 Hazırlık", "orta",
  "Can is going to talk about \"My Hero\" for two minutes.\n\n**Which plan is the best?**",
  "Who the hero is → what he/she looks like → why I admire him/her",
  [("My lessons → my bag → my desk", "Konu dışı."),
   ("Only the hero's name", "Eksik."),
   ("The weather → my pet → my hero", "Dağınık.")],
  "Konuşma planı.", "My Hero.", "Kim-nasıl-neden.",
  g=SC(dict(bg="ap_sinif", kisiler=[("can", "on_konusan", 0.5, 0.62)], dusunce=[(0.62, 0.05, 0.34, 0.3, 0.38, 0.38, ["kitap_acik", "futbol_topu"])])), tarif="Can kahramanını düşünüyor.", beceri="planlama", uzun=True)
# 16
Q("S2", "K2 Anlamadığını söyleme", "kolay",
  "The teacher says a new word: \"generous\". Kerem doesn't understand.\n\n**What should he say?**",
  "Sorry, what does \"generous\" mean?",
  [("I'm generous.", "Anlamadığı sözcük."),
   ("Goodbye!", "Uygunsuz."),
   ("Be quiet!", "Kaba.")],
  "Açıklama isteme.", "Yeni sözcük.", "Ne demek?",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_gosteren", 0.25, 0.62), ("kerem", "on_duz", 0.65, 0.62)])), tarif="Öğretmen ve Kerem.", beceri="açıklama isteme")
# 17
Q("S5", "K2 En uygun", "orta",
  "Look at the picture. Zeynep is going to the beach.\n\n**What should Elif tell her?**",
  "Don't forget your sun hat and sunglasses!",
  [("Don't forget your gloves!", "Kış."),
   ("Take your woolly hat!", "Kış."),
   ("You should wear a coat!", "Sıcak.")],
  "Duruma uygun hatırlatma.", "Sahil, güneş.", "Şapka, gözlük.",
  g=SC(dict(bg="ap_sahil", kisiler=[("zeynep", "on_duz", 0.4, 0.62), ("elif", "yan_konusan", 0.15, 0.62)], nesneler=[("gunes_sapkasi", 0.7, 0.78, 0.1, "merkez"), ("gunes_gozlugu", 0.82, 0.82, 0.08, "merkez")])), tarif="Sahilde Zeynep, Elif.", beceri="öneri verme")
# 18
Q("S4", "K10 Anlatım", "zor",
  "Read Ece's speaking notes. She is describing her grandmother.\n\n**Which sentence uses all the notes?**",
  "My grandmother is short, she's got grey hair, and she's very kind.",
  [("My grandmother is tall and she's got blond hair.", "Notlara aykırı."),
   ("My grandmother is kind.", "Eksik."),
   ("My grandmother has got grey hair and she is lazy.", "kind.")],
  "Notlardan sözlü anlatım.", "short / grey hair / kind.", "Tüm notlar.",
  g=BELGE("Speaking Notes", "• short\n• grey hair\n• kind", ["kalem"], kisi="ece", renk="#FFF0C9"), uyaran="belge", tarif="Ece'nin notları.", beceri="anlatım", uzun=True)
# 19
Q("S6", "K2 Yansıtma", "orta",
  "After her talk, Elif thinks about her speaking.\n\n**Which sentence is a self-assessment?**",
  "I spoke clearly, but I need to look at the audience more.",
  [("My friend is tall.", "Bilgi."),
   ("Today is Tuesday.", "Bilgi."),
   ("I'm wearing a jacket.", "Bilgi.")],
  "Öz değerlendirme.", "need to … more.", "Değerlendirme cümlesi.",
  uyaran="metin", uzun=True, beceri="yansıtma")
# 20
Q("S3", "K8 Telefon", "orta",
  "Ayşe calls Defne: \"Let's meet at the park. How can I find you?\"\n\n**Which is the best answer?**",
  "I'm wearing a red jacket and blue jeans.",
  [("I like the park.", "Tanıma bilgisi yok."),
   ("I'm twelve.", "Yetersiz."),
   ("It's sunny.", "İlgisiz.")],
  "Amaca uygun yanıt.", "Tanınma.", "Giysi tarifi.",
  g=SC(dict(bg="ap_park", kisiler=[("defne", "yan_telefon", 0.45, 0.62)])), tarif="Parkta telefonla konuşan kız.", beceri="telefon konuşması")

# ---------------- OYSS
OY("S4", "OYSS (görselli)", "orta",
   "Look at the picture. You are going to describe this person to your class.",
   [P("**Write** three sentences you will say: appearance, clothes, personality.", "He has got a moustache and short hair. He is wearing a cap, a checked shirt and boots. He is hard-working.", 6, "Her cümle 2 puan.")],
   "Sözlü betimleme hazırlığı.", g=SC(dict(bg="ap_tarla", kisiler=[("ciftci", "on_duz", 0.5, 0.62)])), tarif="Tarlada bir çiftçi.", beceri="betimleme")
OY("S5", "OYSS (görselli)", "orta",
   "Your friend says: \"I've got a stomachache.\" **Write** what you say.",
   [P("**Write** two pieces of advice with should / shouldn't.", "You should drink some tea. You shouldn't eat junk food.", 4, "Her öneri 2 puan.")],
   "Öneri.", g=SOHBET("defne", "emre", [("sag", "I've got a stomachache."), ("sol", "______")]), tarif="Emre karın ağrısını söylüyor.", beceri="öneri verme")
OY("S2", "OYSS (görselli)", "kolay",
   "Look at the profile card. Your friend asks you about Ayşe.",
   [P("**Write** the answer to: \"What does Ayşe look like?\"", "She has got long brown hair and green eyes.", 2),
    P("**Write** the answer to: \"What is she like?\"", "She is helpful and shy.", 2)],
   "Görünüş ve kişilik.", g=TABLO(["Ayşe", ""], [["Hair", "long, brown"], ["Eyes", "green"], ["Personality", "helpful, shy"]], punto=36, renk="#D9F0D3"), uyaran="tablo", tarif="Ayşe'nin profil kartı.", beceri="betimleme")
OY("S3", "OYSS (bağlam)", "orta",
   "You are in a clothes shop. You want a T-shirt.",
   [P("**Write** what you say to the shop assistant (two sentences).", "Hello. I'm looking for a blue T-shirt, size medium.", 2),
    P("**Write** a question about the price.", "How much is it?", 2)],
   "Mağaza diyaloğu.", uyaran="metin", beceri="alışveriş konuşması")
OY("S6", "OYSS (bağlam)", "orta",
   "You talked about your best friend in class.",
   [P("**Write** one thing you did well.", "I used many adjectives.", 2),
    P("**Write** one thing to improve.", "I will speak more slowly.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")

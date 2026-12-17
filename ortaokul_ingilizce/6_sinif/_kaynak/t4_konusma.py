from t4_ortak import *
# 1
Q("S1", "K5 Hazırlık", "kolay", "Ece is going to talk about her mother's job in class.\n\n**What should she prepare first?**", "Notes about the job, workplace and daily routine",
  [("A list of her favourite foods", "Konu dışı."), ("Her holiday photos", "Konu dışı."), ("A football schedule", "Konu dışı.")],
  "Konuşma öncesi not.", "Konu: mother's job.", "İş notları.", g=SC(dict(bg="ap_yatak_oda", masa=[(0.35, 0.64, 0.42)], kisiler=[("ece", "yan_oturan", 0.3, 0.56)], nesneler=[("kalem", 0.5, 0.645, 0.07)])), tarif="Ece masada not alıyor.", beceri="hazırlık", uzun=True)
# 2
Q("S2", "K2 Meslek sorma", "kolay", "You want to learn your new friend's father's job.\n\n**What do you ask?**", "What does your father do?",
  [("Where is your father?", "Yer."), ("How old is your father?", "Yaş."), ("Is your father tall?", "Görünüş.")],
  "Meslek sorusu.", "What does…do?", "Doğru soru.", g=SC(dict(bg="ap_okul_bahce", kisiler=[("kerem", "yan_duz", 0.35, 0.62), ("yusuf", "on_duz", 0.62, 0.62)])), tarif="İki çocuk bahçede.", beceri="soru sorma")
# 3
Q("S3", "K6 Mesaj ↔ yanıt", "orta", "Defne: \"Where does your mum work?\"\n\n**Which reply is correct?**", "She works at a bank in the city centre.",
  [("She is a bank.", "Yanlış."), ("Yes, she does.", "Wh- sorusu."), ("At eight o'clock.", "Zaman.")],
  "Where → yer.", "Yer yanıtı.", "Bankada.", g=SOHBET("defne", "elif", [("sol", "Where does your mum work?"), ("sag", "______")]), uyaran="metin", tarif="Defne-Elif sohbet.", beceri="yanıt verme")
# 4
Q("S3", "K7 Diyalog sıralama", "orta", "(1) He's a pilot.\n(2) Wow! Does he travel a lot?\n(3) What does your dad do?\n(4) Yes, he flies to a different country every week.\n\n**Which is the correct order?**", "3 – 1 – 2 – 4",
  [("1 – 3 – 2 – 4", "Önce soru."), ("3 – 2 – 1 – 4", "Önce yanıt."), ("3 – 1 – 4 – 2", "Soru önce.")],
  "Diyalog akışı.", "Soru-yanıt-soru-yanıt.", "3-1-2-4.", g=SC(dict(bg="ap_sehir", kisiler=[("can", "yan_konusan", 0.3, 0.62), ("emre", "on_duz", 0.6, 0.62)], nesneler=[("ucak", 0.75, 0.2, 0.25, "merkez")])), tarif="İki çocuk, gökte uçak.", beceri="diyalog")
# 5
Q("S4", "K10 Sunum", "orta", "Kerem is presenting \"My Dream Job: Firefighter\".\n\n**Which sentence is NOT suitable for his talk?**", "My cousin has got a new bike.",
  [("Firefighters work at fire stations.", "Uygun."), ("They put out fires and save people.", "Uygun."), ("I want to be brave and help people.", "Uygun.")],
  "Konu dışı cümle.", "Firefighter.", "Bisiklet cümlesi.", g=SC(dict(bg="ap_sinif", kisiler=[("kerem", "on_gosteren", 0.3, 0.62), ("itfaiye", "on_duz", 0.65, 0.62)])), tarif="Kerem sınıfta itfaiyeciyi tanıtıyor.", beceri="sunum")
# 6
Q("S5", "K2 Bilgi verme", "orta", "A visitor asks: \"Excuse me, where can I find a doctor?\"\n\n**Which answer is the most helpful?**", "Go to the hospital on Green Street. It's next to the park.",
  [("I don't like doctors.", "Kaba/ilgisiz."), ("My mum is a teacher.", "İlgisiz."), ("Doctors wear white coats.", "Yer yok.")],
  "Yardımcı bilgi.", "Yer tarifi.", "Hastane tarifi.", g=SC(dict(bg="ap_sokak", kisiler=[("dede", "yan_duz", 0.3, 0.62), ("zeynep", "yan_gosteren", 0.6, 0.62)], nesneler=[("hastane", 0.85, 0.45, 0.2, "merkez")])), tarif="Zeynep yaşlı adama hastaneyi gösteriyor.", beceri="bilgi verme", uzun=True)
# 7
Q("S2", "K8 Model", "orta", "Your friend says: \"My mum is a nurse. She works at night.\"\n\n**What is the best follow-up question?**", "When does she sleep?",
  [("What's your name?", "Bağlamsız."), ("Is she a nurse?", "Söylendi."), ("Do you like pizza?", "İlgisiz.")],
  "Sohbeti sürdüren soru.", "Gece çalışır.", "Ne zaman uyur?", g=SC(dict(bg="ap_okul_bahce", kisiler=[("ayse", "on_konusan", 0.38, 0.62), ("ali", "yan_duz", 0.65, 0.62)])), tarif="Ayşe anlatıyor, Ali dinliyor.", beceri="sohbet sürdürme")
# 8
Q("S1", "K3 Görsel", "kolay", "Elif wants to talk about the picture.\n\n**Which sentence should she start with?**", "In this picture, there is a farmer with his tractor in a field.",
  [("In this picture, a pilot is flying.", "Tarla."), ("In this picture, children are swimming.", "Tarla."), ("In this picture, a doctor is in a hospital.", "Tarla.")],
  "Görsel betimleme.", "Tarla, traktör.", "Çiftçi ve traktör.", g=SC(dict(bg="ap_tarla", kisiler=[("ciftci", "on_duz", 0.3, 0.62)], nesneler=[("traktor", 0.68, 0.62, 0.3, "merkez")])), tarif="Tarlada çiftçi ve traktör.", beceri="görsel anlatma", uzun=True)
# 9
Q("S6", "K6 Duygu", "orta", "Yusuf says: \"My dad works in another city. I miss him a lot.\"\n\n**What is the kindest reply?**", "I understand. Maybe you can video-call him every evening.",
  [("So what?", "Kaba."), ("My dad is at home.", "Empati yok."), ("Let's play football now.", "Konuyu değiştirir.")],
  "Empati.", "Özlem.", "Anlayış + öneri.", g=SC(dict(bg="ap_salon", kisiler=[("yusuf", "on_uzgun", 0.4, 0.62), ("can", "yan_konusan", 0.68, 0.62)])), tarif="Üzgün Yusuf, Can konuşuyor.", beceri="duygu", uzun=True)
# 10
Q("S4", "K11 Grafik", "orta", "Defne surveyed her class: \"Where do you want to live in the future?\" She presents the chart.\n\n**Which sentence should she say?**", "Most students want to live in a detached house.",
  [("Most students want to live in a flat.", "7."), ("Nobody wants a wooden house.", "4."), ("Flats and wooden houses have the same number.", "7 ≠ 4.")],
  "Grafikten rapor.", "detached 12, flat 7, wooden 4.", "Müstakil.",
  g=CUBUK([7, 12, 4], ["apartman", "mustakil_ev", "ahsap_ev"], 14, 7, adlar=["flat", "detached house", "wooden house"], baslik="Our future homes"), uyaran="grafik", tarif="Gelecek ev anketi.", beceri="sunum")
# 11
Q("S5", "K1 Öncüllü", "zor", "Your cousin wants to be a vet. You give advice.\n\n**I.** You should love animals.\n**II.** You should study Science hard.\n**III.** You shouldn't go to school.\n\n**Which pieces of advice are suitable?**", "I and II",
  [("Only III", "Uygun değil."), ("II and III", "III uygun değil."), ("I, II and III", "III uygun değil.")],
  "Uygun öneri.", "Veteriner.", "I ve II.", g=SC(dict(bg="ap_salon", kisiler=[("elif", "yan_kedi_kucakta", 0.4, 0.62)], nesneler=[("kopek", 0.7, 0.72, 0.15, "merkez")])), tarif="Elif kucağında kedi, köpek.", beceri="öneri")
# 12
Q("S3", "K2 Kısa yanıt", "orta", "Zeynep: \"Do your grandparents live in a village?\"\n\n**Which reply is correct?**", "Yes, they do. They live in a stone house.",
  [("Yes, they are.", "Do sorusu."), ("Yes, they does.", "Çoğul."), ("No, they isn't.", "Yanlış.")],
  "Kısa yanıt.", "Do…? → they do.", "Doğru yanıt.", g=SC(dict(bg="ap_koy", kisiler=[("dede", "on_duz", 0.2, 0.62), ("nine", "on_duz", 0.8, 0.62)], nesneler=[("koy_evi", 0.5, 0.52, 0.3, "merkez")])), tarif="Köyde dede-nine ve taş ev.", beceri="kısa yanıt")
# 13
Q("S2", "K2 Anlamadığını söyleme", "kolay", "The guest speaker says: \"I'm an architect.\" Ali doesn't know the word.\n\n**What should he say?**", "Sorry, what does an architect do?",
  [("I'm an architect too.", "Yanlış."), ("Bye!", "Kaba."), ("Be quiet, please.", "Kaba.")],
  "Açıklama isteme.", "Yeni sözcük.", "Ne iş yapar?", g=SC(dict(bg="ap_sinif", kisiler=[("baba", "yan_gosteren", 0.25, 0.62), ("ali", "on_duz", 0.65, 0.62)])), tarif="Konuk konuşmacı ve Ali.", beceri="açıklama isteme")
# 14
Q("S6", "K3 Tablo", "orta", "Look at Can's survey about jobs.\n\n**What can Can say?**", "I think being a doctor is difficult but important.",
  [("I think being a doctor is easy.", "difficult."), ("I think being a doctor isn't important.", "important."), ("I think being a pilot is boring.", "exciting.")],
  "Tablodan görüş.", "doctor: difficult, important.", "Doğru cümle.", g=TABLO(["Job", "My opinion"], [["doctor", "difficult, important"], ["pilot", "exciting"], ["farmer", "tiring"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Meslek görüşleri tablosu.", beceri="görüş bildirme", uzun=True)
# 15
Q("S1", "K2 Hazırlık", "orta", "Emre is going to interview a firefighter.\n\n**Which question list is the best?**", "Where do you work? · When do you start? · What do you do every day?",
  [("What's your favourite colour? · Do you like cats?", "Konu dışı."), ("Only: What's your name?", "Eksik."), ("Do you like pizza? · Where is your car?", "Konu dışı.")],
  "Röportaj hazırlığı.", "İş, yer, rutin.", "İş soruları.", g=SC(dict(zemin_renk="#FDECEA", kisiler=[("emre", "yan_konusan", 0.25, 0.8), ("itfaiye", "on_duz", 0.55, 0.8)], nesneler=[("itfaiye_bina", 0.85, 0.45, 0.25, "merkez")])), tarif="Emre itfaiyeciyle röportaj.", beceri="planlama", uzun=True)
# 16
Q("S4", "K10 Anlatım", "zor", "Read Ayşe's speaking notes about her uncle.\n\n**Which sentence uses all the notes?**", "My uncle is a builder. He works at building sites and he starts at seven.",
  [("My uncle is a builder.", "Eksik."), ("My uncle works in an office at nine.", "Notlara aykırı."), ("My uncle is a pilot and starts at seven.", "builder.")],
  "Notlardan anlatım.", "builder / building sites / 7 a.m.", "Tüm notlar.", g=BELGE("Speaking Notes", "• uncle: builder\n• building sites\n• starts at 7 a.m.", ["tugla_dik_yatay"], kisi="ayse", renk="#FFF0C9"), uyaran="belge", tarif="Ayşe'nin notları.", beceri="anlatım", uzun=True)
# 17
Q("S5", "K2 En uygun", "orta", "Your friend is moving to a flat on the tenth floor.\n\n**What can you say?**", "That's great! You can see the whole city from there.",
  [("You should wear a coat.", "İlgisiz."), ("I've got a headache.", "İlgisiz."), ("Doctors work at night.", "İlgisiz.")],
  "Uygun tepki.", "Yeni daire.", "Olumlu yorum.", g=SC(dict(bg="ap_sehir", kisiler=[("defne", "on_mutlu", 0.3, 0.62), ("elif", "yan_konusan", 0.6, 0.62)])), tarif="Şehirde iki kız.", beceri="tepki verme")
# 18
Q("S3", "K8 Telefon", "orta", "Ali calls his mum's office. The receptionist answers.\n\n**What should Ali say?**", "Hello, can I speak to Mrs Demir, please?",
  [("Give me my mum!", "Kaba."), ("Who are you?", "Kaba."), ("Goodbye.", "Uygunsuz.")],
  "Kibar telefon dili.", "Ofis telefonu.", "Kibar istek.", g=SC(dict(bg="ap_salon", kisiler=[("ali", "yan_telefon", 0.4, 0.62)])), tarif="Ali telefonla arıyor.", beceri="telefon konuşması")
# 19
Q("S6", "K2 Yansıtma", "orta", "After her talk about her mother's job, Ece thinks about her speaking.\n\n**Which sentence is a self-assessment?**", "I explained the routine well, but I need to speak more loudly.",
  [("My mum is a lawyer.", "Bilgi."), ("Lawyers work in courts.", "Bilgi."), ("It's Friday.", "Bilgi.")],
  "Öz değerlendirme.", "need to…", "Değerlendirme.", uyaran="metin", uzun=True, beceri="yansıtma")
# 20
Q("S2", "K6 Rol oyunu", "orta", "Look at the picture. You are the shop assistant.\n\n**What do you say first?**", "Good morning! Can I help you?",
  [("Go away!", "Kaba."), ("I'm tired.", "Uygunsuz."), ("What's your job?", "Bağlam dışı.")],
  "Mesleğe uygun konuşma.", "Dükkan.", "Karşılama.", g=SC(dict(bg="ap_market", kisiler=[("esnaf", "on_duz", 0.65, 0.62), ("nine", "yan_duz", 0.3, 0.62)])), tarif="Dükkanda esnaf ve yaşlı kadın.", beceri="rol oyunu")

# ---------------- OYSS
OY("S4", "OYSS (görselli)", "orta", "Look at the picture. You are going to talk about this person's job.",
   [P("**Write** three sentences you will say: job, workplace, routine.", "He is a factory worker. He works in a car factory. He wears a helmet and starts work at seven.", 6, "Her cümle 2 puan.")],
   "Sözlü anlatım hazırlığı.", g=SC(dict(zemin_renk="#E8EEF5", kisiler=[("isci", "yan_gosteren", 0.25, 0.8)], nesneler=[("fabrika", 0.65, 0.5, 0.45, "merkez"), ("araba_mavi", 0.85, 0.8, 0.15, "merkez")])), tarif="İşçi, fabrika, araba.", beceri="anlatım")
OY("S2", "OYSS (görselli)", "orta", "Look at the profile. A friend asks you about Mr Arı.",
   [P("**Write** the answer to: \"What does Mr Arı do?\"", "He is a beekeeper.", 2),
    P("**Write** the answer to: \"Where does he live?\"", "He lives in a wooden house in the mountains.", 2)],
   "Bilgi verme.", g=TABLO(["Mr Arı", ""], [["Job", "beekeeper"], ["Home", "wooden house"], ["Place", "mountains"]], punto=36, renk="#FFF0C9"), uyaran="tablo", tarif="Bay Arı profili.", beceri="bilgi verme")
OY("S5", "OYSS (görselli)", "orta", "Your friend says: \"My mum works very long hours. She is always tired.\"",
   [P("**Write** two suggestions for your friend.", "You should help her at home. You can make her a cup of tea.", 4, "Her öneri 2 puan.")],
   "Öneri.", g=SOHBET("kerem", "ece", [("sol", "My mum works very long hours. She is always tired."), ("sag", "______")]), tarif="Kerem-Ece sohbeti.", beceri="öneri")
OY("S3", "OYSS (bağlam)", "orta", "You are interviewing a nurse for the school newspaper.",
   [P("**Write** two questions about her job routine.", "When do you start work? What do you do every day?", 4, "Her doğru soru 2 puan; yardımcı eksik: 1.")],
   "Röportaj.", uyaran="metin", beceri="soru sorma")
OY("S6", "OYSS (bağlam)", "orta", "You talked about your dream job in class.",
   [P("**Write** one thing you did well.", "I gave many details.", 2),
    P("**Write** one thing to improve.", "I will look at my friends more.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")

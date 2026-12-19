from t4_ortak import *
# 1
Q("S1", "K5 Hazırlık", "kolay", "Ece is going to talk about her mother's job in class next week, and Ms Kaya gives her a task card.\n\n**What should Ece prepare first, according to the task card?**", "Notes about the job, workplace and daily routine",
  [("A list of her favourite foods", "Konu dışı."), ("Her holiday photos", "Konu dışı."), ("A football schedule", "Konu dışı.")],
  "Konuşma öncesi not.", 'Görev kartı: iş, iş yeri, günlük rutin + kısa not hazırla.', "İş notları.", g=BELGE("Speaking Task · A Family Member's Job", "Talk for 2 minutes about:\n1. the job\n2. the workplace\n3. the daily routine\nTip: Prepare short notes. Don't read a long text!", ["kalem", "saat_duvar"], kisi="ogrt_k", renk="#E2F7D5", punto=48), tarif='Konuşma görev kartı.', beceri="hazırlık", uzun=True,
  surum=2,
  uyaran='belge')
# 2
Q("S2", "K2 Meslek sorma", "kolay", 'Kerem is helping a new student, Yusuf, fill in his school form. One piece of information is missing.\n\n**Which question should Kerem ask to complete the form?**', "What does your father do?",
  [("Where is your father?", "Yer."), ("How old is your father?", "Yaş."), ("Is your father tall?", "Görünüş.")],
  "Meslek sorusu.", 'Formda babanın mesleği boş → What does your father do?', "Doğru soru.", g=KARTLAR([("yusuf", "New Student Form · Yusuf Ak", [("Class:", "6B"), ("Address:", "12 Lale Street"), ("Mother's job:", "nurse"), ("Father's job:", "?")], "kalem")], su=1, W=900, H=780, punto=36, renk="#D7F0FF"), tarif='Yeni öğrenci formu: babanın mesleği eksik.', beceri="soru sorma",
  surum=2,
  uyaran='belge')
# 3
Q("S3", "K6 Mesaj ↔ yanıt", "orta", 'Defne asks Elif, "Where does your mum work?" Elif shows her mum\'s job card.\n\n**Which reply matches the information on the card?**', "She works at a bank in the city centre.",
  [("She is a bank.", "Yanlış."), ("Yes, she does.", "Wh- sorusu."), ("At eight o'clock.", "Zaman.")],
  "Where → yer.", 'Kart: anne şehir merkezindeki bir bankada çalışıyor.', "Bankada.", g=KARTLAR([("anne", "Elif's Mum · Mrs Selin", [("Job:", "bank clerk"), ("Workplace:", "a bank in the city centre"), ("Starts work:", "9 a.m.")], None)], su=1, W=900, H=700, punto=36, renk="#FFF3C4"), uyaran='belge', tarif="Elif'in annesinin iş kartı.", beceri="yanıt verme",
  surum=2)
# 4
Q("S3", "K7 Diyalog sıralama", "orta", 'Can and Emre are practising a dialogue for the English club, but their speech cards are mixed up.\n\n**Which order of the cards makes a correct dialogue?**', "3 – 1 – 2 – 4",
  [("1 – 3 – 2 – 4", "Önce soru."), ("3 – 2 – 1 – 4", "Önce yanıt."), ("3 – 1 – 4 – 2", "Soru önce.")],
  "Diyalog akışı.", 'Kartlar: soru (3) → yanıt (1) → takip sorusu (2) → yanıt (4).', "3-1-2-4.", g=PANO("Mixed-up Speech Cards", [("ucak", "(1) He's a pilot.", "#FFF6B3"), ("dunya_kure", "(2) Wow! Does he travel a lot?", "#D7F0FF"), ("emre_on_duz", "(3) What does your dad do?", "#E2F7D5"), ("can_on_duz", "(4) Yes, he flies to a different country every week.", "#FDE2E4")]), tarif='Karışık konuşma kartları panosu.', beceri="diyalog",
  surum=2,
  uyaran='belge')
# 5
Q("S4", "K10 Sunum", "orta", 'Kerem is presenting "My Dream Job: Firefighter" with the slide in the picture.\n\n**Which sentence is <u>NOT</u> suitable for Kerem\'s talk?**', "My cousin has got a new bike.",
  [("Firefighters work at fire stations.", "Uygun."), ("They put out fires and save people.", "Uygun."), ("I want to be brave and help people.", "Uygun.")],
  "Konu dışı cümle.", 'Slayt: itfaiyecinin iş yeri, işi, neden bu mesleği istediği; kuzenin bisikleti konu dışı.', "Bisiklet cümlesi.", g=ILAN("My Dream Job: Firefighter", "• Where do firefighters work?\n• What do they do every day?\n• Why do I want this job?", sahne=dict(bg="ap_sinif", kisiler=[("kerem", "on_gosteren", 0.3, 0.62), ("itfaiye", "on_duz", 0.68, 0.62)]), renk="#FBE3E3", alt="Kerem · 6A"), tarif="Kerem'in sunum slaydı: üç başlık.", beceri="sunum",
  surum=2,
  uyaran='belge')
# 6
Q("S5", "K2 Bilgi verme", "orta", 'Zeynep is walking with her grandpa when a visitor stops them: "Excuse me, where can I find a doctor?"\n\n**Which answer helps the visitor most, according to the picture?**', "Go to the hospital on Green Street. It's next to the park.",
  [("I don't like doctors.", "Kaba/ilgisiz."), ("My mum is a teacher.", "İlgisiz."), ("Doctors wear white coats.", "Yer yok.")],
  "Yardımcı bilgi.", "Yer tarifi.", "Hastane tarifi.", g=SC(dict(bg="ap_sokak", kisiler=[("dede", "yan_duz", 0.3, 0.62), ("zeynep", "yan_gosteren", 0.6, 0.62)], nesneler=[("hastane", 0.85, 0.45, 0.2, "merkez")])), tarif="Zeynep yaşlı adama hastaneyi gösteriyor.", beceri="bilgi verme", uzun=True,
  surum=2)
# 7
Q("S2", "K8 Model", "orta", 'Ayşe is telling Ali about her mum, and she shows him an information card: "My mum is a nurse. She works at night."\n\n**Which follow-up question asks about the missing information on the card?**', "When does she sleep?",
  [("What's your name?", "Bağlamsız."), ("Is she a nurse?", "Söylendi."), ("Do you like pizza?", "İlgisiz.")],
  "Sohbeti sürdüren soru.", "Kart: gece çalışıyor; uyku zamanı '?' → When does she sleep?", "Ne zaman uyur?", g=KARTLAR([(None, "Ayşe's Mum", [("Job:", "nurse"), ("Workplace:", "Şehir Hospital"), ("Works:", "at night, 8 p.m. – 8 a.m."), ("Sleeps:", "?")], "saat_duvar")], su=1, W=900, H=780, punto=36, renk="#FDE2E4"), tarif="Ayşe'nin annesinin bilgi kartı; uyku saati eksik.", beceri="sohbet sürdürme",
  surum=2,
  uyaran='belge')
# 8
Q("S1", "K3 Görsel", "kolay", 'Elif is going to describe a photo from her summer holiday in the village.\n\n**Which sentence should Elif start with, according to the photo?**', 'In this picture, there is a farmer with his animals in a field.',
  [('In this picture, a pilot is flying.', 'Fotoğrafta pilot yok.'),
      ('In this picture, children are swimming.', 'Fotoğrafta çocuk ya da deniz yok.'),
      ('In this picture, a doctor is in a hospital.', 'Fotoğraf tarlada; doktor yok.')],
  'Görseli betimlemeye genel bir cümleyle başlama.', 'Fotoğraf: tarlada çiftçi, inek ve koyunlar.', 'Çiftçi ve hayvanları tarlada.', g=SC(dict(bg="ap_tarla", kisiler=[("ciftci", "yan_gosteren", 0.25, 0.62)], nesneler=[("inek", 0.55, 0.66, 0.22, "merkez"), ("koyun", 0.78, 0.72, 0.14, "merkez"), ("tavuk", 0.9, 0.82, 0.07, "merkez")])), tarif='Tarlada çiftçi, inek, koyun ve tavuk.', beceri="görsel anlatma", uzun=True,
  surum=2,
  uyaran='gorsel')
# 9
Q("S6", "K6 Duygu", "orta", 'Yusuf looks sad in the living room, and he tells Can why.\n\n**What is the kindest reply to Yusuf?**', "I understand. Maybe you can video-call him every evening.",
  [("So what?", "Kaba."), ("My dad is at home.", "Empati yok."), ("Let's play football now.", "Konuyu değiştirir.")],
  "Empati.", 'Balon: babası başka şehirde çalışıyor, onu özlüyor → anlayış + öneri.', "Anlayış + öneri.", g=SAHNE_BALON(dict(bg="ap_salon", kisiler=[("yusuf", "on_uzgun", 0.38, 0.62), ("can", "yan_duz", 0.7, 0.62, True)]), [(0.04, 0.04, 0.54, 0.22, 0.36, 0.32, "My dad works in another city now. I miss him a lot.")], ad_etiket=[("Yusuf", 0.38, 0.96), ("Can", 0.7, 0.96)]), tarif="Üzgün Yusuf derdini Can'a anlatıyor.", beceri="duygu", uzun=True,
  surum=2,
  uyaran='gorsel')
# 10
Q("S4", "K11 Grafik", "orta", 'Defne asked her class, "Where do you want to live in the future?" Now she is presenting the chart.\n\n**Which sentence should Defne say about her chart?**', "Most students want to live in a detached house.",
  [("Most students want to live in a flat.", "7."), ("Nobody wants a wooden house.", "4."), ("Flats and wooden houses have the same number.", "7 ≠ 4.")],
  "Grafikten rapor.", "detached 12, flat 7, wooden 4.", "Müstakil.",
  g=CUBUK([7, 12, 4], ["apartman", "mustakil_ev", "ahsap_ev"], 14, 7, adlar=["flat", "detached house", "wooden house"], baslik="Our future homes"), uyaran="grafik", tarif="Gelecek ev anketi.", beceri="sunum",
  surum=2)
# 11
Q("S5", "K1 Öncüllü", "zor", "Your cousin wants to be a vet. You read a job profile together, and then you give her advice.\n\n**I.** You should love animals.\n**II.** You should study Science hard.\n**III.** You shouldn't go to school.\n\n**Which pieces of advice match the job profile?**", "I and II",
  [("Only III", "Uygun değil."), ("II and III", "III uygun değil."), ("I, II and III", "III uygun değil.")],
  "Uygun öneri.", 'Profil: hayvanlarla çalışır, üniversitede Fen okur, hayvanları sever → I ve II.', "I ve II.", g=ILAN("Job Profile: Vet", "• works with cats, dogs and farm animals\n• studies Science at university for 5 years\n• is patient, kind and loves animals", sahne=dict(bg="ap_salon", kisiler=[("elif", "yan_kedi_kucakta", 0.4, 0.62)], nesneler=[("kopek", 0.75, 0.72, 0.18, "merkez")]), renk="#E2F7D5"), tarif='Veteriner meslek profili.', beceri="öneri",
  surum=2,
  uyaran='belge')
# 12
Q("S3", "K2 Kısa yanıt", "orta", 'Zeynep is looking at Defne\'s poster about her grandparents\' village. She asks: "Do your grandparents live in a village?"\n\n**Which reply is correct and matches Defne\'s poster?**', "Yes, they do. They live in a stone house.",
  [("Yes, they are.", "Do sorusu."), ("Yes, they does.", "Çoğul."), ("No, they isn't.", "Yanlış.")],
  "Kısa yanıt.", 'Afiş: köyde taş evde yaşıyorlar → Yes, they do. They live in a stone house.', "Doğru yanıt.", g=ILAN("My Grandparents' Village", "• Village: Yeşilköy, Bolu\n• Home: a stone house\n• Animals: chickens and a cow\n• Grandpa: a retired farmer", sahne=dict(bg="ap_koy", kisiler=[("dede", "on_duz", 0.2, 0.62), ("nine", "on_duz", 0.8, 0.62)], nesneler=[("koy_evi", 0.5, 0.52, 0.3, "merkez")]), renk="#FFF0C9"), tarif="Defne'nin dedesiyle ninesinin köyü afişi.", beceri="kısa yanıt",
  surum=2,
  uyaran='belge')
# 13
Q("S2", "K2 Anlamadığını söyleme", "kolay", "It is Career Day at school, and Ali reads the poster about the guest speaker. He doesn't know the job in the poster.\n\n**What should Ali say to the guest speaker?**", "Sorry, what does an architect do?",
  [("I'm an architect too.", "Yanlış."), ("Bye!", "Kaba."), ("Be quiet, please.", "Kaba.")],
  "Açıklama isteme.", 'Afiş: konuk mimar (architect); Ali sözcüğü bilmiyor → açıklama ister.', "Ne iş yapar?", g=ILAN("Career Day · Guest Speaker", "Name: Mr Kaan Er\nJob: architect\nTime: 10.30\nPlace: school hall\nBring your questions!", sahne=dict(bg="ap_sinif", kisiler=[("baba", "yan_gosteren", 0.3, 0.62), ("ali", "on_duz", 0.7, 0.62)]), renk="#D7F0FF"), tarif='Kariyer günü konuk konuşmacı afişi.', beceri="açıklama isteme",
  surum=2,
  uyaran='belge')
# 14
Q("S6", "K3 Tablo", "orta", 'Can asked his family about three jobs and wrote their opinions in a table.\n\n**Which sentence can Can say, according to his table?**', "I think being a doctor is difficult but important.",
  [("I think being a doctor is easy.", "difficult."), ("I think being a doctor isn't important.", "important."), ("I think being a pilot is boring.", "exciting.")],
  "Tablodan görüş.", "doctor: difficult, important.", "Doğru cümle.", g=TABLO(["Job", "My opinion"], [["doctor", "difficult, important"], ["pilot", "exciting"], ["farmer", "tiring"]], punto=36, renk="#E1F0FA"), uyaran="tablo", tarif="Meslek görüşleri tablosu.", beceri="görüş bildirme", uzun=True,
  surum=2)
# 15
Q("S1", "K2 Hazırlık", "orta", 'Emre is going to interview a firefighter for the school newspaper. His editor gives him an interview plan.\n\n**Which question list follows the interview plan best?**', "Where do you work? · When do you start? · What do you do every day?",
  [("What's your favourite colour? · Do you like cats?", "Konu dışı."), ("Only: What's your name?", "Eksik."), ("Do you like pizza? · Where is your car?", "Konu dışı.")],
  "Röportaj hazırlığı.", 'Plan: iş yeri, başlama saati, günlük rutin sorulacak.', "İş soruları.", g=KARTLAR([("emre", "Interview Plan · School Newspaper", [("Guest:", "a firefighter"), ("Ask about:", "workplace"), ("Ask about:", "start time"), ("Ask about:", "daily routine"), ("Time:", "10 minutes")], "itfaiye_bina")], su=1, W=900, H=820, punto=34, renk="#FBE3E3"), tarif='Okul gazetesi röportaj planı.', beceri="planlama", uzun=True,
  surum=2,
  uyaran='belge')
# 16
Q("S4", "K10 Anlatım", "zor", "Ayşe is going to talk about her uncle, and she has written speaking notes.\n\n**Which sentence uses all of Ayşe's notes?**", "My uncle is a builder. He works at building sites and he starts at seven.",
  [("My uncle is a builder.", "Eksik."), ("My uncle works in an office at nine.", "Notlara aykırı."), ("My uncle is a pilot and starts at seven.", "builder.")],
  "Notlardan anlatım.", "builder / building sites / 7 a.m.", "Tüm notlar.", g=BELGE("Speaking Notes", "• uncle: builder\n• building sites\n• starts at 7 a.m.", ["tugla_dik_yatay"], kisi="ayse", renk="#FFF0C9"), uyaran="belge", tarif="Ayşe'nin notları.", beceri="anlatım", uzun=True,
  surum=2)
# 17
Q("S5", "K2 En uygun", "orta", "Elif's family is moving to the flat in the advert. Elif shows the advert to Defne.\n\n**What can Defne say to Elif, according to the advert?**", "That's great! You can see the whole city from there.",
  [("You should wear a coat.", "İlgisiz."), ("I've got a headache.", "İlgisiz."), ("Doctors work at night.", "İlgisiz.")],
  "Uygun tepki.", 'İlan: 10. kat, tüm şehrin manzarası → You can see the whole city.', "Olumlu yorum.", g=ILAN("New Flat for Rent", "• 10th floor\n• great view of the whole city\n• 3 bedrooms and a lift\n• near the park", sahne=dict(bg="ap_sehir", nesneler=[("apartman", 0.5, 0.55, 0.45, "merkez")]), renk="#E1F0FA"), tarif='Kiralık daire ilanı.', beceri="tepki verme",
  surum=2,
  uyaran='belge')
# 18
Q("S3", "K8 Telefon", "orta", 'Ali needs to call his mum at work. He has her office card, and the receptionist answers the phone.\n\n**What should Ali say to the receptionist?**', "Hello, can I speak to Mrs Demir, please?",
  [("Give me my mum!", "Kaba."), ("Who are you?", "Kaba."), ("Goodbye.", "Uygunsuz.")],
  "Kibar telefon dili.", 'Kart: annesi Mrs Demir, ofiste yönetici → kibar istek: can I speak to Mrs Demir?', "Kibar istek.", g=ILAN("Demir Travel Office", "Mrs Leyla Demir · Manager\nTel: 0212 555 01 23\nOpen: 9 a.m. – 6 p.m.", sahne=dict(bg="ap_salon", kisiler=[("ali", "yan_telefon", 0.45, 0.62)]), renk="#F3EEFB", alt="Please call during office hours."), tarif='Seyahat ofisi kartı ve telefonla arayan Ali.', beceri="telefon konuşması",
  surum=2,
  uyaran='belge')
# 19
Q("S6", "K2 Yansıtma", "orta", "After her talk about her mother's job, Ece thinks about her own speaking.\n\n**Which of Ece's sentences is a self-assessment?**", "I explained the routine well, but I need to speak more loudly.",
  [("My mum is a lawyer.", "Bilgi."), ("Lawyers work in courts.", "Bilgi."), ("It's Friday.", "Bilgi.")],
  "Öz değerlendirme.", "need to…", "Değerlendirme.", uyaran="metin", uzun=True, beceri="yansıtma",
  surum=2)
# 20
Q("S2", "K6 Rol oyunu", "orta", 'In a role play, you are the shop assistant in the shop in the picture. An old woman comes in at 9 a.m.\n\n**What do you say to the woman first?**', "Good morning! Can I help you?",
  [("Go away!", "Kaba."), ("I'm tired.", "Uygunsuz."), ("What's your job?", "Bağlam dışı.")],
  "Mesleğe uygun konuşma.", "Dükkân 8.00'de açılıyor; müşteri sabah 9'da geliyor → Good morning! Can I help you?", "Karşılama.", g=ILAN("Green Grocery", "Open: 8.00 – 20.00\nFresh fruit and vegetables\nBread every morning", sahne=dict(bg="ap_market", kisiler=[("esnaf", "on_duz", 0.65, 0.62), ("nine", "yan_duz", 0.3, 0.62)]), renk="#E2F7D5"), tarif='Manav dükkânı tabelası ve müşteri.', beceri="rol oyunu",
  surum=2,
  uyaran='belge')

# ---------------- OYSS
OY("S4", "OYSS (görselli)", "orta", "Kerem's class visits a car factory, and he takes a photo of a worker there. You are going to talk about this person's job.",
   [P("**Write** three sentences you will say: job, workplace, routine.", "He is a factory worker. He works in a car factory. He wears a helmet and starts work at seven.", 6, "Her cümle 2 puan.")],
   "Sözlü anlatım hazırlığı.", g=SC(dict(zemin_renk="#E8EEF5", kisiler=[("isci", "yan_gosteren", 0.25, 0.8)], nesneler=[("fabrika", 0.65, 0.5, 0.45, "merkez"), ("araba_mavi", 0.85, 0.8, 0.15, "merkez")])), tarif="İşçi, fabrika, araba.", beceri="anlatım",
  surum=2)
OY("S2", "OYSS (görselli)", "orta", "Ali is reading Mr Arı's profile in a nature magazine. A friend asks you about Mr Arı.",
   [P("**Write** the answer to: \"What does Mr Arı do?\"", "He is a beekeeper.", 2),
    P("**Write** the answer to: \"Where does he live?\"", "He lives in a wooden house in the mountains.", 2)],
   "Bilgi verme.", g=TABLO(["Mr Arı", ""], [["Job", "beekeeper"], ["Home", "wooden house"], ["Place", "mountains"]], punto=36, renk="#FFF0C9"), uyaran="tablo", tarif="Bay Arı profili.", beceri="bilgi verme",
  surum=2)
OY("S5", "OYSS (görselli)", "orta", 'Kerem shows Ece a chart of his mum\'s day and says: "My mum works very long hours. She is always tired."',
   [P("**Write** two suggestions for your friend.", "You should help her at home. You can make her a cup of tea.", 4, "Her öneri 2 puan.")],
   "Öneri.", g=SERIT([((6, 0), "anne:on_duz", "gets up"), ((7, 0), "araba_kirmizi", "goes to work"), ((19, 0), "saat_duvar", "comes home"), ((20, 0), "yemek_sofrasi", "cooks dinner")], baslik="Kerem's Mum's Day", renk="#FDE2E4"), tarif="Kerem'in annesinin günü: 7.00–19.00 iş, sonra yemek.", beceri="öneri",
  surum=2,
  uyaran='grafik')
OY("S3", "OYSS (bağlam)", "orta", 'The school newspaper wants an interview with the school nurse, and you are the reporter.',
   [P("**Write** two questions about her job routine.", "When do you start work? What do you do every day?", 4, "Her doğru soru 2 puan; yardımcı eksik: 1.")],
   "Röportaj.", uyaran="metin", beceri="soru sorma",
  surum=2)
OY("S6", "OYSS (bağlam)", "orta", "Ms Kaya's students talked about their dream jobs in class today.",
   [P("**Write** one thing you did well.", "I gave many details.", 2),
    P("**Write** one thing to improve.", "I will look at my friends more.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma",
  surum=2)

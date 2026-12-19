from kit6 import *

# 1
Q("S2", "K2 İzin isteme", "kolay",
  "In the Maths lesson, Ali has to draw a line, but he can't find his ruler. His friend has two rulers on her desk.\n\n**What does Ali say to his friend?**",
  "Can I borrow your ruler, please?",
  [("Can you close the door?", "İlgisiz."),
   ("Where do you live?", "İlgisiz."),
   ("I don't like rulers.", "Rica yok.")],
  "Ödünç isteme kalıbı.", "Ali'nin cetveli yok.", "Can I borrow…?",
  g=SC(dict(bg="ap_sinif", masa=[(0.27, 0.66, 0.46)], kisiler=[("ali", "yan_oturan", 0.2, 0.56), ("elif", "yan_oturan", 0.8, 0.56, True)], nesneler=[("kitap_acik", 0.4, 0.665, 0.06), ("cetvel", 0.62, 0.665, 0.03)], balon=[(0.03, 0.03, 0.4, 0.2, 0.22, 0.3)]),
       [balon(0.03, 0.03, 0.4, 0.2, "______")]), tarif="Ali Elif'ten cetvel istiyor.", beceri="ödünç isteme",
  surum=2)
# 2
Q("S2", "K2 Anlamadığını söyleme", "kolay",
  "In the English lesson, the teacher gives an instruction very fast, and Ece can't follow her.\n\n**Which sentence completes Ece's speech bubble?**",
  "Sorry, can you say it again, please?",
  [("Yes, I do.", "Anlamadığını belirtmez."),
   ("Good morning!", "Selam."),
   ("It's my book.", "İlgisiz.")],
  "Sınıf dili: tekrar isteme.", "Öğretmenin balonunda boşluksuz, çok hızlı cümle; Ece'nin balonu boş.", "Can you say it again?",
  g=SAHNE_BALON(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.2, 0.72), ("ece", "yan_oturan", 0.75, 0.55, True)], masa=[(0.62, 0.66, 0.3)], nesneler=[("kitap_acik", 0.76, 0.665, 0.07)]), [(0.02, 0.03, 0.5, 0.24, 0.22, 0.3, "(very, very fast) Open your books on page 215, do exercises 3 and 4, check with your partner and then write five new words!"), (0.56, 0.05, 0.4, 0.22, 0.74, 0.36, "______")], ad_etiket=[("Ece", 0.78, 0.95)]), tarif="Öğretmen çok hızlı konuşuyor (bitişik yazılı balon); Ece'nin balonu boş.", beceri="sınıf dili",
  surum=2)
# 3
Q("S3", "K6 Mesaj ↔ yanıt", "orta",
  "Kerem and Yusuf are texting about their school mornings.\n\n**Which line completes Yusuf's message on the screen?**",
  "I usually get up at half past six.",
  [("I'm in the sixth grade.", "Saat sorusu."),
   ("I go by bus.", "Ulaşım sorusu değil."),
   ("Twice a week.", "Sıklık değil saat.")],
  "Soru-cevap uyumu.", "Ekran: 'What time do you get up on school days?' / ____ / 'Wow, early! I get up at seven.'", "Saat cevabı.",
  g=SOHBET("kerem", "yusuf", [("sol", "What time do you get up on school days?"), ("sag", "______"), ("sol", "Wow, early! I get up at seven.")]), tarif="Kerem-Yusuf mesajı.", beceri="rutin konuşması",
  surum=2)
# 4
Q("S4", "K10 Sunum", "orta",
  'Ayşe asked her classmates "When do you do homework?" and now she is presenting the results in class.\n\n**Which sentence is the best for her presentation?**',
  "Twenty students do their homework after school, and ten students do it after dinner.",
  [("I like homework.", "Sonuç yok."),
   ("Homework is on page 10.", "İlgisiz."),
   ("Please give me your homework.", "Sunum değil.")],
  "Sunumda veri aktarılır.", "Anket grafiği.", "Sayısal aktarım.",
  g=CUBUK([20, 10], ["okul_cantasi", "yemek_sofrasi"], 25, 5, adlar=["after school", "after dinner"], baslik="When do you do homework?"), uyaran="grafik", uzun=True, tarif="Ödev zamanı grafiği.", beceri="veriyi sözlü aktarma",
  surum=2)
# 5
Q("S1", "K5 Hazırlık", "kolay",
  'Next week, you will give a short talk about "My Classroom".\n\n**Which question helps you prepare for your talk?**',
  "What is there in my classroom?",
  [("What is my favourite film?", "Konu dışı."),
   ("Where is the beach?", "Konu dışı."),
   ("How old is my cat?", "Konu dışı.")],
  "Hazırlık soruları konuya yönelik.", "Konu: classroom.", "Sınıf sorusu.",
  uyaran="metin", beceri="konuşmaya hazırlık",
  surum=2)
# 6
Q("S5", "K2 Bilgi verme", "orta",
  'A new student asks Kerem: "Where is the science lab?" Kerem looks at the school plan near the entrance.\n\n**Which answer is clear and correct according to the plan?**',
  "It's on the second floor, next to the library.",
  [("It's on the first floor, next to the canteen.", 'Kantin zemin katta; laboratuvar 2. katta.'),
      ("It's on the second floor, next to the music room.", 'Laboratuvarın yanında kütüphane var, müzik odası 1. katta.'),
      ("It's on the ground floor, opposite the gym.", 'Spor salonu zemin katta; laboratuvar değil.')],
  "Yer sorusuna konum bilgisi.", 'Plan: 2nd floor – library, science lab, 6A; 1st floor – music room, art room; ground floor – canteen, gym.', "Kat ve yan bilgisi.",
  g=KAT_PLANI([("2nd floor", [("kitaplik", "Library", None), ("mikroskop", "Science lab", "#E2F7D5"), (None, "6A", None)]), ("1st floor", [("gitar", "Music room", None), ("boya_paleti", "Art room", None), (None, "6B", None)]), ("Ground floor", [("kantin_tezgah", "Canteen", None), ("futbol_topu", "Gym", None), ("okul_kapisi", "Entrance", "#FFF3C4")])], baslik="Atatürk Middle School · Plan"), tarif='Üç katlı okul kesiti; her katta adı yazılı odalar.', beceri="bilgi verme",
  surum=2,
  uzun=True,
  uyaran='sema')
# 7
Q("S3", "K7 Diyalog sıralama", "orta",
  'Two classmates are talking about a project, but the lines of their dialogue are mixed.\n\n(1) "On the 30th of November."\n(2) "When is our Science project due?"\n(3) "OK, thanks!"\n(4) "That\'s in two weeks!"\n\n**Which is the correct order of the dialogue?**',
  "2 – 1 – 4 – 3",
  [("1 – 2 – 3 – 4", "Soru önce."),
   ("2 – 4 – 1 – 3", "Cevap önce gelir."),
   ("2 – 1 – 3 – 4", "Teşekkür sonda.")],
  "Soru → cevap → tepki → teşekkür.", "Diyalog akışı.", "2-1-4-3.",
  g=SC(dict(bg="ap_sinif", masa=[(0.4, 0.7, 0.2)], kisiler=[("ece", "yan_duz", 0.3, 0.55), ("ayse", "yan_duz", 0.7, 0.55, True)], nesneler=[("mikroskop", 0.5, 0.705, 0.17)])), tarif="Ece ve Ayşe konuşuyor.", beceri="diyalog düzenleme",
  surum=2)
# 8
Q("S2", "K8 Model", "orta",
  "Elif and Can meet in the school library, and Elif asks Can a question.\n\n**Which answer completes Can's speech bubble?**",
  "Once a week, on Wednesdays.",
  [("At nine o'clock.", "Saat."),
   ("By bus.", "Ulaşım."),
   ("With my sister.", "Kişi.")],
  "How often → sıklık.", "Balon: 'How often do you go to the library?' → sıklık cevabı.", "Once a week.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ece", "yan_duz", 0.3, 0.55), ("kerem", "yan_duz", 0.7, 0.55, True)], balon=[(0.03, 0.03, 0.42, 0.2, 0.3, 0.33), (0.55, 0.03, 0.42, 0.2, 0.7, 0.33)]),
       [balon(0.03, 0.03, 0.42, 0.2, "How often do you go to the library?"), balon(0.55, 0.03, 0.42, 0.2, "______")]), tarif="Kütüphanede Ece-Kerem.", beceri="model diyalog",
  surum=2)
# 9
Q("S6", "K6 Duygu", "orta",
  'Three students feel different before and after an exam in pictures I–III.\n\n**Which sentences match the pictures?**',
  "I: \"I'm nervous about the exam.\"  II: \"I'm proud. I got 100!\"  III: \"I'm tired. I studied a lot.\"",
  [("I: proud  II: nervous  III: tired", "I ve II ters."),
   ("I: tired  II: proud  III: nervous", "I ve III ters."),
   ("I: happy  II: angry  III: bored", "Uyumsuz.")],
  "Durum → duygu.", "I sınav öncesi endişe, II kupa, III yatakta yorgun.", "nervous/proud/tired.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", kisiler=[("yusuf", "on_uzgun", 0.4, 0.6)], nesneler=[("mektup", 0.75, 0.8, 0.12)]),
      dict(bg="ap_sinif", kisiler=[("ayse", "on_mutlu", 0.4, 0.6)], nesneler=[("kupa", 0.75, 0.85, 0.2)]),
      dict(bg="ap_yatak_oda", kisiler=[("kerem", "yan_uyuyan", 0.45, 0.3, False, 0.62)], nesneler=[("kitap_yigini", 0.8, 0.97, 0.15)])]), [bant(3, 1, 0.14, ["I", "II", "III"])]),
  uzun=True, tarif="3 panel: endişe, gurur, yorgunluk.", beceri="duygu ifade etme",
  surum=2)
# 10
Q("S4", "K2 En uygun", "orta",
  'Yusuf is telling his friends about his study routine.\n\n**Which sentence uses correct language?**',
  "I always revise my notes before I go to bed.",
  [("I always revises my notes.", "I + revise."),
   ("I revise always my notes.", "Zarf yeri."),
   ("I am always revise my notes.", "Yapı hatalı.")],
  "Doğru dil kullanımı.", "Özne + sıklık zarfı + fiil.", "Doğru cümle.",
  uyaran="metin", beceri="dil doğruluğu",
  surum=2)
# 11
Q("S5", "K2 Öneri", "zor",
  'Ece says to her friend: "I can\'t remember new words." Her study card shows what she does and doesn\'t do.\n\n**What is the best advice for Ece?**',
  "Why don't you write them on cards and revise them every day?",
  [("Why don't you read the word list once before the exam?", 'Kartta bunu zaten yapıyor (✓).'),
      ('You should stop learning new words.', 'Sorunu çözmez.'),
      ('Words are not important.', 'Yardımcı değil.')],
  "Öneri kalıbı: Why don't you…?", 'Kart: read the list once ✓; write words on cards ✗; revise every day ✗; use words in sentences ✗.', "Kelime kartı önerisi.",
  g=TABLO(["How Ece studies new words", "Yes / No"], [["!kitap_acik:I read the word list once.", "@tik"], ["!kalem:I write the words on cards.", "@carpi"], ["!saat_duvar:I revise them every day.", "@carpi"], ["!mektup:I use them in sentences.", "@carpi"]], renk="#FFF3C4", punto=36), uzun=True, tarif="Ece'nin sözcük çalışma kartı: bir tik, üç çarpı.", beceri="öneri verme",
  surum=2,
  uyaran='tablo')
# 12
Q("S3", "K1 Öncüllü", "zor",
  'Kerem is planning a talk about his class:\n"There are 28 students. We have English on the 1st, 3rd and 5th days of the week. Our class is on the 2nd floor."\n\n**I.** English is on Monday, Wednesday and Friday.\n**II.** The class is on the first floor.\n**III.** There are twenty-eight students.\n\n**According to Kerem\'s notes and the class card, which of the sentences are correct?**',
  "I and III",
  [("Only III", "I de doğru."),
   ("II and III", "2. kat."),
   ("I, II and III", "II yanlış.")],
  "Sıra sayısı ve sayı bilgisi yorumlanır.", "1st/3rd/5th gün = Pzt/Çar/Cuma.", "I ve III.",
  g=KARTLAR([("kerem", "Class 6C", [("Students:", "28"), ("Floor:", "2nd"), ("English:", "1st, 3rd, 5th day")], "okul"), (None, "School Week", [("1st day:", "Monday"), ("2nd day:", "Tuesday"), ("3rd day:", "Wednesday"), ("4th day:", "Thursday"), ("5th day:", "Friday")], "saat_duvar")], su=2, H=640, punto=34), tarif='Sınıf kartı (28 öğrenci, 2. kat, İngilizce 1-3-5. gün) ve okul haftası kartı (sıra sayısı–gün).', beceri="konuşma içeriği",
  surum=2,
  uyaran='belge')
# 13
Q("S6", "K2 Yansıtma", "orta",
  'Ayşe gave a presentation about plants, and now she is thinking about it.\n\n**Which sentence shows reflection on her presentation?**',
  "I spoke clearly, but next time I'll look at the audience more.",
  [("The presentation is about plants.", "Bilgi."),
   ("Thank you for listening.", "Kapanış."),
   ("My name is Ayşe.", "Tanıtım.")],
  "Yansıtma: değerlendirme + hedef.", "next time.", "Yansıtma cümlesi.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ayse", "on_duz", 0.5, 0.62)], nesneler=[("projeksiyon", 0.85, 0.045, 0.12, "ust")], ham=[PERDE(0.3, 0.07, 0.38, 0.25)])), uzun=True, tarif="Ayşe sunum sonrası.", beceri="yansıtma",
  surum=2)
# 14
Q("S2", "K2 Kibar rica", "orta",
  'It is a hot afternoon. The thermometer on the classroom wall shows 30 °C, and all the windows are closed.\n\n**What does Yusuf say to the teacher?**',
  "Excuse me, can I open the window, please?",
  [("Open the window!", "Kaba emir."),
   ("The window is blue.", "Rica değil."),
   ("I opened the window yesterday.", "Geçmiş.")],
  "Kibar izin.", "Öğretmene.", "Excuse me, can I…?",
  g=SAHNE_BALON(dict(bg="ap_sinif", kisiler=[("ogrt_e", "yan_duz", 0.18, 0.72), ("yusuf", "yan_gosteren", 0.68, 0.62, True)], nesneler=[("termometre", 0.9, 0.42, 0.22, "merkez"), ("gunes_disk", 0.45, 0.2, 0.12, "merkez")]), [(0.5, 0.03, 0.34, 0.2, 0.66, 0.33, "______")], ad_etiket=[("Yusuf", 0.68, 0.95)], ek=[kutu(0.74, 0.36, 0.12, 0.07, "30 °C", kalin=True, maks=44)]), tarif="Sıcak sınıf: duvarda 30 °C termometre, kapalı pencere; Yusuf'un balonu boş.", beceri="izin isteme",
  surum=2)
# 15
Q("S5", "K3 Tablo", "orta",
  'Ece asks her group: "Who studies the most?" The table shows how many minutes each student studies a day.\n\n**What is the correct answer to Ece\'s question?**',
  "Can does. He studies for ninety minutes.",
  [("Elif does. She studies for sixty minutes.", "60 < 90."),
   ("Ali does. He studies for thirty minutes.", "En az."),
   ("Nobody studies.", "Yanlış.")],
  "Tablo karşılaştırması sözlü aktarılır.", "Ali 30, Elif 60, Can 90.", "Can.",
  g=TABLO(["Student", "Minutes a day"], [["Ali", "30"], ["Elif", "60"], ["Can", "90"]], ikon_sutun=["ali_on_duz", "elif_on_duz", "can_on_duz"]), uyaran="tablo", tarif="Çalışma süresi tablosu.", beceri="karşılaştırma",
  surum=2)
# 16
Q("S1", "K2 Hazırlık", "orta",
  'Kerem and Ayşe have a task card for pair work. Before they start, Kerem writes a note for himself.\n\n**Which note helps Kerem most with the task on the card?**',
  "Ask: What time? How often? Where?",
  [("Draw a cat.", "İlgisiz."),
   ("Eat a sandwich.", "İlgisiz."),
   ("Close your book.", "İlgisiz.")],
  "Konuşmaya hazırlık notu.", "Pair-work soruları.", "Soru listesi.",
  g=BELGE("Pair-work Task Card", "**Find out about your partner's study routine.**\n• the time he or she studies\n• how often he or she goes to the library\n• the place he or she does homework\nThen tell the class two things about your partner.", ["kalem", "kitap_acik"], renk="#D7F0FF"), uyaran='belge', tarif='İkili çalışma görev kartı: saat, sıklık, yer sorulacak.', beceri="hazırlık",
  surum=2)
# 17
Q("S4", "K10 Anlatım", "zor",
  "Ece is going to tell the class about her class trip. She checks the school calendar for October first.\n\n**Which sentence is the best start for Ece's talk?**",
  "On the 21st of October, our class went to the science museum.",
  [('On the 12th of October, our class went to the science museum.', 'Takvimde gezi 21 Ekim.'),
      ('Museums are buildings.', 'Gezi anlatımına başlangıç değil.'),
      ('Goodbye everyone!', 'Kapanış ifadesi.')],
  "Anlatı: ne zaman, nerede.", "Gezi anlatımı.", "Tarih + yer.",
  g=TAKVIM_AY("OCTOBER · 6B", 3, 31, {12: ("satranc", "Chess day", None), 21: ("okul_servisi", "Science museum trip", "#D7F0FF"), 29: ("turk_bayragi", "Republic Day", None)}), uzun=True, tarif='6B Ekim takvimi: 12 satranç, 21 bilim müzesi gezisi, 29 Cumhuriyet Bayramı.', beceri="olay anlatma",
  surum=2,
  uyaran='tablo')
# 18
Q("S3", "K2 Soru", "orta",
  "You want to learn your friend's favourite classroom activity for a class survey.\n\n**Which question do you ask?**",
  "What's your favourite activity in class?",
  [("What's your phone number?", "İlgisiz."),
   ("Are you hungry?", "İlgisiz."),
   ("Where is your house?", "İlgisiz.")],
  "Amaca uygun soru.", "favourite activity.", "Doğru soru.",
  uyaran="metin", beceri="soru sorma",
  surum=2)
# 19
Q("S6", "Grafikli", "zor",
  'The class voted for the best way to learn English, and Yusuf is talking about the graph.\n\n**Which sentence does Yusuf say correctly?**',
  "Songs are the most popular, but games are close behind.",
  [("Reading is the most popular.", "Okuma en az."),
   ("Games and songs got the same votes.", "12 ≠ 11."),
   ("Nobody chose reading.", "5 oy.")],
  "Grafik yorumu sözlü aktarılır.", "songs 12, games 11, reading 5.", "Şarkı önde.",
  g=CUBUK([12, 11, 5], ["radyo", "zar", "kitap_acik"], 14, 7, adlar=["songs", "games", "reading"], baslik="Best way to learn English"), uyaran="grafik", uzun=True, tarif="Öğrenme yolu grafiği.", beceri="görüş paylaşma",
  surum=2)
# 20
Q("S5", "K2 En uygun", "orta",
  'Kerem missed the English lesson yesterday, so he sends a message to Ece.\n\n**Which reply is the most helpful in the empty message box?**',
  "We read a story on page 145 and did exercises 1 and 2.",
  [("It was fun.", "Bilgi eksik."),
   ("I don't know.", "Yardımcı değil."),
   ("English is a language.", "İlgisiz.")],
  "Bilgi aktaran cevap.", "Missed lesson.", "Sayfa ve alıştırma.",
  g=SOHBET("kerem", "ece", [("sol", "What did we do in English?"), ("sag", "______"), ("sol", "Thanks a lot!")]), tarif="Kerem-Ece mesajı.", beceri="bilgi aktarma",
  surum=2)

# ---------------- OYSS
OY("S3", "OYSS (görselli)", "orta",
   "Ece's daily routine is on a chart with times. **Prepare** a short talk about it (4 sentences).",
   [P("**Write** your talk.", "Ece gets up at seven. She goes to school at eight. She does her homework at four. She goes to bed at ten.", 8, "Her doğru cümle 2 puan.")],
   "Rutin anlatımı.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(7, 0), (8, 0), (4, 0), (10, 0)], ["yatak_yan", "okul", "kalem", "ay_hilal_ilk"], renk="#FFF6E8")])),
   tarif="Ece'nin rutin şeridi.", beceri="sözlü metin oluşturma",
  surum=2)

OY("S5", "OYSS (bağlam)", "orta",
   'Two classmates are talking about their study routines. Some lines of their dialogue are missing. **Complete** the dialogue.\nA: "______?"  B: "I study for an hour every day."\nA: "Where do you study?"  B: "______"\nA: "______?"  B: "Yes, I listen to quiet music."',
   [P("1st gap", "How long do you study? / How often do you study?", 2), P("2nd gap", "At my desk in my room.", 2), P("3rd gap", "Do you listen to music when you study?", 2)],
   "Diyalog tamamlama.", uyaran="metin", beceri="soru-cevap",
  surum=2)

OY("S4", "OYSS (görselli)", "zor",
   'Your class did a survey about working in class, and the results are in a graph. **Prepare** a short report for the class (3–4 sentences).',
   [P("**Write** the report.", "We asked 30 students. Fifteen students like group work. Ten like pair work and five like working alone. Most students like group work.", 8, "Veri 4, karşılaştırma 2, dil 2 puan.")],
   "Veriden sözlü rapor.", g=CUBUK([15, 10, 5], ["kalabalik" if False else "toplanti_masasi", "masa_tenisi_raket", "kitap_acik"], 20, 4, adlar=["group", "pair", "alone"], baslik="How do you like to work?"),
   uyaran="grafik", tarif="Çalışma tercihi grafiği.", beceri="rapor sunma",
  surum=2)

OY("S2", "OYSS (bağlam)", "kolay",
   'Three things happen to you at school today. **Write** what you say in each situation.',
   [P("You don't understand the teacher.", "Sorry, can you repeat that, please?", 2), P("You need a pencil.", "Can I borrow your pencil, please?", 2), P("You want to go out.", "Excuse me, can I go out, please?", 2)],
   "Sınıf dili.", uyaran="metin", beceri="sınıf dili",
  surum=2)

OY("S6", "OYSS (bağlam)", "orta",
   'Today you did a pair-work speaking task with a classmate. Think about how it went.',
   [P("**Write** how you felt.", "I felt happy and a bit nervous.", 2), P("**Write** one thing to improve.", "I want to speak more slowly.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma",
  surum=2)

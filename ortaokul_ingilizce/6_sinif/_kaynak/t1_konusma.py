from kit6 import *

# 1
Q("S2", "K2 Görev teklif", "kolay",
  'On Monday morning, Ms Kaya asks the class: "Who wants to water the plants this week?" Elif puts up her hand.\n\n**What does Elif say to volunteer?**',
  "I can do it, Ms Kaya!",
  [("No, thank you. I'm full.", "Yemek ikramına cevap."),
   ("It's on the table.", "Yer bildirir."),
   ("At half past eight.", "Saat bildirir.")],
  "Gönüllü olma kalıbı: I can do it.", "Yerde saksı ve sulama kabı.", "I can do it!",
  g=TB("ING6_T1S_G01", ["Who wants to water the plants?", "______"]), tarif="Öğretmen görev istiyor; Elif ve Emre.", beceri="gönüllü olma",
  surum=2)
# 2
Q("S4", "K10 Seçim konuşması", "orta",
  'Ali wants to be the class president, and he is giving a speech to his classmates.\n\n**Which sentence is the best for his speech?**',
  "If you choose me, I will listen to your ideas and help everybody.",
  [("I don't want to be the class president.", "Konuşma amacıyla çelişir."),
   ("Please give me your sandwiches.", "Uygunsuz."),
   ("My favourite colour is blue.", "İlgisiz.")],
  "Seçim konuşması vaat ve gerekçe içerir.", "Ali tahta önünde, duvarda seçim afişi.", "Vaat cümlesi.",
  g=TBY("ING6_T1S_G02", [("baslik", (0.36, 0.08, 0.28, 0.07), "VOTE FOR ALI!", {"punto": 40}), ("metin", (0.385, 0.36, 0.23, 0.1), ["Class President 6B", "Vote on Friday!"], {"punto": 30, "aralik": 1.3})], ek=[balon(0.02, 0.04, 0.31, 0.18, "______")]), uzun=True, tarif="Ali'nin seçim konuşması.", beceri="ikna edici konuşma",
  surum=2)
# 3
Q("S2", "K2 Saat sorma", "kolay",
  'During the break, Can asks Zeynep the time. There is a clock on the classroom wall.\n\n**What does Zeynep say?**',
  "It's half past ten.",
  [("It's ten o'clock.", "Yelkovan 6'da."),
   ("It's half past eleven.", "Akrep 10-11 arası."),
   ("It's on Monday.", "Gün bildirir.")],
  "Saat sorusuna saat kalıbıyla cevap.", "Saat 10.30.", "half past ten.",
  g=TB("ING6_T1S_G03", ["What time is it, Zeynep?", "______"]), tarif="Can saati soruyor; saat 10.30.", beceri="saat sorma-söyleme",
  surum=2)
# 4
Q("S3", "K6 Rol kartı", "orta",
  'Four students have role cards for this term, and each student talks about his or her duty.\n\n**Which speaker has the card with the bin and the broom?**',
  "\"I keep the classroom clean. I sweep the floor and empty the bin.\"",
  [("\"I'm responsible for the books and I ring the bell.\"", "Kitap-zil kartı."),
   ("\"I water the plants every morning.\"", "Sulama-saksı kartı."),
   ("\"I put up the flags and balloons for celebrations.\"", "Bayrak-balon kartı.")],
  "Kart ikonları konuşmanın içeriğini belirler.", "Kartlar: çöp-süpürge, kitap-zil, sulama-saksı, bayrak-balon.", "Temizlik cümlesi.",
  g=TBY("ING6_T1S_G04", [("baslik", (0.03 + 0.38 * 0.45 + c * 0.49, 0.04 + 0.08 * 0.42 + r_ * 0.48, 0.18, 0.0672), ad, {"punto": 40, "temiz": True}) for (c, r_), ad in zip([(0, 0), (1, 0), (0, 1), (1, 1)], ["Emre", "Zeynep", "Can", "Defne"])] + [("metin", (0.03 + 0.38 * 0.45 + c * 0.49, 0.04 + 0.56 * 0.42 + r_ * 0.48, 0.56 * 0.45, 0.17), [t], {"punto": 36}) for (c, r_), t in zip([(0, 0), (1, 0), (0, 1), (1, 1)], ["Cleaning monitor", "Library monitor", "Plant monitor", "Celebration helper"])]), uzun=True, tarif="4 rol kartı.", beceri="rolünü anlatma",
  surum=2)
# 5
Q("S5", "K6 Mesaj ↔ yanıt", "orta",
  'Defne is texting her friend about her evening routine.\n\n**Which message completes the conversation on the screen?**',
  "I usually do it after dinner.",
  [("I go to bed at nine.", "Ödev zamanı sorulmuş; yatma saati değil."),
   ("Yes, I am.", "Soru 'When' ile."),
   ("My brother is ten.", "İlgisiz.")],
  "Soru sözcüğü (When) yanıtın türünü belirler.", "'When do you do your homework?'", "after dinner.",
  g=TB("ING6_T1S_G05", ["Hi Defne! When do you do your homework?", "______", "Me too! Then I read a book.", "Great!"]), tarif="Defne'nin telefonunda 4 mesaj.", beceri="rutin sohbeti",
  surum=2)
# 6
Q("S2", "K2 Tebrik", "kolay",
  'Can and Elif are giving a card and a present to their teacher on 24th November.\n\n**What do they say?**',
  "Happy Teachers' Day! We love you.",
  [("Happy New Year!", "Gün yanlış."),
   ("Congratulations on your exam!", "Sınav yok."),
   ("Get well soon!", "Hasta değil.")],
  "Kutlama ifadesi güne uygun olmalı.", "Kart, hediye, konfeti; öğretmen.", "Öğretmenler Günü kutlaması.",
  g=TB("ING6_T1S_G06", ["______", "Oh, thank you, children!"]), tarif="Can ve Elif öğretmene hediye uzatıyor.", beceri="kutlama",
  surum=2)
# 7
Q("S4", "K10 Kutlama anlatımı", "orta",
  'It is 29th October, and Elif is on the stage in front of the whole school.\n\n**Which sentence is the best start for her speech?**',
  "Today we are celebrating the 103rd anniversary of our Republic.",
  [("Today is my birthday and I am twelve.", "Bağlam bayram."),
   ("Today we are visiting a museum.", "Okul töreni."),
   ("Today the canteen sells pizza.", "Uygunsuz.")],
  "Tören konuşması günün anlamıyla açılır.", "Sahne, bayrak, bayrak dizileri.", "Cumhuriyet'in yıl dönümü.",
  g=TB("ING6_T1S_G07", ["______"]), uzun=True, tarif="Elif sahnede şiir okuyor.", beceri="tören konuşması",
  surum=2)
# 8
Q("S5", "K2 Bilgi boşluğu", "zor",
  "Ece and Kerem are doing a pair activity. Ece has card A and Kerem has card B. Ece wants to learn Defne's duty.\n\n**Which question should Ece ask Kerem?**",
  "What does Defne do in the classroom?",
  [("Where does Defne live?", "Görev sorulmalı."),
   ("What time is it?", "İlgisiz."),
   ("Do you like Defne?", "Bilgi boşluğunu kapatmaz.")],
  "Bilgi boşluğu etkinliğinde eksik bilgi soruyla istenir.", "A kartında Defne'nin görevi boş.", "What does Defne do…?",
  g=TBY("ING6_T1S_G08", [("baslik", (x, 0.06, 0.43, 0.12), t, {"punto": 44}) for x, t in [(0.04, "Card A · Ece"), (0.53, "Card B · Kerem")]], ek=[kutu(x + 0.152, 0.25 + i * 0.17, 0.075, 0.1, ad, kalin=True, maks=34, ic=0.04) for x in (0.04, 0.53) for i, ad in enumerate(["Ali", "Elif", "Can", "Defne"])]), tarif="A ve B bilgi kartları.", beceri="bilgi isteme",
  surum=2)
# 9
Q("S1", "K1 Hazırlık", "kolay",
  'Ali meets Defne at the school door in the morning. His thought bubble shows his plans.\n\n**What is Ali going to talk about?**',
  "His plan for the day: the bell and the chess club",
  [("His summer holiday", "Düşüncede yok."),
   ("His new bike", "Yok."),
   ("A film on TV", "Yok.")],
  "Konuşma öncesi düşünce balonu konuyu gösterir.", "Düşünce: zil, satranç.", "Günlük plan.",
  g=TB("ING6_T1S_G09", ["Good morning, Defne!"]), tarif="Okul kapısında Ali ve Defne; düşüncede zil ve satranç.", beceri="konuşmaya hazırlık",
  surum=2)
# 10
Q("S6", "K6 Durum ↔ duygu", "orta",
  'Three students have different feelings at school today. Each picture shows a student, a face and a thing.\n\n**Which sentences match pictures I–III?**',
  "I: \"I'm happy. I finished my duty!\"  II: \"I'm sad. My plant is dry.\"  III: \"Oh! I'm surprised. The bell is ringing!\"",
  [("I: \"I'm sad.\"  II: \"I'm happy.\"  III: \"I'm surprised.\"", "I ve II ters."),
   ("I: \"I'm surprised.\"  II: \"I'm happy.\"  III: \"I'm sad.\"", "Sıra karışık."),
   ("I: \"I'm tired.\"  II: \"I'm hungry.\"  III: \"I'm angry.\"", "Resimlerle uyumsuz.")],
  "Yüz ifadesi ve durum duygu cümlesiyle eşlenir.", "I görev bitti mutlu, II bitki kurudu üzgün, III zil şaşkın.", "mutlu/üzgün/şaşkın.",
  g=TB("ING6_T1S_G10", ["I", "II", "III"]), uzun=True, tarif="3 panel duygu.", beceri="duygu ifade etme",
  surum=2)
# 11
Q("S3", "K2 Röportaj", "orta",
  'Zeynep is interviewing the school cleaner for the school newspaper.\n\n**Which question is the best for the interview?**',
  "What time do you start work in the morning?",
  [("Are you a student?", "Bilinen bilgi."),
   ("Is the sky blue?", "İlgisiz."),
   ("Do you like my camera?", "Röportaj amacına uymaz.")],
  "Röportaj sorusu kişinin işi/rutini hakkındadır.", "Kamera, temizlik görevlisi.", "İş saati sorusu.",
  g=TBX("ING6_T1S_G11", dict(nesneler=[("kamera", 0.318, 0.745, 0.06, "merkez"), ("supurge", 0.7525, 0.785, 0.4, "merkez", -22.3)]), [balon(0.03, 0.04, 0.36, 0.2, "______"), balon(0.61, 0.04, 0.36, 0.2, "At seven o'clock.")]), tarif="Zeynep röportaj yapıyor.", beceri="soru sorma",
  surum=2)
# 12
Q("S3", "K7 Diyalog sıralama", "zor",
  'Emre is talking to his teacher in the classroom, but the lines of their dialogue are mixed.\n\n(1) "Good morning, Mr Demir!"\n(2) "Can you give out the books, please?"\n(3) "Thank you, Emre. Well done!"\n(4) "Sure. Here you are."\n\n**Which is the correct order of the dialogue?**',
  "1 – 2 – 4 – 3",
  [("1 – 3 – 2 – 4", "Teşekkür en sonda."),
   ("2 – 1 – 4 – 3", "Selam önce."),
   ("1 – 4 – 2 – 3", "Rica önce gelir.")],
  "Diyalog: selam → rica → kabul → teşekkür.", "Replikler karışık.", "1-2-4-3.",
  beceri="diyalog düzenleme",
  surum=2)
# 13
Q("S4", "K10 Sunum", "orta",
  'Can is presenting his daily routine to the class with a poster.\n\n**Which sentence is the best for his presentation?**',
  "First, I get up at seven. Then I go to school by bus.",
  [("I got up at seven last year.", "Rutin geniş zamanla anlatılır."),
   ("You get up at seven.", "Kendi rutinini anlatıyor."),
   ("Get up at seven!", "Emir; sunum değil.")],
  "Sunumda sıralama sözcükleri ve geniş zaman kullanılır.", "Panoda 4 saat ve ikon.", "First…, Then…",
  g=TB("ING6_T1S_G13"), tarif="Can rutin sunumu yapıyor.", beceri="sunum",
  surum=2)
# 14
Q("S5", "K2 Tercih", "orta",
  'Elif loves painting. At the club fair, she walks around the club tables.\n\n**What does Elif say to the club leader?**',
  "I'd like to join the art club. When do you meet?",
  [("I'd like a cheese sandwich, please.", "Kantin bağlamı."),
   ("I want to go home now.", "Kulüp tercihi yok."),
   ("Painting is a fruit.", "Anlamsız.")],
  "Tercih bildirme + bilgi isteme.", "Satranç, gitar, resim masaları.", "Kulübe katılma isteği.",
  g=TBX("ING6_T1S_G14", ogeler=[balon(0.58, 0.04, 0.36, 0.18, "______")] + [kutu(0.09 + i * 0.31, 0.755, 0.22, 0.07, t, kalin=True, maks=34) for i, t in enumerate(["CHESS CLUB", "MUSIC CLUB", "ART CLUB"])], ek_ham=[lambda W, H: "".join(K.rect((0.09 + i * 0.31) * W, 0.755 * H, 0.22 * W, 0.07 * H, "#FFFFFF", rx=8, sw=2.5) for i in range(3))]), tarif="Kulüp tanıtım standları.", beceri="tercih bildirme",
  surum=2)
# 15
Q("S6", "K13 Anlatım", "orta",
  "In the evening, Emre is talking to his grandfather about his school day. This week's duties are on the notice board of 6B.\n\n**According to the notice board, which sentence is Emre most probably saying?**",
  "Grandpa, I'm the recycling monitor this week. I collect the rubbish and sweep the floor.",
  [("Grandpa, I'm the plant monitor. I water the flowers.", 'Panoda bitki görevlisi Elif.'),
      ('Grandpa, I play the guitar in the music club.', "Müzik kulübü Can'ın."),
      ("Grandpa, I don't have any duties.", "Panoda Emre'nin görevi var.")],
  "Düşünce balonu anlatılan deneyimi gösterir.", 'Pano: Recycling monitor – Emre (collect the rubbish, sweep the floor); Plant monitor – Elif; Music club – Can.', "Temizlik görevi.",
  g=PANO("6B · Duties This Week", [("cop_kutusu_sinif", "Recycling monitor: Emre\nCollect the rubbish and sweep the floor.", "#E2F7D5"), ("saksi_bitki", "Plant monitor: Elif\nWater the flowers on Mon and Thu.", "#FFF6B3"), ("gitar", "Music club: Can\nGuitar practice on Wednesday.", "#D7F0FF"), ("kitap_yigini", "Library helper: Zeynep\nPut the books on the shelves.", "#FDE2E4")]), uzun=True, tarif='6B görev panosu: dört not (Emre, Elif, Can, Zeynep).', beceri="deneyim paylaşma",
  surum=2,
  uyaran='belge')
# 16
Q("S1", "K5 Hazırlık", "kolay",
  'Next week, you are going to talk about "National Days at My School" in class.\n\n**Which word list is the most useful for your talk?**',
  "flag, ceremony, poem, celebrate",
  [("pizza, juice, sandwich, apple", "Yiyecek."),
   ("doctor, nurse, hospital, medicine", "Hastane."),
   ("beach, sea, swim, sun", "Tatil.")],
  "Konuşmaya hazırlıkta konuya uygun sözcükler seçilir.", "Konu: national days.", "flag, ceremony…",
  uyaran="metin", beceri="konuşmaya hazırlık",
  surum=2)
# 17
Q("S6", "Grafikli", "zor",
  'Students in 6B answered a question: "How do you feel when you speak English in class?" Kerem talks about the results in the graph.\n\n**Which sentence does Kerem say correctly?**',
  "Most of my classmates feel happy, but some of them feel nervous.",
  [("Nobody feels nervous.", "Nervous çubuğu 8."),
   ("Most of my classmates feel bored.", "Bored en düşük (2)."),
   ("The same number of students feel happy and nervous.", "14 ≠ 8.")],
  "Grafik konuşmada doğru yorumlanır.", "happy 14, nervous 8, bored 2.", "Çoğu mutlu, bazıları gergin.",
  g=CUBUK([14, 8, 2], ["ece_on_duz", "ayse_on_duz", "yusuf_on_duz"], 16, 8, adlar=["happy", "nervous", "bored"], baslik="How do you feel when you speak English?"),
  uyaran="grafik", uzun=True, tarif="Duygu anket grafiği.", beceri="sonuçları sözlü aktarma",
  surum=2)
# 18
Q("S2", "K8 Boşluk doldurma", "orta",
  "Ayşe is in the school library with a storybook in her hand. She wants to take it home, so she talks to Ms Kaya.\n\n**Which line completes Ayşe's words in the speech bubble?**",
  "Can I borrow this book, please?",
  [("Where is the canteen?", "Cevapla uyumsuz."),
   ("I'm the class president.", "Rica yok."),
   ("What's your name?", "Ad sorusu.")],
  "Model diyalogda rica-izin kalıbı.", "Balonlar: 'Excuse me, Ms Kaya. ____' / 'Of course! Bring it back next week.'", "Can I borrow…?",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ogrt_k", "yan_duz", 0.7, 0.7, True), ("ayse", "yan_duz", 0.35, 0.55)], nesneler=[("kitap_acik", 0.5, 0.6, 0.1)], balon=[(0.03, 0.03, 0.4, 0.2, 0.35, 0.35), (0.57, 0.03, 0.4, 0.2, 0.68, 0.3)]),
       [balon(0.03, 0.03, 0.4, 0.2, "Excuse me, Ms Kaya. ______"), balon(0.57, 0.03, 0.4, 0.2, "Of course! Bring it back next week.")]),
  tarif="Ayşe kütüphanede öğretmenle.", beceri="rica etme",
  surum=2)
# 19
Q("S5", "K2 En uygun", "zor",
  'Yusuf is new at school. He asks Ece: "Can I use my phone in class?" Ece checks the school rules chart before she answers.\n\n**Which answer gives correct information and is polite?**',
  "I'm afraid not. We mustn't use phones in class, but you can use it at break time.",
  [("Yes, you must use it all the time.", "Kurala aykırı."),
   ("No! Go away!", "Kaba."),
   ("I'm afraid not. We must use phones in class.", "Çelişkili.")],
  "Bilgi kibarca ve doğru aktarılır.", 'Çizelge: telefon – derste ✗, teneffüste ✓, kütüphanede ✗.', "Kibar ret + doğru bilgi.",
  g=TABLO(["School Rules", "In lessons", "At break time", "In the library"], [["!akilli_telefon:use your phone", "@carpi", "@tik", "@carpi"], ["!sandvic:eat", "@carpi", "@tik", "@carpi"], ["!futbol_topu:play ball", "@carpi", "@tik", "@carpi"], ["!kitap_acik:read books", "@tik", "@tik", "@tik"]], renk="#FDE2E4", punto=38), uzun=True,
  tarif='Okul kuralları çizelgesi: dört eylem × ders/teneffüs/kütüphane, tik/çarpı.', beceri="bilgi aktarma",
  surum=2,
  uyaran='tablo')
# 20
Q("S1", "K2 Hazırlık", "orta",
  'Before his talk about school duties, Kerem writes notes on a card.\n\n**Which note is the most useful for his talk?**',
  "My duty: board monitor – clean the board – after every lesson",
  [("My shoes: black – size 36", "Konu dışı."),
   ("My cat: Tekir – 2 years old", "Konu dışı."),
   ("My favourite song: …", "Konu dışı.")],
  "Konuşma notu konuya ait anahtar bilgileri içerir.", "Konu: school duties.", "Görev notu.",
  g=BELGE("Kerem's Talk Notes", "• Topic: My duty at school\n• ______\n• Why I like it", ["kalem"], kisi="kerem", renk="#E8E0F7"),
  uyaran="belge", tarif="Kerem'in konuşma kartı.", beceri="konuşmaya hazırlık",
  surum=2)

# ---------------- OYSS
OY("S3", "OYSS (görselli)", "orta",
   'Ayşe has a role card for this term. Imagine you are Ayşe and **prepare** a short talk for your class.',
   [P("**Write** three sentences about your duty.", "I'm the library monitor. I put the books on the shelves. I help my friends find books.", 6, "Her doğru cümle 2 puan."),
    P("**Write** one sentence about how you feel about this duty.", "I feel happy because I love books.", 2)],
   "Rol kartından konuşma metni.", g=BELGE("ROLE CARD: Ayşe", "Duty: library monitor\nWhen: every lunch break\nTasks: put books on the shelves, help friends\nFeeling: ☺", ["kitaplik", "kitap_yigini"], kisi="ayse", renk="#D7E8F7"),
   uyaran="belge", tarif="Ayşe'nin rol kartı.", beceri="konuşma metni oluşturma",
  surum=2)

OY("S5", "OYSS (görselli)", "orta",
   'Kerem and Yusuf are new classmates. Kerem asks Yusuf about his school routine. **Complete** the dialogue.',
   [P("Kerem: \"What time do you get up?\" – Yusuf: \"______\"", "I get up at seven o'clock.", 2),
    P("Kerem: \"______\" – Yusuf: \"I go to school by bus.\"", "How do you go to school?", 2),
    P("Kerem: \"Do you have a duty at school?\" – Yusuf: \"______\"", "Yes, I do. I'm the plant monitor.", 2)],
   "Diyalog tamamlama.", g=SOHBET("kerem", "yusuf", [("sol", "What time do you get up?"), ("sag", "______"), ("sol", "______"), ("sag", "I go to school by bus.")]),
   tarif="Kerem-Yusuf mesajlaşması.", beceri="soru-cevap",
  surum=2)

OY("S4", "OYSS (görselli)", "zor",
   '6A is going to choose a class president, and you want to be the president. The class notice board gives the rules for the speeches. **Prepare** a short speech (4–5 sentences).',
   [P("**Write** your speech: introduce yourself, say two things you will do, ask for votes.", "Hello, I'm Ece. I want to be your class president. I will listen to your ideas. I will help our teacher. Please vote for me!", 10, "Tanıtım 2, iki vaat 4, oy çağrısı 2, dil 2 puan.")],
   "Seçim konuşması.", g=PANO("6A · Class President Election", [("oy_sandigi", "Speeches: Friday at 10.00 in the classroom", "#FFF6B3"), ("kronometre", "Time: one minute for each student", "#D7F0FF"), ("kalem", "In your speech: say who you are, give two promises and ask for votes", "#E2F7D5"), ("okul_zili", "Voting day: Monday after the first bell", "#FDE2E4")]),
   tarif='Seçim panosu: konuşma günü, süre, konuşmanın içeriği, oylama günü.', beceri="konuşma metni",
  surum=2,
  uyaran='belge')

OY("S2", "OYSS (bağlam)", "kolay",
   "Yusuf is new at school and asks Kerem three questions.\n1. What time does school start?  2. What's your duty?  3. Where is the library?\nKerem's answers are mixed:\na. It's on the first floor.  b. At half past eight.  c. I'm the board monitor.\n**Match** the questions with the answers.",
   [P("**Write** the matches.", "1-b, 2-c, 3-a", 3, "Her doğru eşleşme 1 puan.")],
   "Soru-cevap eşleştirme.", uyaran="metin", beceri="model diyalog",
  surum=2)

OY("S6", "OYSS (bağlam)", "orta",
   "In today's English lesson, you spoke English in front of your classmates. Think about that moment.",
   [P("**Write** how you felt and why.", "I felt nervous because I didn't know some words.", 2),
    P("**Write** one thing you can do to speak better next time.", "I can practise with my friends before the lesson.", 2)],
   "Konuşma sürecini değerlendirme.", uyaran="metin", beceri="yansıtma",
  surum=2)

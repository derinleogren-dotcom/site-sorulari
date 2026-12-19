from kit6 import *

# 1
Q("S2", "K2 Görev teklif", "kolay",
  "The teacher wants a volunteer for the plants.\n\nTeacher: \"Who wants to water the plants this week?\"\n\n**What does Elif say to volunteer?**",
  "I can do it, Ms Kaya!",
  [("No, thank you. I'm full.", "Yemek ikramına cevap."),
   ("It's on the table.", "Yer bildirir."),
   ("At half past eight.", "Saat bildirir.")],
  "Gönüllü olma kalıbı: I can do it.", "Yerde saksı ve sulama kabı.", "I can do it!",
  g=TB("ING6_T1S_G01", ["Who wants to water the plants?", "______"]), tarif="Öğretmen görev istiyor; Elif ve Emre.", beceri="gönüllü olma")
# 2
Q("S4", "K10 Seçim konuşması", "orta",
  "Ali is giving a speech to his classmates. He wants to be the class president.\n\n**Which sentence is the best for his speech?**",
  "If you choose me, I will listen to your ideas and help everybody.",
  [("I don't want to be the class president.", "Konuşma amacıyla çelişir."),
   ("Please give me your sandwiches.", "Uygunsuz."),
   ("My favourite colour is blue.", "İlgisiz.")],
  "Seçim konuşması vaat ve gerekçe içerir.", "Ali tahta önünde, duvarda seçim afişi.", "Vaat cümlesi.",
  g=TBY("ING6_T1S_G02", [("baslik", (0.36, 0.08, 0.28, 0.07), "VOTE FOR ALI!", {"punto": 40}), ("metin", (0.385, 0.36, 0.23, 0.1), ["Class President 6B", "Vote on Friday!"], {"punto": 30, "aralik": 1.3})], ek=[balon(0.02, 0.04, 0.31, 0.18, "______")]), uzun=True, tarif="Ali'nin seçim konuşması.", beceri="ikna edici konuşma")
# 3
Q("S2", "K2 Saat sorma", "kolay",
  "Can asks Zeynep the time. Look at the clock.\n\n**What does Zeynep say?**",
  "It's half past ten.",
  [("It's ten o'clock.", "Yelkovan 6'da."),
   ("It's half past eleven.", "Akrep 10-11 arası."),
   ("It's on Monday.", "Gün bildirir.")],
  "Saat sorusuna saat kalıbıyla cevap.", "Saat 10.30.", "half past ten.",
  g=TB("ING6_T1S_G03", ["What time is it, Zeynep?", "______"]), tarif="Can saati soruyor; saat 10.30.", beceri="saat sorma-söyleme")
# 4
Q("S3", "K6 Rol kartı", "orta",
  "Look at the role cards. Students talk about their duties.\n\n**Which speaker has the card with the bin and the broom?**",
  "\"I keep the classroom clean. I sweep the floor and empty the bin.\"",
  [("\"I'm responsible for the books and I ring the bell.\"", "Kitap-zil kartı."),
   ("\"I water the plants every morning.\"", "Sulama-saksı kartı."),
   ("\"I put up the flags and balloons for celebrations.\"", "Bayrak-balon kartı.")],
  "Kart ikonları konuşmanın içeriğini belirler.", "Kartlar: çöp-süpürge, kitap-zil, sulama-saksı, bayrak-balon.", "Temizlik cümlesi.",
  g=TBY("ING6_T1S_G04", [("baslik", (0.03 + 0.38 * 0.45 + c * 0.49, 0.04 + 0.08 * 0.42 + r_ * 0.48, 0.18, 0.0672), ad, {"punto": 40, "temiz": True}) for (c, r_), ad in zip([(0, 0), (1, 0), (0, 1), (1, 1)], ["Emre", "Zeynep", "Can", "Defne"])] + [("metin", (0.03 + 0.38 * 0.45 + c * 0.49, 0.04 + 0.56 * 0.42 + r_ * 0.48, 0.56 * 0.45, 0.17), [t], {"punto": 36}) for (c, r_), t in zip([(0, 0), (1, 0), (0, 1), (1, 1)], ["Cleaning monitor", "Library monitor", "Plant monitor", "Celebration helper"])]), uzun=True, tarif="4 rol kartı.", beceri="rolünü anlatma")
# 5
Q("S5", "K6 Mesaj ↔ yanıt", "orta",
  "Defne is texting her friend about her routine.\n\n**Which message completes the conversation?**",
  "I usually do it after dinner.",
  [("I go to bed at nine.", "Ödev zamanı sorulmuş; yatma saati değil."),
   ("Yes, I am.", "Soru 'When' ile."),
   ("My brother is ten.", "İlgisiz.")],
  "Soru sözcüğü (When) yanıtın türünü belirler.", "'When do you do your homework?'", "after dinner.",
  g=TB("ING6_T1S_G05", ["Hi Defne! When do you do your homework?", "______", "Me too! Then I read a book.", "Great!"]), tarif="Defne'nin telefonunda 4 mesaj.", beceri="rutin sohbeti")
# 6
Q("S2", "K2 Tebrik", "kolay",
  "Can and Elif are giving a card and a present to their teacher.\n\n**What do they say?**",
  "Happy Teachers' Day! We love you.",
  [("Happy New Year!", "Gün yanlış."),
   ("Congratulations on your exam!", "Sınav yok."),
   ("Get well soon!", "Hasta değil.")],
  "Kutlama ifadesi güne uygun olmalı.", "Kart, hediye, konfeti; öğretmen.", "Öğretmenler Günü kutlaması.",
  g=TB("ING6_T1S_G06", ["______", "Oh, thank you, children!"]), tarif="Can ve Elif öğretmene hediye uzatıyor.", beceri="kutlama")
# 7
Q("S4", "K10 Kutlama anlatımı", "orta",
  "Elif is on the stage on 29th October.\n\n**Which sentence is the best start for her speech?**",
  "Today we are celebrating the 103rd anniversary of our Republic.",
  [("Today is my birthday and I am twelve.", "Bağlam bayram."),
   ("Today we are visiting a museum.", "Okul töreni."),
   ("Today the canteen sells pizza.", "Uygunsuz.")],
  "Tören konuşması günün anlamıyla açılır.", "Sahne, bayrak, bayrak dizileri.", "Cumhuriyet'in yıl dönümü.",
  g=TB("ING6_T1S_G07", ["______"]), uzun=True, tarif="Elif sahnede şiir okuyor.", beceri="tören konuşması")
# 8
Q("S5", "K2 Bilgi boşluğu", "zor",
  "Ece and Kerem are doing a pair activity. Ece has card A and Kerem has card B. Ece wants to learn Defne's duty.\n\n**Which question should Ece ask?**",
  "What does Defne do in the classroom?",
  [("Where does Defne live?", "Görev sorulmalı."),
   ("What time is it?", "İlgisiz."),
   ("Do you like Defne?", "Bilgi boşluğunu kapatmaz.")],
  "Bilgi boşluğu etkinliğinde eksik bilgi soruyla istenir.", "A kartında Defne'nin görevi boş.", "What does Defne do…?",
  g=TBY("ING6_T1S_G08", [("baslik", (x, 0.06, 0.43, 0.12), t, {"punto": 44}) for x, t in [(0.04, "Card A · Ece"), (0.53, "Card B · Kerem")]], ek=[kutu(x + 0.152, 0.25 + i * 0.17, 0.075, 0.1, ad, kalin=True, maks=34, ic=0.04) for x in (0.04, 0.53) for i, ad in enumerate(["Ali", "Elif", "Can", "Defne"])]), tarif="A ve B bilgi kartları.", beceri="bilgi isteme")
# 9
Q("S1", "K1 Hazırlık", "kolay",
  "Ali meets Defne at the school door. Look at Ali's thought bubble.\n\n**What is Ali going to talk about?**",
  "His plan for the day: the bell and the chess club",
  [("His summer holiday", "Düşüncede yok."),
   ("His new bike", "Yok."),
   ("A film on TV", "Yok.")],
  "Konuşma öncesi düşünce balonu konuyu gösterir.", "Düşünce: zil, satranç.", "Günlük plan.",
  g=TB("ING6_T1S_G09", ["Good morning, Defne!"]), tarif="Okul kapısında Ali ve Defne; düşüncede zil ve satranç.", beceri="konuşmaya hazırlık")
# 10
Q("S6", "K6 Durum ↔ duygu", "orta",
  "Look at pictures I–III.\n\n**Which sentences match the pictures?**",
  "I: \"I'm happy. I finished my duty!\"  II: \"I'm sad. My plant is dry.\"  III: \"Oh! I'm surprised. The bell is ringing!\"",
  [("I: \"I'm sad.\"  II: \"I'm happy.\"  III: \"I'm surprised.\"", "I ve II ters."),
   ("I: \"I'm surprised.\"  II: \"I'm happy.\"  III: \"I'm sad.\"", "Sıra karışık."),
   ("I: \"I'm tired.\"  II: \"I'm hungry.\"  III: \"I'm angry.\"", "Resimlerle uyumsuz.")],
  "Yüz ifadesi ve durum duygu cümlesiyle eşlenir.", "I görev bitti mutlu, II bitki kurudu üzgün, III zil şaşkın.", "mutlu/üzgün/şaşkın.",
  g=TB("ING6_T1S_G10", ["I", "II", "III"]), uzun=True, tarif="3 panel duygu.", beceri="duygu ifade etme")
# 11
Q("S3", "K2 Röportaj", "orta",
  "Zeynep is interviewing the school cleaner for the school newspaper.\n\n**Which question is the best for the interview?**",
  "What time do you start work in the morning?",
  [("Are you a student?", "Bilinen bilgi."),
   ("Is the sky blue?", "İlgisiz."),
   ("Do you like my camera?", "Röportaj amacına uymaz.")],
  "Röportaj sorusu kişinin işi/rutini hakkındadır.", "Kamera, temizlik görevlisi.", "İş saati sorusu.",
  g=TBX("ING6_T1S_G11", dict(nesneler=[("kamera", 0.318, 0.745, 0.06, "merkez"), ("supurge", 0.7525, 0.785, 0.4, "merkez", -22.3)]), [balon(0.03, 0.04, 0.36, 0.2, "______"), balon(0.61, 0.04, 0.36, 0.2, "At seven o'clock.")]), tarif="Zeynep röportaj yapıyor.", beceri="soru sorma")
# 12
Q("S3", "K7 Diyalog sıralama", "zor",
  "Emre is talking to his teacher in the classroom. The lines of the dialogue are mixed.\n\n(1) \"Good morning, Mr Demir!\"\n(2) \"Can you give out the books, please?\"\n(3) \"Thank you, Emre. Well done!\"\n(4) \"Sure. Here you are.\"\n\n**Which is the correct order of the dialogue?**",
  "1 – 2 – 4 – 3",
  [("1 – 3 – 2 – 4", "Teşekkür en sonda."),
   ("2 – 1 – 4 – 3", "Selam önce."),
   ("1 – 4 – 2 – 3", "Rica önce gelir.")],
  "Diyalog: selam → rica → kabul → teşekkür.", "Replikler karışık.", "1-2-4-3.",
  beceri="diyalog düzenleme")
# 13
Q("S4", "K10 Sunum", "orta",
  "Can is presenting his daily routine to the class with a poster.\n\n**Which sentence is the best for his presentation?**",
  "First, I get up at seven. Then I go to school by bus.",
  [("I got up at seven last year.", "Rutin geniş zamanla anlatılır."),
   ("You get up at seven.", "Kendi rutinini anlatıyor."),
   ("Get up at seven!", "Emir; sunum değil.")],
  "Sunumda sıralama sözcükleri ve geniş zaman kullanılır.", "Panoda 4 saat ve ikon.", "First…, Then…",
  g=TB("ING6_T1S_G13"), tarif="Can rutin sunumu yapıyor.", beceri="sunum")
# 14
Q("S5", "K2 Tercih", "orta",
  "Elif is at the club fair. She loves painting. Look at the tables.\n\n**What does Elif say to the club leader?**",
  "I'd like to join the art club. When do you meet?",
  [("I'd like a cheese sandwich, please.", "Kantin bağlamı."),
   ("I want to go home now.", "Kulüp tercihi yok."),
   ("Painting is a fruit.", "Anlamsız.")],
  "Tercih bildirme + bilgi isteme.", "Satranç, gitar, resim masaları.", "Kulübe katılma isteği.",
  g=TBX("ING6_T1S_G14", ogeler=[balon(0.58, 0.04, 0.36, 0.18, "______")] + [kutu(0.09 + i * 0.31, 0.755, 0.22, 0.07, t, kalin=True, maks=34) for i, t in enumerate(["CHESS CLUB", "MUSIC CLUB", "ART CLUB"])], ek_ham=[lambda W, H: "".join(K.rect((0.09 + i * 0.31) * W, 0.755 * H, 0.22 * W, 0.07 * H, "#FFFFFF", rx=8, sw=2.5) for i in range(3))]), tarif="Kulüp tanıtım standları.", beceri="tercih bildirme")
# 15
Q("S6", "K13 Anlatım", "orta",
  "Emre is talking to his grandfather at home about his school day.\n\n**Which sentence is Emre most probably saying?**",
  "Grandpa, I'm the recycling monitor this week. I collect the rubbish and sweep the floor.",
  [("Grandpa, I'm the plant monitor. I water the flowers.", "Düşüncede çöp kutusu ve süpürge."),
   ("Grandpa, I play the guitar in the music club.", "Düşüncede yok."),
   ("Grandpa, I don't have any duties.", "Düşünce balonuyla çelişir.")],
  "Düşünce balonu anlatılan deneyimi gösterir.", "Düşünce: çöp kutusu, süpürge.", "Temizlik görevi.",
  g=TB("ING6_T1S_G15"), uzun=True, tarif="Emre dedesine anlatıyor.", beceri="deneyim paylaşma")
# 16
Q("S1", "K5 Hazırlık", "kolay",
  "You are going to talk about \"National Days at My School\".\n\n**Which word list is the most useful?**",
  "flag, ceremony, poem, celebrate",
  [("pizza, juice, sandwich, apple", "Yiyecek."),
   ("doctor, nurse, hospital, medicine", "Hastane."),
   ("beach, sea, swim, sun", "Tatil.")],
  "Konuşmaya hazırlıkta konuya uygun sözcükler seçilir.", "Konu: national days.", "flag, ceremony…",
  uyaran="metin", beceri="konuşmaya hazırlık")
# 17
Q("S6", "Grafikli", "zor",
  "Students in 6B voted: \"How do you feel when you speak English in class?\" Kerem talks about the results.\n\n**Which sentence does Kerem say correctly?**",
  "Most of my classmates feel happy, but some of them feel nervous.",
  [("Nobody feels nervous.", "Nervous çubuğu 8."),
   ("Most of my classmates feel bored.", "Bored en düşük (2)."),
   ("The same number of students feel happy and nervous.", "14 ≠ 8.")],
  "Grafik konuşmada doğru yorumlanır.", "happy 14, nervous 8, bored 2.", "Çoğu mutlu, bazıları gergin.",
  g=CUBUK([14, 8, 2], ["ece_on_duz", "ayse_on_duz", "yusuf_on_duz"], 16, 8, adlar=["happy", "nervous", "bored"], baslik="How do you feel when you speak English?"),
  uyaran="grafik", uzun=True, tarif="Duygu anket grafiği.", beceri="sonuçları sözlü aktarma")
# 18
Q("S2", "K8 Boşluk doldurma", "orta",
  "Read the model dialogue.\n\nAyşe: \"Excuse me, Ms Kaya. ______\"\nMs Kaya: \"Of course, Ayşe. Bring it back next week.\"\n\n**Which line completes the dialogue?**",
  "Can I borrow this book, please?",
  [("Where is the canteen?", "Cevapla uyumsuz."),
   ("I'm the class president.", "Rica yok."),
   ("What's your name?", "Ad sorusu.")],
  "Model diyalogda rica-izin kalıbı.", "'Bring it back next week'.", "Can I borrow…?",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ogrt_k", "yan_duz", 0.7, 0.7, True), ("ayse", "yan_duz", 0.35, 0.55)], nesneler=[("kitap_acik", 0.5, 0.6, 0.1)], balon=[(0.03, 0.03, 0.4, 0.2, 0.35, 0.35), (0.57, 0.03, 0.4, 0.2, 0.68, 0.3)]),
       [balon(0.03, 0.03, 0.4, 0.2, "Excuse me, Ms Kaya. ______"), balon(0.57, 0.03, 0.4, 0.2, "Of course! Bring it back next week.")]),
  tarif="Ayşe kütüphanede öğretmenle.", beceri="rica etme")
# 19
Q("S5", "K2 En uygun", "zor",
  "Yusuf is new at school. He asks Ece about the rules.\n\nYusuf: \"Can I use my phone in class?\"\n\n**Which answer gives correct information and is polite?**",
  "I'm afraid not. We mustn't use phones in class, but you can use it at break time.",
  [("Yes, you must use it all the time.", "Kurala aykırı."),
   ("No! Go away!", "Kaba."),
   ("I'm afraid not. We must use phones in class.", "Çelişkili.")],
  "Bilgi kibarca ve doğru aktarılır.", "Sınıfta telefon yasak.", "Kibar ret + doğru bilgi.",
  g=SC(dict(bg="ap_sinif", kisiler=[("yusuf", "yan_duz", 0.3, 0.56), ("ece", "yan_duz", 0.65, 0.55, True)], nesneler=[("akilli_telefon", 0.42, 0.5, 0.07, "merkez")],
            ham=[lambda W, H: K.yasak_isareti(0.88 * W, 0.2 * H, 0.1 * H, "akilli_telefon")])), uzun=True,
  tarif="Yusuf ve Ece; duvarda telefon yasağı işareti.", beceri="bilgi aktarma")
# 20
Q("S1", "K2 Hazırlık", "orta",
  "Before his talk about school duties, Kerem writes notes on a card.\n\n**Which note is the most useful for his talk?**",
  "My duty: board monitor – clean the board – after every lesson",
  [("My shoes: black – size 36", "Konu dışı."),
   ("My cat: Tekir – 2 years old", "Konu dışı."),
   ("My favourite song: …", "Konu dışı.")],
  "Konuşma notu konuya ait anahtar bilgileri içerir.", "Konu: school duties.", "Görev notu.",
  g=BELGE("Kerem's Talk Notes", "• Topic: My duty at school\n• ______\n• Why I like it", ["kalem"], kisi="kerem", renk="#E8E0F7"),
  uyaran="belge", tarif="Kerem'in konuşma kartı.", beceri="konuşmaya hazırlık")

# ---------------- OYSS
OY("S3", "OYSS (görselli)", "orta",
   "Look at Ayşe's role card. Imagine you are Ayşe. **Prepare** a short talk.",
   [P("**Write** three sentences about your duty.", "I'm the library monitor. I put the books on the shelves. I help my friends find books.", 6, "Her doğru cümle 2 puan."),
    P("**Write** one sentence about how you feel about this duty.", "I feel happy because I love books.", 2)],
   "Rol kartından konuşma metni.", g=BELGE("ROLE CARD: Ayşe", "Duty: library monitor\nWhen: every lunch break\nTasks: put books on the shelves, help friends\nFeeling: ☺", ["kitaplik", "kitap_yigini"], kisi="ayse", renk="#D7E8F7"),
   uyaran="belge", tarif="Ayşe'nin rol kartı.", beceri="konuşma metni oluşturma")

OY("S5", "OYSS (görselli)", "orta",
   "Kerem asks Yusuf about his school routine. **Complete** the dialogue.",
   [P("Kerem: \"What time do you get up?\" – Yusuf: \"______\"", "I get up at seven o'clock.", 2),
    P("Kerem: \"______\" – Yusuf: \"I go to school by bus.\"", "How do you go to school?", 2),
    P("Kerem: \"Do you have a duty at school?\" – Yusuf: \"______\"", "Yes, I do. I'm the plant monitor.", 2)],
   "Diyalog tamamlama.", g=SOHBET("kerem", "yusuf", [("sol", "What time do you get up?"), ("sag", "______"), ("sol", "______"), ("sag", "I go to school by bus.")]),
   tarif="Kerem-Yusuf mesajlaşması.", beceri="soru-cevap")

OY("S4", "OYSS (görselli)", "zor",
   "You want to be the class president. **Prepare** a short speech (4–5 sentences).",
   [P("**Write** your speech: introduce yourself, say two things you will do, ask for votes.", "Hello, I'm Ece. I want to be your class president. I will listen to your ideas. I will help our teacher. Please vote for me!", 10, "Tanıtım 2, iki vaat 4, oy çağrısı 2, dil 2 puan.")],
   "Seçim konuşması.", g=SC(dict(bg="ap_sinif", kisiler=[("ece", "on_gosteren", 0.5, 0.6)], nesneler=[("oy_sandigi", 0.8, 0.97, 0.2)])),
   tarif="Ece sınıf önünde; oy sandığı.", beceri="konuşma metni")

OY("S2", "OYSS (bağlam)", "kolay",
   "**Match** the questions with the answers and **write** the letters.\n1. What time does school start?  2. What's your duty?  3. Where is the library?\na. It's on the first floor.  b. At half past eight.  c. I'm the board monitor.",
   [P("**Write** the matches.", "1-b, 2-c, 3-a", 3, "Her doğru eşleşme 1 puan.")],
   "Soru-cevap eşleştirme.", uyaran="metin", beceri="model diyalog")

OY("S6", "OYSS (bağlam)", "orta",
   "Think about the last time you spoke English in class.",
   [P("**Write** how you felt and why.", "I felt nervous because I didn't know some words.", 2),
    P("**Write** one thing you can do to speak better next time.", "I can practise with my friends before the lesson.", 2)],
   "Konuşma sürecini değerlendirme.", uyaran="metin", beceri="yansıtma")

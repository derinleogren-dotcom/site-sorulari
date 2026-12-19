from kit6 import *

# 1
Q("S2", "K2 İzin isteme", "kolay",
  "Ali needs a ruler in the Maths lesson.\n\n**What does he say to his friend?**",
  "Can I borrow your ruler, please?",
  [("Can you close the door?", "İlgisiz."),
   ("Where do you live?", "İlgisiz."),
   ("I don't like rulers.", "Rica yok.")],
  "Ödünç isteme kalıbı.", "Ali'nin cetveli yok.", "Can I borrow…?",
  g=SC(dict(bg="ap_sinif", masa=[(0.27, 0.66, 0.46)], kisiler=[("ali", "yan_oturan", 0.2, 0.56), ("elif", "yan_oturan", 0.8, 0.56, True)], nesneler=[("kitap_acik", 0.4, 0.665, 0.06), ("cetvel", 0.62, 0.665, 0.03)], balon=[(0.03, 0.03, 0.4, 0.2, 0.22, 0.3)]),
       [balon(0.03, 0.03, 0.4, 0.2, "______")]), tarif="Ali Elif'ten cetvel istiyor.", beceri="ödünç isteme")
# 2
Q("S2", "K2 Anlamadığını söyleme", "kolay",
  "The teacher speaks very fast. Ece doesn't understand.\n\n**What does Ece say?**",
  "Sorry, can you say it again, please?",
  [("Yes, I do.", "Anlamadığını belirtmez."),
   ("Good morning!", "Selam."),
   ("It's my book.", "İlgisiz.")],
  "Sınıf dili: tekrar isteme.", "Anlamadı.", "Can you say it again?",
  g=SC(dict(bg="ap_sinif", kisiler=[("ogrt_k", "yan_gosteren", 0.25, 0.72), ("ece", "yan_duz", 0.7, 0.55, True)], dusunce=[(0.6, 0.03, 0.3, 0.25, 0.7, 0.3, ["yuz:uzgun"])])), tarif="Ece anlamıyor.", beceri="sınıf dili")
# 3
Q("S3", "K6 Mesaj ↔ yanıt", "orta",
  "Kerem and Yusuf are talking about their routines.\n\n**Which line completes the dialogue?**",
  "I usually get up at half past six.",
  [("I'm in the sixth grade.", "Saat sorusu."),
   ("I go by bus.", "Ulaşım sorusu değil."),
   ("Twice a week.", "Sıklık değil saat.")],
  "Soru-cevap uyumu.", "What time do you get up?", "Saat cevabı.",
  g=SOHBET("kerem", "yusuf", [("sol", "What time do you get up on school days?"), ("sag", "______"), ("sol", "Wow, early! I get up at seven.")]), tarif="Kerem-Yusuf mesajı.", beceri="rutin konuşması")
# 4
Q("S4", "K10 Sunum", "orta",
  "Ayşe is presenting the survey results in class.\n\n**Which sentence is the best for her presentation?**",
  "Twenty students do their homework after school, and ten students do it after dinner.",
  [("I like homework.", "Sonuç yok."),
   ("Homework is on page 10.", "İlgisiz."),
   ("Please give me your homework.", "Sunum değil.")],
  "Sunumda veri aktarılır.", "Anket grafiği.", "Sayısal aktarım.",
  g=CUBUK([20, 10], ["okul_cantasi", "yemek_sofrasi"], 25, 5, adlar=["after school", "after dinner"], baslik="When do you do homework?"), uyaran="grafik", uzun=True, tarif="Ödev zamanı grafiği.", beceri="veriyi sözlü aktarma")
# 5
Q("S1", "K5 Hazırlık", "kolay",
  "You will talk about \"My Classroom\".\n\n**Which question helps you prepare?**",
  "What is there in my classroom?",
  [("What is my favourite film?", "Konu dışı."),
   ("Where is the beach?", "Konu dışı."),
   ("How old is my cat?", "Konu dışı.")],
  "Hazırlık soruları konuya yönelik.", "Konu: classroom.", "Sınıf sorusu.",
  uyaran="metin", beceri="konuşmaya hazırlık")
# 6
Q("S5", "K2 Bilgi verme", "orta",
  "A new student asks Kerem: \"Where is the science lab?\"\n\n**Which answer is clear and correct?**",
  "It's on the second floor, next to the library.",
  [("It's at half past nine.", "Saat."),
   ("It's very big.", "Yer bilgisi yok."),
   ("Yes, it is.", "Wh- sorusuna uygun değil.")],
  "Yer sorusuna konum bilgisi.", "Where…?", "Kat ve yan bilgisi.",
  g=SC(dict(bg="ap_okul_bahce", kisiler=[("kerem", "on_gosteren", 0.3, 0.55), ("yusuf", "yan_duz", 0.7, 0.55, True)])), tarif="Kerem yeni öğrenciye yol tarif ediyor.", beceri="bilgi verme")
# 7
Q("S3", "K7 Diyalog sıralama", "orta",
  "**Put the dialogue in order.**\n\n(1) \"On the 30th of November.\"\n(2) \"When is our Science project due?\"\n(3) \"OK, thanks!\"\n(4) \"That's in two weeks!\"",
  "2 – 1 – 4 – 3",
  [("1 – 2 – 3 – 4", "Soru önce."),
   ("2 – 4 – 1 – 3", "Cevap önce gelir."),
   ("2 – 1 – 3 – 4", "Teşekkür sonda.")],
  "Soru → cevap → tepki → teşekkür.", "Diyalog akışı.", "2-1-4-3.",
  g=SC(dict(bg="ap_sinif", masa=[(0.4, 0.7, 0.2)], kisiler=[("ece", "yan_duz", 0.3, 0.55), ("ayse", "yan_duz", 0.7, 0.55, True)], nesneler=[("mikroskop", 0.5, 0.705, 0.17)])), tarif="Ece ve Ayşe konuşuyor.", beceri="diyalog düzenleme")
# 8
Q("S2", "K8 Model", "orta",
  "Read the model dialogue.\n\nA: \"How often do you go to the library?\"\nB: \"______\"\n\n**Which completes it?**",
  "Once a week, on Wednesdays.",
  [("At nine o'clock.", "Saat."),
   ("By bus.", "Ulaşım."),
   ("With my sister.", "Kişi.")],
  "How often → sıklık.", "How often.", "Once a week.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ece", "yan_duz", 0.3, 0.55), ("kerem", "yan_duz", 0.7, 0.55, True)], balon=[(0.03, 0.03, 0.42, 0.2, 0.3, 0.33), (0.55, 0.03, 0.42, 0.2, 0.7, 0.33)]),
       [balon(0.03, 0.03, 0.42, 0.2, "How often do you go to the library?"), balon(0.55, 0.03, 0.42, 0.2, "______")]), tarif="Kütüphanede Ece-Kerem.", beceri="model diyalog")
# 9
Q("S6", "K6 Duygu", "orta",
  "Look at pictures I–III.\n\n**Which sentences match?**",
  "I: \"I'm nervous about the exam.\"  II: \"I'm proud. I got 100!\"  III: \"I'm tired. I studied a lot.\"",
  [("I: proud  II: nervous  III: tired", "I ve II ters."),
   ("I: tired  II: proud  III: nervous", "I ve III ters."),
   ("I: happy  II: angry  III: bored", "Uyumsuz.")],
  "Durum → duygu.", "I sınav öncesi endişe, II kupa, III yatakta yorgun.", "nervous/proud/tired.",
  g=SC(dict(tur="panel", sutun=3, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sinif", kisiler=[("yusuf", "on_uzgun", 0.4, 0.6)], nesneler=[("mektup", 0.75, 0.8, 0.12)]),
      dict(bg="ap_sinif", kisiler=[("ayse", "on_mutlu", 0.4, 0.6)], nesneler=[("kupa", 0.75, 0.85, 0.2)]),
      dict(bg="ap_yatak_oda", kisiler=[("kerem", "yan_uyuyan", 0.45, 0.3, False, 0.62)], nesneler=[("kitap_yigini", 0.8, 0.97, 0.15)])]), [bant(3, 1, 0.14, ["I", "II", "III"])]),
  uzun=True, tarif="3 panel: endişe, gurur, yorgunluk.", beceri="duygu ifade etme")
# 10
Q("S4", "K2 En uygun", "orta",
  "Yusuf is telling his friends about his study routine.\n\n**Which sentence uses correct language?**",
  "I always revise my notes before I go to bed.",
  [("I always revises my notes.", "I + revise."),
   ("I revise always my notes.", "Zarf yeri."),
   ("I am always revise my notes.", "Yapı hatalı.")],
  "Doğru dil kullanımı.", "Özne + sıklık zarfı + fiil.", "Doğru cümle.",
  uyaran="metin", beceri="dil doğruluğu")
# 11
Q("S5", "K2 Öneri", "zor",
  "Ece says: \"I can't remember new words.\"\n\n**What is the best advice?**",
  "Why don't you write them on cards and revise them every day?",
  [("Don't study at all.", "Yararsız."),
   ("You must eat more chocolate.", "İlgisiz."),
   ("Words are not important.", "Uygunsuz.")],
  "Öneri kalıbı: Why don't you…?", "Problem: kelime unutma.", "Kelime kartı önerisi.",
  g=SC(dict(bg="ap_kutuphane", kisiler=[("ece", "yan_duz", 0.3, 0.55), ("ayse", "yan_duz", 0.7, 0.55, True)], dusunce=[(0.03, 0.03, 0.32, 0.25, 0.28, 0.3, ["yuz:uzgun", "kitap_acik"])])), uzun=True, tarif="Ece dertleniyor.", beceri="öneri verme")
# 12
Q("S3", "K1 Öncüllü", "zor",
  "Kerem plans his talk about his class:\n\"There are 28 students. We have English on the 1st, 3rd and 5th days of the week. Our class is on the 2nd floor.\"\n\n**I.** English is on Monday, Wednesday and Friday.\n**II.** The class is on the first floor.\n**III.** There are twenty-eight students.\n\n**Which are correct?**",
  "I and III",
  [("Only III", "I de doğru."),
   ("II and III", "2. kat."),
   ("I, II and III", "II yanlış.")],
  "Sıra sayısı ve sayı bilgisi yorumlanır.", "1st/3rd/5th gün = Pzt/Çar/Cuma.", "I ve III.",
  g=SC(dict(bg="ap_sinif", kisiler=[("kerem", "on_gosteren", 0.5, 0.62)])), tarif="Kerem sınıf önünde.", beceri="konuşma içeriği")
# 13
Q("S6", "K2 Yansıtma", "orta",
  "After her presentation, Ayşe says:\n\n**Which sentence shows reflection?**",
  "I spoke clearly, but next time I'll look at the audience more.",
  [("The presentation is about plants.", "Bilgi."),
   ("Thank you for listening.", "Kapanış."),
   ("My name is Ayşe.", "Tanıtım.")],
  "Yansıtma: değerlendirme + hedef.", "next time.", "Yansıtma cümlesi.",
  g=SC(dict(bg="ap_sinif", kisiler=[("ayse", "on_duz", 0.5, 0.62)], nesneler=[("projeksiyon", 0.85, 0.045, 0.12, "ust")], ham=[PERDE(0.3, 0.07, 0.38, 0.25)])), uzun=True, tarif="Ayşe sunum sonrası.", beceri="yansıtma")
# 14
Q("S2", "K2 Kibar rica", "orta",
  "Yusuf wants to open the window in class.\n\n**What does he say to the teacher?**",
  "Excuse me, can I open the window, please?",
  [("Open the window!", "Kaba emir."),
   ("The window is blue.", "Rica değil."),
   ("I opened the window yesterday.", "Geçmiş.")],
  "Kibar izin.", "Öğretmene.", "Excuse me, can I…?",
  g=SC(dict(bg="ap_sinif", kisiler=[("yusuf", "yan_duz", 0.6, 0.55, True), ("ogrt_e", "yan_duz", 0.25, 0.72)])), tarif="Yusuf öğretmenle.", beceri="izin isteme")
# 15
Q("S5", "K3 Tablo", "orta",
  "Look at the table. Ece asks: \"Who studies the most?\"\n\n**What is the correct answer?**",
  "Can does. He studies for ninety minutes.",
  [("Elif does. She studies for sixty minutes.", "60 < 90."),
   ("Ali does. He studies for thirty minutes.", "En az."),
   ("Nobody studies.", "Yanlış.")],
  "Tablo karşılaştırması sözlü aktarılır.", "Ali 30, Elif 60, Can 90.", "Can.",
  g=TABLO(["Student", "Minutes a day"], [["Ali", "30"], ["Elif", "60"], ["Can", "90"]], ikon_sutun=["ali_on_duz", "elif_on_duz", "can_on_duz"]), uyaran="tablo", tarif="Çalışma süresi tablosu.", beceri="karşılaştırma")
# 16
Q("S1", "K2 Hazırlık", "orta",
  "Before a pair-work speaking task, Kerem writes notes.\n\n**Which note helps him most?**",
  "Ask: What time? How often? Where?",
  [("Draw a cat.", "İlgisiz."),
   ("Eat a sandwich.", "İlgisiz."),
   ("Close your book.", "İlgisiz.")],
  "Konuşmaya hazırlık notu.", "Pair-work soruları.", "Soru listesi.",
  g=BELGE("Kerem's Notes", "Topic: Our study routines\n______", ["kalem"], kisi="kerem", renk="#E8E0F7"), uyaran="belge", tarif="Kerem'in notları.", beceri="hazırlık")
# 17
Q("S4", "K10 Anlatım", "zor",
  "Ece tells about her class trip.\n\n**Which sentence is the best start?**",
  "On the 21st of October, our class went to the science museum.",
  [("I like bananas.", "İlgisiz."),
   ("Museums are buildings.", "Anlatı başlangıcı değil."),
   ("Goodbye everyone!", "Kapanış.")],
  "Anlatı: ne zaman, nerede.", "Gezi anlatımı.", "Tarih + yer.",
  g=SC(dict(bg="ap_sehir", arka_nesne=[("otobus", 0.5, 0.95, 0.45)], kisiler=[("ece", "on_duz", 0.15, 0.55), ("ayse", "on_duz", 0.85, 0.55)])), uzun=True, tarif="Gezi otobüsü.", beceri="olay anlatma")
# 18
Q("S3", "K2 Soru", "orta",
  "You want to learn your friend's favourite classroom activity.\n\n**Which question do you ask?**",
  "What's your favourite activity in class?",
  [("What's your phone number?", "İlgisiz."),
   ("Are you hungry?", "İlgisiz."),
   ("Where is your house?", "İlgisiz.")],
  "Amaca uygun soru.", "favourite activity.", "Doğru soru.",
  uyaran="metin", beceri="soru sorma")
# 19
Q("S6", "Grafikli", "zor",
  "The class voted for the best way to learn English.\n\n**Which sentence does Yusuf say correctly?**",
  "Songs are the most popular, but games are close behind.",
  [("Reading is the most popular.", "Okuma en az."),
   ("Games and songs got the same votes.", "12 ≠ 11."),
   ("Nobody chose reading.", "5 oy.")],
  "Grafik yorumu sözlü aktarılır.", "songs 12, games 11, reading 5.", "Şarkı önde.",
  g=CUBUK([12, 11, 5], ["radyo", "zar", "kitap_acik"], 14, 7, adlar=["songs", "games", "reading"], baslik="Best way to learn English"), uyaran="grafik", uzun=True, tarif="Öğrenme yolu grafiği.", beceri="görüş paylaşma")
# 20
Q("S5", "K2 En uygun", "orta",
  "Kerem missed the lesson. He asks Ece: \"What did we do in English?\"\n\n**Which answer is the most helpful?**",
  "We read a story on page 145 and did exercises 1 and 2.",
  [("It was fun.", "Bilgi eksik."),
   ("I don't know.", "Yardımcı değil."),
   ("English is a language.", "İlgisiz.")],
  "Bilgi aktaran cevap.", "Missed lesson.", "Sayfa ve alıştırma.",
  g=SOHBET("kerem", "ece", [("sol", "What did we do in English?"), ("sag", "______"), ("sol", "Thanks a lot!")]), tarif="Kerem-Ece mesajı.", beceri="bilgi aktarma")

# ---------------- OYSS
OY("S3", "OYSS (görselli)", "orta",
   "Look at Ece's routine. **Prepare** a short talk about it (4 sentences).",
   [P("**Write** your talk.", "Ece gets up at seven. She goes to school at eight. She does her homework at four. She goes to bed at ten.", 8, "Her doğru cümle 2 puan.")],
   "Rutin anlatımı.", g=SC(dict(_boyut=(1800, 700), ham=[lambda W, H: K.rutin_seridi(W, H, [(7, 0), (8, 0), (4, 0), (10, 0)], ["yatak_yan", "okul", "kalem", "ay_hilal_ilk"], renk="#FFF6E8")])),
   tarif="Ece'nin rutin şeridi.", beceri="sözlü metin oluşturma")

OY("S5", "OYSS (bağlam)", "orta",
   "**Complete** the dialogue.\nA: \"______?\"  B: \"I study for an hour every day.\"\nA: \"Where do you study?\"  B: \"______\"\nA: \"______?\"  B: \"Yes, I listen to quiet music.\"",
   [P("1st gap", "How long do you study? / How often do you study?", 2), P("2nd gap", "At my desk in my room.", 2), P("3rd gap", "Do you listen to music when you study?", 2)],
   "Diyalog tamamlama.", uyaran="metin", beceri="soru-cevap")

OY("S4", "OYSS (görselli)", "zor",
   "Look at the survey results. **Prepare** a short report for the class (3–4 sentences).",
   [P("**Write** the report.", "We asked 30 students. Fifteen students like group work. Ten like pair work and five like working alone. Most students like group work.", 8, "Veri 4, karşılaştırma 2, dil 2 puan.")],
   "Veriden sözlü rapor.", g=CUBUK([15, 10, 5], ["kalabalik" if False else "toplanti_masasi", "masa_tenisi_raket", "kitap_acik"], 20, 4, adlar=["group", "pair", "alone"], baslik="How do you like to work?"),
   uyaran="grafik", tarif="Çalışma tercihi grafiği.", beceri="rapor sunma")

OY("S2", "OYSS (bağlam)", "kolay",
   "**Write** what you say in these situations.",
   [P("You don't understand the teacher.", "Sorry, can you repeat that, please?", 2), P("You need a pencil.", "Can I borrow your pencil, please?", 2), P("You want to go out.", "Excuse me, can I go out, please?", 2)],
   "Sınıf dili.", uyaran="metin", beceri="sınıf dili")

OY("S6", "OYSS (bağlam)", "orta",
   "Think about your last pair-work speaking task.",
   [P("**Write** how you felt.", "I felt happy and a bit nervous.", 2), P("**Write** one thing to improve.", "I want to speak more slowly.", 2)],
   "Yansıtma.", uyaran="metin", beceri="yansıtma")

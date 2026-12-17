# E8.5.SI1 · 20 soru (internet alışkanlıkları hakkında konuşma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Mesaj · yanıt", "kolay", "resim",
  "Read Can and Elif's conversation.\n**Which line completes it?**",
  "Every day, for about four hours.",
  [("Never. I don't have a computer.", "'That's a lot!' ile çelişir."), ("I go online on my phone.", "Sıklık sorusuna yanıt değil."), ("Yesterday at five.", "Alışkanlık değil.")],
  "How often → sıklık.", "Sonraki satır 'Wow, that's a lot!'", "Doğru yanıt.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "How often do you go online, Elif?"), ("sag", "......"), ("sol", "Wow, that's a lot!")]),
  cizim="Can–Elif mesajı.", beceri="sıklık yanıtı")

# 2
Q("Mesaj · soru", "orta", "resim",
  "Read Emre and Defne's conversation.\n**Which question should Emre ask?**",
  "What do you usually do online?",
  [("How old are you?", "Yanıt etkinlik."), ("Where is your computer?", "Yanıt etkinlik."), ("Who is your best friend?", "Yanıt etkinlik.")],
  "Yanıttan soru.", "'I usually watch cooking videos.'", "Doğru soru.",
  g=lambda n: sohbet_genis(n, "emre", "defne", [("sol", "......"), ("sag", "I usually watch cooking videos. I love making cakes!")]),
  cizim="Emre–Defne; ilk satır boş.", beceri="soru kurma")

# 3
Q("Uygunsuz yanıt", "orta", "metin",
  "**Ali:** How long do you spend online every day?\n**Which answer is NOT suitable?**",
  "I use it for my homework.",
  [("About two hours.", "Uygun."), ("Not long. Only thirty minutes.", "Uygun."), ("Too long! Maybe five hours.", "Uygun.")],
  "How long → süre.", "Amaç yanıtı uyumsuz.", "Uygunsuz yanıt.", g=None, beceri="soru-yanıt uyumu")

# 4
Q("Grafikli · yanıt", "orta", "grafik",
  "The graph shows how many hours Kerem spends online each day.\n**Friend:** When do you spend the most time online?\n**Which is Kerem's answer?**",
  "On Saturdays. I spend about four hours online.",
  [("On Mondays. I spend about four hours online.", "Pazartesi 1."), ("On Wednesdays. I never go online.", "Çarşamba 2."), ("On Fridays. I spend about four hours online.", "Cuma 3.")],
  "Grafiğe dayalı yanıt.", "Pzt 1, Çar 2, Cum 3, Cmt 4.", "Cumartesi.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [1, 2, 3, 4], ["bilgisayar"] * 4, 5, 5, adlar=["Mon", "Wed", "Fri", "Sat"]),
  cizim="Kerem'in gün gün çevrimiçi saati.", beceri="grafikten yanıt")

# 5
Q("Tablo · yanıt", "orta", "tablo",
  "The table shows three friends' Internet habits (computer = online games, camera = video calls, book = e-books). Rows from top: Can, Elif, Emre.\n**Teacher:** Elif, do you play online games?\n**What does Elif say?**",
  "No, I never play them. But I read e-books.",
  [("Yes, I play them every day.", "Oyun ✗."), ("No, and I never read e-books either.", "E-kitap ✓."), ("Yes, and I make video calls too.", "Oyun ✗.")],
  "Tablodan yanıt.", "Elif: oyun ✗, video ✗, e-kitap ✓.", "Doğru yanıt.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["bilgisayar", "kamera", "e_kitap"],
                    [["tik", "tik", "carpi"], ["carpi", "carpi", "tik"], ["tik", "carpi", "tik"]]),
  cizim="3 kişi × oyun/video/e-kitap.", beceri="tablodan yanıt")

# 6
Q("Öncüllü", "orta", "metin",
  "Zeynep is preparing a survey about Internet habits.\nI. How often do you go online?\nII. What do you usually do on the Internet?\nIII. What's your favourite colour?\nIV. How long do you spend online at weekends?\n**Which questions should she use?**",
  "I, II and IV",
  [("I and III", "III ilgisiz."), ("II and III", "III ilgisiz."), ("III and IV", "III ilgisiz.")],
  "Konuya uygun sorular.", "Renk ilgisiz.", "I, II, IV.", g=None, beceri="soru seçme")

# 7
Q("Anket kartı · yanıt", "orta", "resim",
  "Look at Ali's survey card.\n**Interviewer:** Do you shop online?\n**What does Ali answer?**",
  "No, I never shop online.",
  [("Yes, I always shop online.", "never."), ("Yes, about two hours a day.", "Süre değil; alışveriş yok."), ("I sometimes buy books online.", "never.")],
  "Karttan yanıt.", "Online shopping: never.", "Doğru yanıt.",
  g=lambda n: ilan(n, dict(bg="ap_sinif"), (0.15, 0.08, 0.7, 0.84),
                   "INTERNET HABITS SURVEY\nName: Ali\nHours online a day: 2\nFavourite activity: video calls\nOnline shopping: never"),
  cizim="Ali'nin anket kartı.", beceri="bilgiden yanıt")

# 8
Q("Grafikli · yanıt", "orta", "grafik",
  "The chart shows what Zeynep does online (e-book = reading, ball = games, phone = chatting).\n**Can:** What do you mostly do online, Zeynep?\n**Which is Zeynep's answer?**",
  "I mostly read e-books.",
  [("I mostly play games.", "25%."), ("I mostly chat with friends.", "15%."), ("I never read e-books.", "60%.")],
  "Grafikten yanıt.", "Okuma 60, oyun 25, sohbet 15.", "E-kitap.",
  g=lambda n: grafik_pasta(f"{n:02d}", [60, 25, 15], ["e_kitap", "top_oyuncak", "akilli_telefon"]),
  cizim="Zeynep'in çevrimiçi etkinlikleri.", beceri="grafikten yanıt")

# 9
Q("Dilbilgisi", "orta", "metin",
  "**Which sentence is correct?**",
  "I usually go online after school.",
  [("I go usually online after school.", "Zarf yeri yanlış."), ("Usually I online go after school.", "Sıra yanlış."), ("I online usually go after school.", "Sıra yanlış.")],
  "Sıklık zarfı fiilden önce.", "usually + go.", "Doğru cümle.", g=None, beceri="sıklık zarfı")

# 10
Q("Görselli · yanıt", "orta", "resim",
  "Defne calls Emre. Emre doesn't have any social media accounts.\n**Which answer fits Emre?**",
  "Not really. I think it wastes my time.",
  [("Yes, I post photos every day.", "Hesabı yok."), ("Yes, I have three accounts.", "Hesabı yok."), ("I always comment on my friends' posts.", "Hesabı yok.")],
  "Bilgiye uygun yanıt.", "Hesap yok.", "Kullanmıyor.",
  g=lambda n: arama(n, "defne", "emre", "ap_park", "ap_yatak_oda", "Emre, do you use social media?", BOS),
  cizim="Defne parkta, Emre odasında.", beceri="alışkanlık anlatma")

# 11
Q("Uzun şıklı · yanıt", "zor", "metin",
  "**Teacher:** Do you think you spend too much time online, Kerem?\n**Which answer gives an opinion AND a reason?**",
  "Yes, I think so, because I sometimes forget to do my homework.",
  [("Yes.", "Gerekçe yok."), ("I have a new laptop at home.", "Görüş yok."), ("My sister uses the Internet too.", "Soruya yanıt değil.")],
  "Görüş + gerekçe.", "because.", "Doğru yanıt.", g=None, beceri="görüş bildirme", uzun=True)

# 12
Q("Grafikli · karşılaştırma", "zor", "grafik",
  "The graph shows how many hours Elif and Can spend online every day.\n**Teacher:** Who spends more time online?\n**Which is Can's correct answer?**",
  "Elif does. She spends twice as much time online as me.",
  [("I do. I spend twice as much time as Elif.", "Can 2, Elif 4."), ("We spend the same time online.", "4 ve 2."), ("Elif does. She spends one hour more than me.", "İki saat fark.")],
  "Karşılaştırma.", "Elif 4, Can 2.", "Elif; iki katı.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [4, 2], ["elif_on_duz", "can_on_duz"], 5, 5, adlar=["Elif", "Can"]),
  cizim="Elif ve Can'ın çevrimiçi saatleri.", beceri="karşılaştırma")

# 13
Q("Sıralama", "orta", "metin",
  "I. About an hour. I play games with my cousin.\nII. Do you go online every day?\nIII. Yes, I do. Every evening.\nIV. How long do you stay online?\n**Which is the correct order of the conversation?**",
  "II – III – IV – I",
  [("IV – I – II – III", "Önce 'every day?' sorusu mantıklı."), ("II – IV – III – I", "Yanıtlar soruların hemen ardından."), ("III – II – I – IV", "Yanıt sorudan önce olmaz.")],
  "Soru-yanıt akışı.", "II→III, IV→I.", "II – III – IV – I.", g=None, beceri="akış")

# 14
Q("Görselli · sıklık", "kolay", "resim",
  "Listen to (read) Grandpa Hasan.\n**How often does he use the Internet?**",
  "Once a week",
  [("Every day", "Haftada bir."), ("Twice a day", "Haftada bir."), ("Never", "Kullanıyor.")],
  "Sıklık ifadesi.", "'only on Sundays'.", "Haftada bir.",
  g=lambda n: bilgisayarda(n, "dede", "ap_salon", "I don't use the Internet much. I only check my e-mails on Sundays, once a week."),
  cizim="Dede bilgisayar başında.", beceri="sıklık")

# 15
Q("Rutin · yanıt", "orta", "resim",
  "The pictures show Yusuf's online routine in the evening (book = homework, camera = watching videos, phone = chatting).\n1 (5 p.m.)  2 (6 p.m.)  3 (7 p.m.)\n**Friend:** What do you do online at 6 p.m.?\n**Which is Yusuf's answer?**",
  "I watch videos.",
  [("I do my homework.", "5'te."), ("I chat with my friends.", "7'de."), ("I go to bed.", "Rutinde yok.")],
  "Rutinden yanıt.", "1 ödev, 2 video, 3 sohbet.", "Video.",
  g=lambda n: adimlar(n, ["kitap_acik", "kamera", "akilli_telefon"], adlar=("1  5 p.m.", "2  6 p.m.", "3  7 p.m.")),
  cizim="Yusuf'un akşam rutini.", beceri="rutin anlatma")

# 16
Q("Görsel seçenek", "kolay", "resim",
  "Listen to (read) Ece.\n\"I use the Internet to learn how to cook. I watch recipes and cook soup for my family at the weekend.\"\n**Which picture shows Ece's online habit?**",
  "C",
  [("A", "Müzik."), ("B", "Spor."), ("D", "Hayvanlar.")],
  "Alışkanlığın konusu.", "Yemek tarifleri.", "Çorba (C).",
  g=lambda n: P4(n, [dict(bg="ap_sahne", nesneler=[("gitar", 0.5, 0.85, 0.45)]), dict(bg="ap_park", nesneler=[("futbol_topu", 0.5, 0.85, 0.25)]),
                     dict(bg="ap_mutfak", nesneler=[("corba_kase", 0.5, 0.75, 0.3)]), dict(bg="ap_orman", nesneler=[("aslan", 0.5, 0.85, 0.4)])]),
  cizim="4 panel: gitar, top, çorba, aslan.", beceri="alışkanlık")

# 17
Q("Uzun şıklı · en iyi yanıt", "orta", "metin",
  "**Interviewer:** Can you tell me about your Internet habits?\n**Which is the best answer?**",
  "I go online every evening for an hour. I mostly do research for my homework.",
  [("My computer is grey, and it is on my desk.", "Alışkanlık değil."), ("The Internet was invented many years ago.", "Kişisel değil."),
   ("My brother's name is Mert, and he is twelve.", "İlgisiz.")],
  "Sıklık + süre + etkinlik.", "Kişisel alışkanlık.", "Doğru yanıt.", g=None, beceri="alışkanlık anlatma", uzun=True)

# 18
Q("Mesaj · yanıt", "orta", "resim",
  "Read Ali and Elif's conversation.\n**Which line completes it?**",
  "After I finish my homework.",
  [("On my tablet.", "'When' sorusu."), ("Because I like it.", "'When' sorusu."), ("With my brother.", "'When' sorusu.")],
  "When → zaman.", "Soru: When…?", "Doğru yanıt.",
  g=lambda n: sohbet_genis(n, "ali", "elif", [("sol", "When do you usually go online?"), ("sag", "......"), ("sol", "That's a good habit!")]),
  cizim="Ali–Elif; ikinci satır boş.", beceri="zaman yanıtı")

# 19
Q("Hata düzeltme", "orta", "metin",
  "Kerem said: \"I am never go online before breakfast.\"\n**How should he correct it?**",
  "I never go online before breakfast.",
  [("I never going online before breakfast.", "Fiil hatalı."), ("I am never going online before breakfast always.", "Hatalı ve gereksiz."), ("Never I go online before breakfast.", "Sıra hatalı.")],
  "Geniş zaman + sıklık zarfı.", "am gereksiz.", "Doğru cümle.", g=None, beceri="dilbilgisi")

# 20
Q("Görselli · süre", "orta", "resim",
  "Can went online at 3 p.m. and stopped at 6 p.m. His mother calls him.\n**What does Can answer?**",
  "For three hours, Mum. Sorry!",
  [("For thirty minutes, Mum.", "3 saat."), ("At three o'clock, Mum.", "Süre sorusu."), ("Every day, Mum.", "Sıklık değil.")],
  "How long → süre.", "3–6 = 3 saat.", "Üç saat.",
  g=lambda n: arama(n, "anne", "can", "ap_mutfak", "ap_yatak_oda", "Can, how long were you online today?", BOS),
  cizim="Anne mutfakta, Can odasında.", beceri="süre")

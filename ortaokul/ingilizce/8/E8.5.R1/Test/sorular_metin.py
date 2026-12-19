# E8.5.R1 · 20 soru (internet alışkanlıkları metinlerinde ana fikir).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Blog · ana fikir", "kolay", "resim",
  "Read Elif's blog post.\n**What is the main idea of the post?**",
  "Elif uses the Internet mostly to learn new things.",
  [("Elif doesn't like the Internet at all.", "Olumlu."), ("Elif plays online games every night.", "Oyun yok."), ("Elif wants to buy a new tablet.", "Satın alma yok.")],
  "Ana fikir.", "Dil, tarif, bilim.", "Öğrenme.",
  g=lambda n: ilan(n, dict(bg="ap_yatak_oda", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.06, 0.06, 0.66, 0.88),
                   "ELIF'S BLOG\nFor me, the Internet is a big classroom. I learn Spanish with an app, I find new recipes, and I watch science videos. Every day I learn something new online!"),
  cizim="Elif'in blog yazısı.", beceri="ana fikir")

# 2
Q("Paragraf · ana fikir", "orta", "metin",
  "\"Many teenagers check their phones as soon as they wake up. They read messages, look at photos and watch short videos before breakfast. Some of them are late for school because of this habit.\"\n**What is the main idea?**",
  "Checking phones in the morning is a common habit that can cause problems.",
  [("Teenagers never eat breakfast.", "Ayrıntı/yanlış."), ("Short videos are very funny.", "Ayrıntı."), ("Schools start too early.", "Konu değil.")],
  "Ana fikir.", "Sabah telefon alışkanlığı.", "Doğru seçenek.", g=None, beceri="ana fikir")

# 3
Q("Forum · ana fikir", "orta", "resim",
  "Read Ali's forum post and the reply.\n**What is Ali's post mainly about?**",
  "He wants to spend less time playing online games.",
  [("He wants to buy a new game.", "Azaltmak istiyor."), ("He is looking for a new friend.", "Konu değil."), ("He won an online game competition.", "Yok.")],
  "Gönderinin ana fikri.", "'I want to play less'.", "Azaltmak.",
  g=lambda n: sohbet_genis(n, "ali", "defne", [("sol", "I play online games for five hours every day. My marks are getting worse. How can I play less?"), ("sag", "Try a timer! Play only one hour after your homework.")]),
  cizim="Ali'nin forum gönderisi ve yanıt.", beceri="ana fikir")

# 4
Q("Grafikli · ana fikir", "orta", "grafik",
  "Read the text and look at the graph (hours online a day).\n\"Ten years ago, teenagers in our town spent about one hour online every day. Today they spend almost five hours. The time is getting longer every year.\"\n**What is the main idea?**",
  "Teenagers spend more and more time online.",
  [("Teenagers spend less time online today.", "Artıyor."), ("Teenagers spent five hours online ten years ago.", "1 saat."), ("The town has no Internet.", "Yanlış.")],
  "Metin + grafik ana fikir.", "1 → 5 saat.", "Artış.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [1, 2, 3, 5], ["bilgisayar"] * 4, 6, 6, adlar=["2015", "2018", "2021", "2025"]),
  cizim="Yıllara göre günlük saat.", beceri="ana fikir")

# 5
Q("Başlık", "orta", "metin",
  "\"Before you post a photo, think twice. Once something is online, it can stay there forever. Future schools or employers might see it. So, be careful about what you share.\"\n**Which is the best title?**",
  "Think Before You Post",
  [("How to Take Great Selfies", "Konu değil."), ("The History of Photography", "Konu değil."), ("My Favourite Employer", "İlgisiz.")],
  "Başlık = ana fikir.", "Paylaşmadan düşün.", "Doğru başlık.", g=None, beceri="başlık")

# 6
Q("Öncüllü", "zor", "metin",
  "Main idea: \"The Internet helps students with their schoolwork.\"\nI. Students can find information for projects quickly.\nII. There are free online lessons for every subject.\nIII. Some people play games all night.\n**Which sentences SUPPORT the main idea?**",
  "I and II",
  [("I only", "II de destekliyor."), ("II and III", "III desteklemiyor."), ("I, II and III", "III desteklemiyor.")],
  "Destekleyici cümleler.", "III konu dışı.", "I ve II.", g=None, beceri="destekleyici ayrıntı")

# 7
Q("Makale · ana fikir", "orta", "resim",
  "Read the magazine article.\n**What is the article mainly about?**",
  "Taking a break from screens is good for people.",
  [("Screens are necessary all day long.", "Tersini söylüyor."), ("Phones are getting cheaper.", "Fiyat yok."), ("Walking is dangerous at weekends.", "Yanlış.")],
  "Makalenin ana fikri.", "Dijital detoks faydalı.", "Ara vermek iyi.",
  g=lambda n: ilan(n, dict(bg="ap_park"), (0.06, 0.06, 0.66, 0.88),
                   "DIGITAL DETOX\nMore families are turning off their screens at weekends. They walk, read and talk instead. They say they feel happier and sleep better."),
  cizim="Dijital detoks makalesi.", beceri="ana fikir")

# 8
Q("Ekran · ana fikir", "orta", "resim",
  "Read Can's post on the screen.\n**What is the main idea of Can's post?**",
  "A week without the Internet was difficult at first, but then it was enjoyable.",
  [("Can never wants to use the Internet again.", "Abartılı."), ("Can's computer was broken for a week.", "Kendi isteğiyle."), ("Can read only one book.", "Ayrıntı yanlış.")],
  "Ana fikir.", "Önce zor, sonra keyifli.", "Doğru seçenek.",
  g=lambda n: bilgisayarda(n, "can", "ap_yatak_oda", "MY WEEK WITHOUT THE INTERNET: The first two days were hard. But then I read three books and played football every day. It was fun!"),
  cizim="Can'ın gönderisi.", beceri="ana fikir", uzun=True)

# 9
Q("Amaç", "orta", "metin",
  "\"Do you want to protect your eyes? Follow the 20-20-20 rule: every 20 minutes, look at something 20 feet away for 20 seconds.\"\n**What is the writer's main purpose?**",
  "To give advice about eye health",
  [("To sell glasses", "Satış yok."), ("To tell a funny story", "Hikâye yok."), ("To describe a football match", "İlgisiz.")],
  "Yazarın amacı.", "Göz sağlığı önerisi.", "Öneri vermek.", g=None, beceri="amaç")

# 10
Q("Tablo · ana fikir", "zor", "tablo",
  "Read the text and look at the table (computer = games, book = homework, camera = videos). Rows from top: Can, Elif, Emre.\n\"Can, Elif and Emre are best friends, but they use the Internet in different ways. Can loves games, Elif mostly does homework, and Emre watches videos.\"\n**What is the main idea of the text?**",
  "The three friends have different Internet habits.",
  [("The three friends all love online games.", "Farklı."), ("Elif never does her homework.", "Ödev yapıyor."), ("Emre doesn't use the Internet.", "Video izliyor.")],
  "Ana fikir.", "Farklı alışkanlıklar.", "Doğru seçenek.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["bilgisayar", "kitap_acik", "kamera"],
                    [["tik", "carpi", "carpi"], ["carpi", "tik", "carpi"], ["carpi", "carpi", "tik"]]),
  cizim="3 kişi × oyun/ödev/video.", beceri="ana fikir")

# 11
Q("Özet · uzun şıklı", "zor", "metin",
  "\"My grandmother started using the Internet last year. At first, she was afraid of making mistakes. Now she makes video calls with her grandchildren, reads the news and even shops online. She says the Internet has made her life more interesting.\"\n**Which sentence summarises the text best?**",
  "The writer's grandmother learned to use the Internet, and now it makes her life more interesting.",
  [("The writer's grandmother is afraid of computers and never uses them.", "Artık kullanıyor."), ("The writer's grandmother only uses the Internet to shop.", "Birçok amaçla."),
   ("The writer bought a new computer for his grandmother last year.", "Bilgi yok.")],
  "Özet.", "Öğrendi, hayatı ilginçleşti.", "Doğru özet.", g=None, beceri="özetleme", uzun=True)

# 12
Q("Grafikli · ana bulgu", "orta", "grafik",
  "Read the report and look at the chart (phone, computer, e-reader).\n\"Our school asked 200 students how they go online. More than half of them use phones. Computers are second, and only a few use e-readers.\"\n**What is the main finding?**",
  "Phones are the most common way students go online.",
  [("Most students use e-readers.", "10%."), ("Students don't use computers.", "30%."), ("Nobody uses phones.", "60%.")],
  "Ana bulgu.", "Telefon 60.", "Telefon.",
  g=lambda n: grafik_pasta(f"{n:02d}", [60, 30, 10], ["akilli_telefon", "bilgisayar", "e_kitap"]),
  cizim="Cihaz kullanımı pasta.", beceri="ana bulgu")

# 13
Q("Ana fikir cümlesi", "orta", "metin",
  "(I) Online shopping has many advantages. (II) You can shop at any time of the day. (III) You don't have to wait in long lines. (IV) Products often arrive at your door in a day or two.\n**Which sentence gives the MAIN IDEA?**",
  "I",
  [("II", "Destekleyici."), ("III", "Destekleyici."), ("IV", "Destekleyici.")],
  "Konu cümlesi.", "Diğerleri avantaj örnekleri.", "I.", g=None, beceri="konu cümlesi")

# 14
Q("E-posta · ana fikir", "orta", "resim",
  "Read the messages between Grandpa and Defne.\n**What is Grandpa's message mainly about?**",
  "He is happy that he can now see his grandchildren on video calls.",
  [("He wants Defne to visit him tomorrow.", "Ziyaret isteği yok."), ("His computer is broken.", "Çalışıyor."), ("He is learning to drive.", "Yok.")],
  "Ana fikir.", "Görüntülü arama mutluluğu.", "Doğru seçenek.",
  g=lambda n: sohbet_genis(n, "dede", "defne", [("sol", "Defne, thank you for teaching me video calls! Now I can see all of you every evening. I'm so happy!"), ("sag", "You're welcome, Grandpa! See you tonight on the screen!")]),
  cizim="Dede–Defne mesajı.", beceri="ana fikir")

# 15
Q("Görselli · ana fikir", "orta", "resim",
  "Read Yusuf's text. The pictures show his day.\n\"In the morning, I read the news on my phone. In the afternoon, I do research for my homework on the computer. In the evening, I read e-books before bed.\"\n**What is the main idea?**",
  "Yusuf uses the Internet for different things at different times of the day.",
  [("Yusuf uses the Internet only in the morning.", "Gün boyu."), ("Yusuf never does his homework.", "Ödev yapıyor."), ("Yusuf doesn't like e-books.", "Okuyor.")],
  "Ana fikir.", "Sabah, öğleden sonra, akşam.", "Doğru seçenek.",
  g=lambda n: adimlar(n, ["akilli_telefon", "bilgisayar", "e_kitap"], adlar=("morning", "afternoon", "evening")),
  cizim="Yusuf'un günü: telefon, bilgisayar, e-kitap.", beceri="ana fikir")

# 16
Q("Görsel seçenek · konu", "kolay", "resim",
  "\"My favourite online activity is watching nature documentaries. I love learning about wild animals like lions, tigers and elephants.\"\n**Which picture shows the main topic of the text?**",
  "C",
  [("A", "Müzik."), ("B", "Yemek."), ("D", "Spor.")],
  "Ana konu.", "Vahşi hayvanlar.", "Aslan (C).",
  g=lambda n: P4(n, [dict(bg="ap_sahne", nesneler=[("gitar", 0.5, 0.85, 0.45)]), dict(bg="ap_mutfak", nesneler=[("pizza", 0.5, 0.75, 0.3)]),
                     dict(bg="ap_orman", nesneler=[("aslan", 0.5, 0.85, 0.4)]), dict(bg="ap_park", nesneler=[("futbol_topu", 0.5, 0.85, 0.25)])]),
  cizim="4 panel: gitar, pizza, aslan, top.", beceri="konu")

# 17
Q("Konu dışı cümle", "zor", "metin",
  "(I) Cyberbullying is a big problem for young people. (II) Some students send unkind messages to others online. (III) This can make people feel sad and lonely. (IV) My brother's favourite colour is blue.\n**Which sentence does NOT fit the main idea?**",
  "IV",
  [("I", "Ana fikir."), ("II", "Destekliyor."), ("III", "Destekliyor.")],
  "Konu bütünlüğü.", "Renk ilgisiz.", "IV.", g=None, beceri="konu bütünlüğü")

# 18
Q("Duyuru · ana fikir", "orta", "resim",
  "Read the school notice.\n**What is the main idea of the notice?**",
  "Students can't use their phones in lessons from Monday.",
  [("The school is closed on Monday.", "Kapalı değil."), ("Students must buy new phones.", "Yok."), ("There is a football match on Monday.", "Yok.")],
  "Duyurunun ana fikri.", "Derste telefon yasağı.", "Doğru seçenek.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce"), (0.1, 0.08, 0.8, 0.84),
                   "NOTICE\nFrom Monday, phones are not allowed in lessons. Please keep them in your bags. You can use them at break time.\nThe Head Teacher"),
  cizim="Okul duyurusu.", beceri="ana fikir")

# 19
Q("Görüş metni · uzun şıklı", "zor", "metin",
  "\"Some people think children should not use the Internet. I don't agree. The Internet has a lot of useful information. Children only need rules and help from their parents to use it safely.\"\n**What is the writer's main idea?**",
  "Children can use the Internet safely with rules and help from parents.",
  [("Children should never use the Internet because it is dangerous.", "Karşı çıkıyor."), ("Parents should not make any rules about the Internet.", "Kural istiyor."),
   ("The Internet doesn't have any useful information for children.", "Yararlı diyor.")],
  "Yazarın görüşü.", "Kurallarla güvenli.", "Doğru seçenek.", g=None, beceri="ana fikir", uzun=True)

# 20
Q("Ekran · ana fikir", "orta", "resim",
  "Read Zeynep's post.\n**What is the main idea of Zeynep's post?**",
  "Online friends can be nice, but real-life friends are more important to her.",
  [("Zeynep has no friends at school.", "Okul arkadaşları var."), ("Zeynep only has online friends.", "İkisi de var."), ("Zeynep doesn't use the Internet.", "Kullanıyor.")],
  "Ana fikir.", "Gerçek arkadaşlar daha önemli.", "Doğru seçenek.",
  g=lambda n: bilgisayarda(n, "zeynep", "ap_kutuphane", "I have some nice online friends from other countries. But my school friends are more important to me. We laugh together and help each other every day."),
  cizim="Zeynep'in gönderisi.", beceri="ana fikir")

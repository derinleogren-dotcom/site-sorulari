# E8.5.L1 · 20 soru (internet konulu sözlü metinlerin ana fikrini anlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Görselli · konu", "kolay", "resim",
  "Listen to (read) Elif in the picture.\n**What is Elif mainly talking about?**",
  "How she uses the Internet for her schoolwork",
  [("Her favourite computer games", "Oyun yok."), ("Why she doesn't like computers", "Olumlu anlatıyor."), ("How to buy a new computer", "Satın alma yok.")],
  "Ana fikir.", "Ödev, araştırma, makale.", "Okul için internet.",
  g=lambda n: bilgisayarda(n, "elif", "ap_yatak_oda", "I use the Internet every day for my homework. I search for information, read articles and watch science videos for my projects."),
  cizim="Elif masada bilgisayar başında; üstte konuşma.", beceri="ana fikir")

# 2
Q("Görsel seçenek · konu", "orta", "resim",
  "Listen to (read) Mrs. Aydın.\n\"I don't go to the shops very often anymore. I choose clothes and shoes on websites, pay online, and they arrive at my door in two days.\"\n**Which picture shows the topic of her talk?**",
  "A",
  [("B", "Spor yok."), ("C", "Okuma yok."), ("D", "Müzik yok.")],
  "Konu = online alışveriş.", "Kıyafet, ödeme, teslimat.", "Alışveriş (A).",
  g=lambda n: P4(n, [dict(bg="ap_salon", nesneler=[("sepet", 0.5, 0.75, 0.35)]), dict(bg="ap_salon", nesneler=[("futbol_topu", 0.5, 0.75, 0.3)]),
                     dict(bg="ap_salon", nesneler=[("kitap_acik", 0.5, 0.75, 0.3)]), dict(bg="ap_salon", nesneler=[("gitar", 0.5, 0.8, 0.45)])]),
  cizim="4 panel: sepet, top, kitap, gitar.", beceri="konu belirleme")

# 3
Q("Ana fikir", "orta", "metin",
  "Listen to (read) the school counsellor.\n\"Some students write unkind comments under their classmates' photos online. They think it's a joke, but it can really hurt people. Before you post something, ask yourself: 'Would I say this to their face?'\"\n**What is the main message?**",
  "We should be kind to others on the Internet.",
  [("We should post more photos online.", "Tersi değil; konu nezaket."), ("Jokes are always good for friendships.", "Şaka incitebilir."), ("Students should not have phones.", "Telefon yasağı yok.")],
  "Ana mesaj.", "Kırıcı yorumlar.", "Nazik olmak.", g=None, beceri="ana mesaj")

# 4
Q("Görselli · ana fikir", "orta", "resim",
  "Listen to (read) Defne and Ali on the phone.\n**What is the conversation mainly about?**",
  "Ali spends too much time on online games.",
  [("Ali wants to buy a new phone.", "Bahsedilmiyor."), ("Defne can't find her homework.", "Ödev Ali'nin."), ("They are planning a trip to the park.", "Plan yok.")],
  "Konuşmanın konusu.", "Gece yarısına kadar oyun.", "Aşırı oyun.",
  g=lambda n: arama(n, "defne", "ali", "ap_salon", "ap_yatak_oda", "Ali, you didn't do your homework again! Were you playing games all night?", "Yes… I played until midnight. I know it's too much."),
  cizim="Defne salonda, Ali odasında.", beceri="ana fikir")

# 5
Q("Grafikli · konu", "orta", "grafik",
  "Listen to (read) the radio report and look at the graph.\n\"We asked teenagers what they do online. Most of them spend their time on videos. Games and chatting come next, and only a few use the Internet for reading news.\"\n**What is the report mainly about?**",
  "What teenagers do on the Internet",
  [("How to make videos for the Internet", "Video çekmek anlatılmıyor."), ("Why news is boring for adults", "Yetişkin yok."), ("How many teenagers have a computer", "Sahiplik sorulmadı.")],
  "Ana konu.", "Videolar, oyun, sohbet, haber.", "Gençlerin internet etkinlikleri.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [45, 25, 20, 10], ["kamera", "top_oyuncak", "akilli_telefon", "kitap_acik"], 50, 5, adlar=["videos", "games", "chat", "news"]),
  cizim="Gençler internette ne yapıyor (%).", beceri="konu")

# 6
Q("Öncüllü", "zor", "metin",
  "Listen to (read) the IT teacher.\n\"Never share your password, even with your best friend. Don't write your home address or phone number on websites. And if a stranger sends you a message, tell an adult.\"\nI. keeping passwords secret\nII. protecting personal information\nIII. buying cheap games online\n**Which topics does the teacher talk about?**",
  "I and II",
  [("I only", "II de var."), ("II and III", "III yok."), ("I, II and III", "III yok.")],
  "Konuları belirleme.", "Şifre, adres/telefon, yabancılar.", "I ve II.", g=None, beceri="konu tarama")

# 7
Q("Görselli · ana fikir", "orta", "resim",
  "Listen to (read) Kerem.\n**What is Kerem mainly talking about?**",
  "His family's rules about using the Internet",
  [("His favourite website", "Kurallar anlatılıyor."), ("A computer game he made", "Yok."), ("His father's new job", "Yok.")],
  "Ana fikir.", "Saat sınırı, yemekte telefon yok.", "Aile kuralları.",
  g=lambda n: bilgisayarda(n, "kerem", "ap_salon", "At home we have rules: I can use the computer for one hour on school days, and nobody uses phones at dinner."),
  cizim="Kerem salonda bilgisayar başında.", beceri="ana fikir")

# 8
Q("Mesaj · ana fikir", "orta", "resim",
  "Listen to (read) Zeynep and her grandmother.\n**What is the conversation mainly about?**",
  "Zeynep is teaching her grandmother how to make video calls.",
  [("Grandma is buying a new camera.", "Kamera alımı yok."), ("Zeynep is visiting her grandmother.", "Ziyaret değil."), ("Grandma doesn't like the Internet.", "Öğrenmek istiyor.")],
  "Konuşmanın konusu.", "Yeşil düğme, kamera.", "Görüntülü arama öğretmek.",
  g=lambda n: sohbet_genis(n, "zeynep", "nine", [("sol", "Grandma, press the green camera button to start the video call."), ("sag", "Like this? Oh, I can see you now!"), ("sol", "Yes! Now we can talk and see each other every day.")]),
  cizim="Zeynep–nine mesajı.", beceri="ana fikir")

# 9
Q("Tutum", "orta", "metin",
  "Listen to (read) Mr. Kaya.\n\"The Internet is amazing. I can learn new languages, talk to friends in other countries and find any information in seconds. I can't imagine my life without it.\"\n**How does Mr. Kaya feel about the Internet?**",
  "He thinks it is very useful.",
  [("He thinks it is dangerous.", "Olumsuz yok."), ("He doesn't use it at all.", "Her gün kullanıyor."), ("He thinks it is boring.", "Amazing diyor.")],
  "Konuşmacının tutumu.", "amazing, can't imagine.", "Olumlu.", g=None, beceri="tutum")

# 10
Q("Görselli · mesaj", "orta", "resim",
  "Listen to (read) Grandpa Hasan.\n**What is the main message of his words?**",
  "It is never too late to learn something new.",
  [("Old people can't use computers.", "Tersini söylüyor."), ("Computers are too expensive.", "Fiyat yok."), ("Young people should not help their grandparents.", "Torunu yardım etti.")],
  "Ana mesaj.", "70 yaşında öğrendi.", "Öğrenmenin yaşı yok.",
  g=lambda n: bilgisayarda(n, "dede", "ap_salon", "I'm 70, and last year my grandson taught me to use the Internet. Now I read the news and send e-mails every day!"),
  cizim="Dede bilgisayar başında.", beceri="ana mesaj")

# 11
Q("İlan · amaç", "orta", "resim",
  "Listen to (read) the radio announcement. The poster shows the same information.\n**What is the purpose of the announcement?**",
  "To invite people to an event about safe Internet use",
  [("To sell new computers", "Satış yok."), ("To close the city library", "Kapanış yok."), ("To find a new IT teacher", "İş ilanı değil.")],
  "Duyurunun amacı.", "Güvenli internet günü, ücretsiz.", "Davet.",
  g=lambda n: ilan(n, dict(bg="ap_kutuphane", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.06, 0.08, 0.66, 0.84),
                   "SAFER INTERNET DAY\nSaturday, 10 a.m.\nCity Library\nLearn how to stay safe online!\nFree for students and parents"),
  cizim="Güvenli internet günü afişi.", beceri="amaç")

# 12
Q("Tablo · görüş", "zor", "tablo",
  "Three friends talked about what they use the Internet for. The table shows their answers (computer = games, book = homework, camera = videos). Rows from top: Can, Elif, Emre.\nListen to (read) one of them: \"I never play games online. I use the Internet for my homework and to watch videos.\"\n**Who is speaking?**",
  "Elif",
  [("Can", "Can oyun oynuyor."), ("Emre", "Emre ödev için kullanmıyor."), ("Nobody", "Elif'in satırı uyuyor.")],
  "Tablo-konuşma eşleme.", "Elif: oyun ✗, ödev ✓, video ✓.", "Elif.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["bilgisayar", "kitap_acik", "kamera"],
                    [["tik", "tik", "carpi"], ["carpi", "tik", "tik"], ["tik", "carpi", "tik"]]),
  cizim="3 kişi × oyun/ödev/video.", beceri="eşleme")

# 13
Q("Başlık", "orta", "metin",
  "Listen to (read) the podcast.\n\"Do you feel tired in the morning? Maybe you use your phone in bed. Experts say the light from screens makes it hard to sleep. Put your phone in another room at night!\"\n**Which is the best title for the podcast?**",
  "Screens and Sleep",
  [("The Best Phones of the Year", "Tanıtım yok."), ("How to Take Good Photos", "Fotoğraf yok."), ("Breakfast Ideas for Teens", "Kahvaltı yok.")],
  "Başlık = ana fikir.", "Ekran ışığı → uyku.", "Doğru başlık.", g=None, beceri="başlık")

# 14
Q("Görselli · konu", "kolay", "resim",
  "Listen to (read) Defne.\n\"I love reading, but books are heavy in my bag. So now I download stories and read them on my tablet. I have more than a hundred stories on it!\"\n**Which picture shows the topic of her talk?**",
  "IV",
  [("I", "Bilgisayar ana konu değil."), ("II", "Kamera yok."), ("III", "Telefonla arama yok.")],
  "Konu nesnesi.", "İndirilen hikâyeler → e-kitap.", "E-kitap (IV).",
  g=lambda n: adimlar(n, ["bilgisayar", "kamera", "akilli_telefon", "e_kitap"], adlar=("I", "II", "III", "IV")),
  cizim="I bilgisayar, II kamera, III telefon, IV e-kitap.", beceri="konu")

# 15
Q("Grafikli · ana fikir", "orta", "grafik",
  "Listen to (read) the student podcast and look at the chart.\n\"We asked our classmates: 'Why do you use the Internet?' Half of them said 'for homework'. The others use it to chat with friends or to play games.\"\n**What is the main finding of the survey?**",
  "Homework is the most common reason for using the Internet.",
  [("Most students use the Internet to play games.", "Oyun 20%."), ("Nobody chats with friends online.", "Sohbet 30%."), ("Students don't use the Internet.", "Hepsi kullanıyor.")],
  "Ana bulgu.", "Ödev 50, sohbet 30, oyun 20.", "Ödev.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["kitap_acik", "akilli_telefon", "top_oyuncak"]),
  cizim="İnternet kullanım nedenleri pasta.", beceri="ana bulgu")

# 16
Q("Görselli · konu", "orta", "resim",
  "Listen to (read) Can and Zeynep on the phone.\n**What are they mainly talking about?**",
  "An online English course that Can is taking",
  [("A trip to England in the summer", "Seyahat yok."), ("Zeynep's broken computer", "Arıza yok."), ("A film they watched at the cinema", "Sinema yok.")],
  "Konuşmanın konusu.", "Online kurs, öğretmen Londra'da.", "Online kurs.",
  g=lambda n: arama(n, "zeynep", "can", "ap_park", "ap_yatak_oda", "Can, what are you doing on the computer every evening?", "I'm taking an online English course. My teacher lives in London!"),
  cizim="Zeynep parkta, Can odasında.", beceri="konu")

# 17
Q("Özet · uzun şıklı", "zor", "metin",
  "Listen to (read) the teacher.\n\"Not everything on the Internet is true. Before you believe a piece of news, check who wrote it and look for the same information on other websites. Don't share news if you aren't sure it's true.\"\n**Which sentence summarises the talk best?**",
  "We should check information online before we believe or share it.",
  [("We should share every piece of news with our friends quickly.", "Tersini söylüyor."), ("We should never use the Internet to read the news.", "Kullanmayın demiyor."),
   ("We should only believe news written by our teachers.", "Böyle bir şey yok.")],
  "Özet.", "Kontrol et, emin değilsen paylaşma.", "Doğru özet.", g=None, beceri="özetleme", uzun=True)

# 18
Q("Görsel seçenek · konu", "orta", "resim",
  "Listen to (read) Emre.\n\"My favourite website is about wild animals. I watch videos of lions, elephants and giraffes, and I learn where they live and what they eat.\"\n**Which picture shows the topic of Emre's favourite website?**",
  "A",
  [("B", "Spor değil."), ("C", "Yemek değil."), ("D", "Müzik değil.")],
  "Konu belirleme.", "Vahşi hayvanlar.", "Aslan (A).",
  g=lambda n: P4(n, [dict(bg="ap_orman", nesneler=[("aslan", 0.5, 0.85, 0.4)]), dict(bg="ap_park", nesneler=[("futbol_topu", 0.5, 0.85, 0.25)]),
                     dict(bg="ap_mutfak", nesneler=[("pizza", 0.5, 0.75, 0.3)]), dict(bg="ap_sahne", nesneler=[("gitar", 0.5, 0.85, 0.45)])]),
  cizim="4 panel: aslan, top, pizza, gitar.", beceri="konu")

# 19
Q("Amaç", "orta", "metin",
  "Listen to (read) the announcement.\n\"Attention, please! Some students received e-mails asking for their school passwords. These e-mails are not from our school. Please don't answer them, and tell your teacher.\"\n**What is the speaker's purpose?**",
  "To warn students about dangerous e-mails",
  [("To give students new passwords", "Şifre verilmiyor."), ("To invite students to a party", "Davet yok."), ("To thank students for their e-mails", "Teşekkür yok.")],
  "Konuşmacının amacı.", "Sahte e-postalar.", "Uyarmak.", g=None, beceri="amaç")

# 20
Q("Görselli · ana fikir", "orta", "resim",
  "Listen to (read) Ece.\n**What is Ece mainly talking about?**",
  "The problems that too much screen time causes",
  [("Her new glasses", "Gözlük alma yok."), ("A fun computer game", "Oyun övülmüyor."), ("Her favourite TV programme", "TV yok.")],
  "Ana fikir.", "Baş ağrısı, göz yorgunluğu, kötü uyku.", "Aşırı ekran sorunları.",
  g=lambda n: bilgisayarda(n, "ece", "ap_kutuphane", "After six hours in front of the screen, I get headaches, my eyes hurt and I can't sleep well. I need to take more breaks!"),
  cizim="Ece kütüphanede bilgisayar başında.", beceri="ana fikir")

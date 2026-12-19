# E8.5.L1 · 2. aşama
from kart8 import *
from faz2 import sec, govde

def konus(GD, n, bg, kisi, metin, nesneler, h=0.24):
    return sahne(GD, n, bg=bg, W=1100, H=800, kisiler=[(kisi, "on_duz", 0.2, 0.99, 0.5)], nesneler=nesneler,
                 balonlar=[(0.02, 0.02, 0.96, h, 0.22, h + 0.16, metin)])

T = {
 1: dict(kok="For a school podcast called 'My Online Day', students talk about how they use the Internet. Elif records her part at home.\n\n**What is Elif mainly talking about in the picture?**",
        g=lambda GD, n: konus(GD, n, "ap_salon", "elif", "Elif: I use the Internet every day for my homework. I search for information, read articles and watch science videos for my projects.", [("bilgisayar", 0.55, 0.97, 0.24), ("kitap_yigini", 0.78, 0.97, 0.16)]),
        cizim="Salonda Elif, yanında bilgisayar ve kitaplar; büyük balonda ödev için internet kullanımı.", uyaran="resim"),
 2: dict(kok="On a radio programme about modern life, Mrs. Aydın describes a change in her habits:\n\"I don't go to the shops very often anymore. I choose clothes and shoes on websites, pay online, and they arrive at my door in two days.\"\n\n**Which of pictures A–D shows the topic of her talk?**"),
 3: dict(kok="The school counsellor visits class 8/B after a problem on a class group page:\n\"Some students write unkind comments under their classmates' photos online. They think it's a joke, but it can really hurt people. Before you post something, ask yourself: 'Would I say this to their face?'\"\n\n**What is the main message of the counsellor's talk?**"),
 4: dict(kok="It is late in the evening. Defne phones Ali because he didn't do his homework again, and they talk about it in the pictures.\n\n**What is the phone conversation mainly about?**"),
 5: dict(kok="A radio reporter shares the results of a survey with the graph on the station's website:\n\"We asked teenagers what they do online. Most of them spend their time on videos. Games and chatting come next, and only a few use the Internet for reading news.\"\n\n**What is the report mainly about?**",
        g=lambda GD, n: cubuk(GD, n, "What do teenagers do online? (%)", ["videos", "games", "chatting", "news"], [45, 25, 20, 10], 50, 10, y_adi="Teenagers (%)", ikonlar=["i:kamera", "i:futbol_topu", "i:akilli_telefon", "i:kitap_acik"], renk="mavi"),
        cizim="Başlıklı yüzde grafiği: video 45, oyun 25, sohbet 20, haber 10.", uyaran="grafik"),
 6: dict(kok="During an IT lesson, the teacher gives the class some advice:\n\"Never share your password, even with your best friend. Don't write your home address or phone number on websites. And if a stranger sends you a message, tell an adult.\"\nI. keeping passwords secret\nII. protecting personal information\nIII. buying cheap games online\n\n**Which topics does the teacher talk about?**"),
 7: dict(kok="For a class video about families and technology, Kerem talks in his living room next to the family computer.\n\n**What is the main topic of Kerem's talk?**",
        g=lambda GD, n: konus(GD, n, "ap_salon", "kerem", "Kerem: At home we have rules. I can use the computer for one hour on school days, and nobody uses phones at dinner.", [("bilgisayar", 0.55, 0.97, 0.24), ("saat_duvar", 0.8, 0.42, 0.12)]),
        cizim="Salonda Kerem, bilgisayar ve duvar saati; büyük balonda ev kuralları.", uyaran="resim"),
 8: dict(kok="Zeynep's grandmother has a new smartphone, and they send messages to each other. The chat is on Zeynep's phone.\n\n**What is the chat between Zeynep and her grandmother mainly about?**",
        g=lambda GD, n: telefon(GD, n, "Grandma", [("sag", "Grandma, press the green camera button to start the video call.", "11:20"), ("sol", "Like this? Oh, I can see you now!", "11:22"), ("sag", "Yes! Now we can talk and see each other every day.", "11:22")], avatar_ad="nine", gen=0.94, W=850),
        cizim="Zeynep'in telefonunda Grandma sohbeti: yeşil kamera düğmesi, görüntülü arama.", uyaran="ekran"),
 9: dict(kok="In a TV interview about technology, Mr. Kaya, a 45-year-old engineer, answers a question:\n\"The Internet is amazing. I can learn new languages, talk to friends in other countries and find any information in seconds. I can't imagine my life without it.\"\n\n**How does Mr. Kaya feel about the Internet?**"),
 10: dict(kok="A local newspaper makes a video about older people who use technology. Grandpa Hasan speaks in front of his computer.\n\n**What is the main message of Grandpa Hasan's words?**",
         g=lambda GD, n: konus(GD, n, "ap_salon", "dede", "Grandpa Hasan: I'm 70, and last year my grandson taught me to use the Internet. Now I read the news and send e-mails every day!", [("bilgisayar", 0.55, 0.97, 0.24)]),
         cizim="Salonda dede bilgisayar başında; balonda 70 yaşında interneti öğrendiği.", uyaran="resim"),
 11: dict(kok="The city radio makes an announcement, and the same information is on a poster at the library door.\n\n**What is the purpose of the announcement on the poster?**",
          g=lambda GD, n: afis(GD, n, "SAFER INTERNET DAY", [(None, "Saturday, 10 a.m. · City Library"), (None, "Learn how to stay safe online!"), (None, "Free for students and parents")], renk="mavi", ikonlar=["bilgisayar"], alt="Everyone is welcome!", kenar="pano", W=1100, H=720),
          cizim="Kütüphane kapısında 'Safer Internet Day' afişi: cumartesi 10.00, ücretsiz.", uyaran="belge"),
 12: dict(kok="Three friends answered a survey about what they use the Internet for, and the results are in the table. Later, one of them talks on a radio programme:\n\"I never play games online. I use the Internet for my homework and to watch videos.\"\n\n**Who is speaking on the radio, according to the table?**",
          g=lambda GD, n: tablo(GD, n, "Our survey · What do you use the Internet for?", ["", "online games", "homework", "videos"], [["Can", "OK", "OK", "X"], ["Elif", "X", "OK", "OK"], ["Emre", "OK", "X", "OK"]], avatarlar=["can", "elif", "emre"], renk="mor"),
          cizim="Adlı anket tablosu: Can oyun+ödev; Elif ödev+video; Emre oyun+video.", uyaran="tablo"),
 13: dict(kok="A health podcast for teenagers starts with a question:\n\"Do you feel tired in the morning? Maybe you use your phone in bed. Experts say the light from screens makes it hard to sleep. Put your phone in another room at night!\"\n\n**Which is the best title for the podcast?**"),
 14: dict(kok="At the school book club, Defne explains her new reading habit:\n\"I love reading, but books are heavy in my bag. So now I download stories and read them on my tablet. I have more than a hundred stories on it!\"\n\n**Which of pictures I–IV shows the topic of her talk?**"),
 15: dict(kok="Two students present their class survey on the school podcast, and the chart shows the results:\n\"We asked our classmates: 'Why do you use the Internet?' Half of them said 'for homework'. The others use it to chat with friends or to play games.\"\n\n**What is the main finding of the survey?**",
          g=lambda GD, n: pasta(GD, n, "Why do you use the Internet?", ["homework", "chatting", "games"], [50, 30, 20]),
          cizim="Başlıklı pasta grafiği: ödev %50, sohbet %30, oyun %20.", uyaran="grafik"),
 16: dict(kok="While Zeynep is walking in the park, she calls Can, who is at his desk at home. They talk about his evenings.\n\n**What are Zeynep and Can mainly talking about?**"),
 17: dict(kok="After a fake news story spreads in the school, the English teacher talks to the class:\n\"Not everything on the Internet is true. Before you believe a piece of news, check who wrote it and look for the same information on other websites. Don't share news if you aren't sure it's true.\"\n\n**Which sentence summarises the teacher's talk best?**"),
 18: dict(kok="For his class blog, Emre makes a short video and describes the website he visits most:\n\"My favourite website is about wild animals. I watch videos of lions, elephants and giraffes, and I learn where they live and what they eat.\"\n\n**Which of pictures A–D shows the topic of Emre's favourite website?**"),
 19: dict(kok="One morning, the school principal makes an announcement through the speakers:\n\"Attention, please! Some students received e-mails asking for their school passwords. These e-mails are not from our school. Please don't answer them, and tell your teacher.\"\n\n**What is the principal's purpose?**"),
 20: dict(kok="Ece spends the whole afternoon in the classroom computer lab. At the end of the day, she talks to her friend Yusuf.\n\n**Which topic does Ece mainly talk about to Yusuf?**",
          g=lambda GD, n: sahne(GD, n, bg="ap_sinif", W=1100, H=800, kisiler=[("ece", "on_duz", 0.2, 0.99, 0.5), ("yusuf", "on_duz", 0.85, 0.99, 0.5)], nesneler=[("bilgisayar", 0.5, 0.97, 0.22), ("saat_duvar", 0.62, 0.55, 0.12)],
                                balonlar=[(0.02, 0.02, 0.96, 0.24, 0.22, 0.4, "Ece: After six hours in front of the screen, I get headaches, my eyes hurt and I can't sleep well. I need to take more breaks!")]),
          cizim="Sınıfta Ece ve Yusuf, ortada bilgisayar; Ece'nin balonunda ekran süresinin sorunları (SI2 tekrarından ayrıştı).", uyaran="resim"),
}

O = {
 1: dict(kok="For the school podcast 'Learn It Online', Yusuf talks about a new skill in his room.",
         g=lambda GD, n: konus(GD, n, "ap_salon", "yusuf", "Yusuf: I don't have a guitar teacher. I watch free guitar lessons online and practise for an hour every day. Now I can play five songs!", [("bilgisayar", 0.55, 0.97, 0.24), ("gitar", 0.78, 0.97, 0.3)]),
         cizim="Salonda Yusuf, bilgisayar ve gitar; balonda internetten gitar öğrenmesi.", uyaran="resim"),
 2: dict(kok="A radio programme about family life says:\n\"Many families now have 'no-screen evenings'. On these evenings, they turn off their phones, computers and TVs. Instead, they cook together, play board games or go for a walk. Parents say they talk to their children more on these evenings.\""),
 3: dict(kok="Two students read their class report on the school radio, and the graph is on the classroom board:\n\"We asked our class how many hours they spend online on Saturdays. Most students spend 3 hours online. Only a few spend more than 5 hours.\"",
         g=lambda GD, n: cubuk(GD, n, "8/A · Hours online on Saturdays", ["1 hour", "3 hours", "5 hours", "more than 5"], [4, 12, 6, 2], 14, 2, ikonlar=["i:bilgisayar"] * 4, renk="yesil"),
         cizim="Başlıklı grafik: 1 saat 4, 3 saat 12, 5 saat 6, 5'ten fazla 2 öğrenci.", uyaran="grafik"),
 4: dict(kok="Ali gets a strange message online, so he phones Defne from his bedroom. Their conversation is in the pictures."),
 5: dict(kok="Three students give short talks about their favourite Internet activities. Pictures I–III show the topics.\nTalk 1: \"I talk to my cousin in Germany every Sunday. We can see each other on the screen.\"\nTalk 2: \"I read the news online every morning before school.\"\nTalk 3: \"I buy my school books on a website. It's cheaper.\""),
}

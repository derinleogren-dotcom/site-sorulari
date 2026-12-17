# E8.5.SP1 · 20 soru (bahane üretme, teklif kabul/ret).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Mesaj · ret", "kolay", "resim",
  "Read Can and Elif's messages.\n**Which line completes the conversation?**",
  "Sorry, I can't. I have an exam tomorrow.",
  [("Sure! Let's play all night.", "Sonraki satır sınavı anıyor."), ("Yes, I love online games.", "Kabul; uyumsuz."), ("I played yesterday.", "Bahane değil.")],
  "Bahaneyle ret.", "'Good luck with your exam!'", "Doğru satır.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "Do you want to play an online game with me tonight?"), ("sag", "......"), ("sol", "Oh, good luck with your exam!")]),
  cizim="Can–Elif mesajı.", beceri="bahaneyle ret")

# 2
Q("Görselli · kabul", "kolay", "resim",
  "Ali invites Defne to the cinema. Defne is free and loves films.\n**Which is Defne's answer?**",
  "Sure, I'd love to! What time?",
  [("Sorry, I'm busy.", "Boş."), ("No, thanks. I don't like films.", "Film seviyor."), ("I'm afraid I can't.", "Kabul etmeli.")],
  "Kabul ifadesi.", "Boş + filmi seviyor.", "Kabul.",
  g=lambda n: arama(n, "ali", "defne", "ap_okul_bahce", "ap_salon", "Would you like to come to the cinema with me on Sunday?", BOS),
  cizim="Ali okulda, Defne salonda.", beceri="kabul")

# 3
Q("Ayırt etme", "orta", "metin",
  "**Which sentence is an EXCUSE?**",
  "I can't come because I have to look after my little sister.",
  [("That sounds like fun!", "Kabul."), ("Yes, why not?", "Kabul."), ("What time does it start?", "Soru.")],
  "Bahane = neden.", "because…", "Bahane.", g=None, beceri="bahane")

# 4
Q("Görselli · bahane", "orta", "resim",
  "Emre's mother calls him for dinner. Look at what Emre says.\n**What is Emre doing?**",
  "He is making an excuse to stay at the computer a little longer.",
  [("He is accepting an offer to play outside.", "Teklif yok."), ("He is inviting his mother to the cinema.", "Davet yok."), ("He is refusing to eat dinner forever.", "Bir dakika istiyor.")],
  "İşlev belirleme.", "'Just a minute… I'm sending my homework.'", "Bahane.",
  g=lambda n: bilgisayarda(n, "emre", "ap_salon", "Mum: Dinner is ready! Emre: Just a minute, Mum! I'm sending my homework to my teacher."),
  cizim="Emre bilgisayar başında.", beceri="bahane")

# 5
Q("Grafikli · ret", "orta", "grafik",
  "The graph shows how many free hours Zeynep has on different days.\n**Ali:** Do you want to go cycling on Monday?\n**Which is the best answer for Zeynep?**",
  "Sorry, I'm busy on Monday, but I'm free on Saturday.",
  [("Sure! I'm free all day on Monday.", "Pazartesi 0."), ("Sorry, I'm busy every day.", "Cumartesi 5 saat."), ("OK, let's go on Wednesday for five hours.", "Çarşamba 1 saat.")],
  "Grafiğe dayalı ret + öneri.", "Pzt 0, Çar 1, Cum 3, Cmt 5.", "Doğru yanıt.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [0, 1, 3, 5], ["bisiklet"] * 4, 6, 6, adlar=["Mon", "Wed", "Fri", "Sat"]),
  cizim="Zeynep'in boş saatleri.", beceri="ret + öneri", uzun=True)

# 6
Q("Öncüllü", "orta", "metin",
  "I. I'd love to, but I can't.\nII. No way!\nIII. Sorry, I'm busy that day.\nIV. That sounds great!\n**Which of them are POLITE ways to refuse an offer?**",
  "I and III",
  [("I and II", "II kaba."), ("II and IV", "II kaba, IV kabul."), ("III and IV", "IV kabul.")],
  "Kibar ret.", "I, III.", "I ve III.", g=None, beceri="kibar ret")

# 7
Q("Mesaj · ret", "orta", "resim",
  "Read Kerem and Ece's messages.\n**Which line completes the conversation?**",
  "Thanks, but I can do it myself.",
  [("Yes, please! Come now.", "Sonraki satır 'maybe next time'."), ("I'd love to help you.", "Teklifi Kerem yapıyor."), ("What's your project about?", "Uyumsuz.")],
  "Yardım teklifini reddetme.", "'OK, maybe next time.'", "Doğru satır.",
  g=lambda n: sohbet_genis(n, "kerem", "ece", [("sol", "Shall I help you with your project?"), ("sag", "......"), ("sol", "OK, maybe next time.")]),
  cizim="Kerem–Ece mesajı.", beceri="kibar ret")

# 8
Q("Davetiye · uzun şıklı", "zor", "resim",
  "Elif gets this invitation. She is visiting her grandmother in Izmir that weekend.\n**Which is the best reply?**",
  "Thank you for inviting me, but I'm visiting my grandma that weekend. Have fun!",
  [("Great! I'll be there at seven on Saturday.", "Gidemez."), ("No. I don't want to come to your party.", "Kaba."), ("Who is your grandmother?", "İlgisiz.")],
  "Davete kibar ret + bahane.", "Büyükanne ziyareti.", "Doğru yanıt.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("hediye_kutusu", 0.86, 0.92, 0.2)]), (0.08, 0.08, 0.64, 0.84),
                   "YOU'RE INVITED!\nDefne's Birthday Party\nSaturday, 7 p.m.\nDefne's house\nPlease reply by Thursday"),
  cizim="Doğum günü davetiyesi.", beceri="davete yanıt", uzun=True)

# 9
Q("Kabul ifadesi", "kolay", "metin",
  "**Which sentence ACCEPTS an offer?**",
  "That's a great idea. Count me in!",
  [("I'm afraid I can't.", "Ret."), ("Maybe another time.", "Ret."), ("Sorry, I have other plans.", "Ret.")],
  "Kabul kalıbı.", "Count me in.", "Kabul.", g=None, beceri="kabul")

# 10
Q("Görselli · tepki", "orta", "resim",
  "Kerem and Elif are talking on the phone.\n**What does Elif do?**",
  "She refuses the offer because she isn't hungry.",
  [("She accepts the pizza happily.", "Reddediyor."), ("She invites Kerem to dinner.", "Davet yok."), ("She asks for more pizza.", "Doymuş.")],
  "Ret + gerekçe.", "'I'm full.'", "Ret.",
  g=lambda n: arama(n, "emre", "elif", "ap_mutfak", "ap_salon", "I'm ordering pizza. Do you want some too?", "No, thanks. I've just had dinner. I'm full."),
  cizim="Kerem (Emre figürü) mutfakta, Elif salonda.", beceri="ret anlama")

# 11
Q("Kaba yanıt", "orta", "metin",
  "**Yusuf:** Would you like to join our online chess club?\n**Which response is RUDE?**",
  "Chess is boring. Leave me alone!",
  [("Thanks, but I'm not very good at chess.", "Kibar."), ("I'd love to! When do you meet?", "Kibar kabul."), ("Sorry, I don't have time this term.", "Kibar ret.")],
  "Kibarlık.", "Kaba ret.", "Kaba yanıt.", g=None, beceri="kibarlık")

# 12
Q("Tablo · bahane", "zor", "tablo",
  "The table shows what three friends do on Saturday (ball = football practice, guitar = guitar lesson, book = study for exam). Rows from top: Can, Elif, Emre.\n**Defne:** Elif, can you come to the park on Saturday?\n**Which is Elif's excuse?**",
  "Sorry, I have a guitar lesson on Saturday.",
  [("Sorry, I have football practice on Saturday.", "Elif futbol ✗."), ("Sorry, I have to study for an exam.", "Elif sınav ✗."), ("Sure, I'm free all day.", "Gitar dersi var.")],
  "Tablodan bahane.", "Elif: gitar ✓.", "Gitar dersi.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["futbol_topu", "gitar", "kitap_acik"],
                    [["tik", "carpi", "carpi"], ["carpi", "tik", "carpi"], ["carpi", "carpi", "tik"]]),
  cizim="3 kişi × futbol/gitar/çalışma.", beceri="tablodan bahane")

# 13
Q("Sıralama", "orta", "metin",
  "I. Oh, that's a pity. Maybe next weekend?\nII. Do you want to go to the zoo on Saturday?\nIII. Yes, next weekend is perfect!\nIV. I'd love to, but I'm going to my cousin's wedding.\n**Which is the correct order?**",
  "II – IV – I – III",
  [("II – I – IV – III", "Ret, 'pity'den önce."), ("IV – II – I – III", "Teklif önce."), ("II – IV – III – I", "Öneri kabulden önce.")],
  "Teklif-ret-öneri-kabul akışı.", "II, IV, I, III.", "Doğru sıra.", g=None, beceri="akış")

# 14
Q("Görselli · kabul", "orta", "resim",
  "Can sees this message on the screen. He wants to join.\n**Which reply is best?**",
  "Yes, I'd like to join. How can I sign up?",
  [("No, thanks. I hate chess.", "Katılmak istiyor."), ("Sorry, I'm busy.", "Katılmak istiyor."), ("Who are you?", "Uygun değil.")],
  "Kabul + soru.", "Katılmak istiyor.", "Doğru yanıt.",
  g=lambda n: bilgisayarda(n, "can", "ap_yatak_oda", "Hi Can! Would you like to join our online chess club? We play every Friday at 6 p.m."),
  cizim="Can bilgisayar başında; ekranda davet.", beceri="kabul")

# 15
Q("Grafikli · yorum", "orta", "grafik",
  "The chart shows what students in Ali's class usually do when they can't accept an invitation (phone = make an excuse, letter = say 'no, thanks', ball = don't answer).\n**Which sentence is correct?**",
  "Most students make an excuse.",
  [("Most students don't answer.", "10%."), ("Nobody says 'no, thanks'.", "30%."), ("Most students say 'no, thanks'.", "30%.")],
  "Grafik yorumu.", "Bahane 60, hayır teşekkürler 30, yanıtsız 10.", "Bahane.",
  g=lambda n: grafik_pasta(f"{n:02d}", [60, 30, 10], ["akilli_telefon", "mektup", "top_oyuncak"]),
  cizim="Davet reddetme yolları pasta.", beceri="grafik")

# 16
Q("Görsel seçenek · bahane", "kolay", "resim",
  "**Ece:** Do you want to come to my house on Sunday?\n**Yusuf:** Thanks, but I can't. I have a football match.\n**Which picture shows Yusuf's excuse?**",
  "A",
  [("B", "Gitar dersi değil."), ("C", "Ders çalışma değil."), ("D", "Dişçi değil.")],
  "Bahaneyi görselle eşleme.", "Futbol maçı.", "Top (A).",
  g=lambda n: P4(n, [dict(bg="ap_park", nesneler=[("futbol_topu", 0.5, 0.85, 0.25)]), dict(bg="ap_sahne", nesneler=[("gitar", 0.5, 0.85, 0.45)]),
                     dict(bg="ap_kutuphane", nesneler=[("kitap_acik", 0.5, 0.8, 0.3)]), dict(bg="ap_hastane", nesneler=[("dis", 0.5, 0.8, 0.3)])]),
  cizim="4 panel: top, gitar, kitap, diş.", beceri="bahane")

# 17
Q("Uzun şıklı · ret", "zor", "metin",
  "**Ali:** Let's play video games until midnight tonight!\nAli's friend Kerem has to get up early for a school trip.\n**Which is the best answer for Kerem?**",
  "Sorry, I can't stay up late. I have to get up early for the school trip.",
  [("Great! Let's play until two in the morning.", "Erken kalkmalı."), ("I never play games, and I don't like you.", "Kaba."),
   ("What's the name of the game?", "Yanıt vermiyor.")],
  "Ret + bahane.", "Okul gezisi.", "Doğru yanıt.", g=None, beceri="ret + bahane", uzun=True)

# 18
Q("Görselli · tepki", "kolay", "resim",
  "Emre's grandfather calls him in the morning.\n**What does Emre do?**",
  "He accepts his grandfather's offer.",
  [("He refuses the offer.", "Teşekkür ediyor."), ("He makes an excuse.", "Bahane yok."), ("He invites his grandfather to school.", "Davet yok.")],
  "İşlev.", "'That's very kind of you!'", "Kabul.",
  g=lambda n: arama(n, "dede", "emre", "ap_koy", "ap_yatak_oda", "It's raining, Emre. Shall I drive you to school?", "That's very kind of you, Grandpa! Thank you."),
  cizim="Dede ve Emre telefonda.", beceri="kabul anlama")

# 19
Q("Bahane cümlesi", "orta", "metin",
  "**Which sentence makes a correct excuse?**",
  "I can't come to the party because I have a bad cold.",
  [("I can't come to the party so I have a bad cold.", "Neden-sonuç ters."), ("I can come to the party because I have a bad cold.", "Anlamsız."), ("I can't come to the party but I have a bad cold.", "Zıtlık yok.")],
  "because ile bahane.", "Neden: hastalık.", "Doğru cümle.", g=None, beceri="bahane kurma")

# 20
Q("Mesaj · ret", "orta", "resim",
  "Read Zeynep and Ali's messages.\n**Which line completes the conversation?**",
  "No, thanks. I have a sore throat.",
  [("Yes, please! I love ice cream.", "Sonraki satır 'get better soon'."), ("I'm going to the cinema.", "Uyumsuz."), ("Ice cream is cold.", "Ret değil.")],
  "Ret + bahane.", "'I hope you get better soon.'", "Doğru satır.",
  g=lambda n: sohbet_genis(n, "zeynep", "ali", [("sol", "Would you like some ice cream?"), ("sag", "......"), ("sol", "Oh, I hope you get better soon.")]),
  cizim="Zeynep–Ali mesajı.", beceri="ret")

# E8.4.R1 · 20 soru (telefonla ilgili kısa metinleri anlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Mesaj · neden", "kolay", "resim",
  "Read the text messages between Can and Elif.\n**Why can't Elif talk on the phone now?**",
  "She is in the library, and people must be quiet there.",
  [("Her phone battery is dead.", "Mesaj yazabiliyor; pil sorunu yok."), ("She is angry with Can.", "Olumsuz duygu yok."), ("She is on a bus.", "Kütüphanede.")],
  "Mesajdan neden çıkarma.", "Kütüphane → sessizlik.", "Doğru gerekçe.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "Hi Elif! Can I call you now? It's about the project."), ("sag", "Sorry, I'm in the library. I can't talk here. Everyone must be quiet."), ("sol", "OK. When can I call you?"), ("sag", "Call me back after 5, please.")]),
  cizim="Can–Elif mesajlaşması.", beceri="neden çıkarma")

# 2
Q("Ana fikir", "orta", "metin",
  "Read the text.\n\"In 1876, Alexander Graham Bell made the first telephone call. He said, 'Mr. Watson, come here. I want to see you.' At first, telephones were big and heavy, and only rich people had them. Today, almost everybody has a small mobile phone in their pocket.\"\n**What is the text mainly about?**",
  "How telephones have changed over time",
  [("How to make a video call", "Anlatılmıyor."), ("Why mobile phones are expensive", "Fiyat konusu yok."), ("Mr. Watson's favourite phone", "Ayrıntı; ana fikir değil.")],
  "Ana fikir.", "1876 → bugün.", "Telefonun değişimi.", g=None, beceri="ana fikir")

# 3
Q("İlan · değil", "orta", "resim",
  "Read the advertisement.\n**Which information is NOT in the advertisement?**",
  "The colour of the phone",
  [("The price of the phone", "1.999 TL var."), ("How long the battery lasts", "2 gün var."), ("The size of the screen", "6 inç var.")],
  "Metinde olmayan bilgi.", "Fiyat, pil, ekran, kamera var.", "Renk.",
  g=lambda n: ilan(n, dict(bg="ap_sehir", nesneler=[("akilli_telefon", 0.86, 0.92, 0.35)]), (0.06, 0.08, 0.66, 0.84),
                   "NEW! STAR X PHONE\nBig 6-inch screen\nBattery lasts 2 days!\nGreat camera for selfies\nONLY 1,999 TL\nCall 0850 111 22 33"),
  cizim="Telefon reklamı.", beceri="bilgi tarama")

# 4
Q("Bağlamda sözcük", "orta", "metin",
  "\"I tried to call the doctor's office three times, but the line was engaged. Everybody was calling at the same time.\"\n**What does 'engaged' mean in this text?**",
  "busy",
  [("broken", "Sorun meşguliyet."), ("cheap", "İlgisiz."), ("closed", "Herkes arıyordu; meşgul.")],
  "Bağlamdan anlam.", "Herkes aynı anda arıyor.", "busy.", g=None, beceri="sözcük anlamı")

# 5
Q("Grafikli · metin", "orta", "grafik",
  "Read the text and look at the graph.\n\"We asked 100 teenagers how they usually contact their friends. Most of them send text messages. Phone calls are the second most popular. Only a few write e-mails.\"\n**Which bar is for PHONE CALLS?**",
  "35",
  [("50", "En çok: mesaj."), ("10", "E-posta."), ("5", "Mektup.")],
  "Metin + grafik eşleme.", "Mesaj 50, arama 35, e-posta 10, mektup 5.", "35.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [50, 35, 10, 5], ["mektup", "akilli_telefon", "bilgisayar", "posta_kutusu"], 60, 6, adlar=["?", "?", "?", "?"]),
  cizim="İletişim yolları; etiketsiz değerler.", beceri="metin-grafik eşleme")

# 6
Q("Öncüllü", "zor", "metin",
  "Read the text.\n\"Good phone manners are important. When you call someone, say your name first. Don't call people very early in the morning or late at night. If the person can't talk, leave a short message. And remember: never talk loudly on the phone on a bus!\"\nI. You should say who you are at the start of a call.\nII. It's OK to call people at midnight.\nIII. You should speak quietly on public transport.\n**Which of the statements are correct according to the text?**",
  "I and III",
  [("I only", "III de doğru."), ("II and III", "II yanlış."), ("I, II and III", "II yanlış.")],
  "Metne göre doğrulama.", "Gece geç arama yok.", "I ve III.", g=None, beceri="ayrıntı doğrulama")

# 7
Q("Grup mesajı", "orta", "resim",
  "Read the messages between Emre and Defne.\n**When and where will they meet?**",
  "On Sunday at 2 p.m. in front of the cinema",
  [("On Saturday at 2 p.m. at the park", "Cumartesi Defne'nin dersi var."), ("On Sunday at 12 p.m. at the cinema", "Saat 2."), ("On Saturday at 4 p.m. at the café", "Konuşulmadı.")],
  "Değişen planı takip.", "Cumartesi olmaz → Pazar 2, sinema önü.", "Doğru seçenek.",
  g=lambda n: sohbet_genis(n, "emre", "defne", [("sol", "Let's meet on Saturday!"), ("sag", "Sorry, I have a dance class on Saturday. What about Sunday?"), ("sol", "OK, Sunday at 2 p.m.?"), ("sag", "Great! In front of the cinema.")]),
  cizim="Emre–Defne grup mesajı.", beceri="plan takibi", uzun=True)

# 8
Q("Sesli mesaj notu", "orta", "resim",
  "Read the voicemail note.\n**What should Ece do?**",
  "Call Dr. Kılıç's office to change the time of her appointment",
  [("Go to the dentist on Tuesday at 10", "Saat değişecek; arayıp yeni saat."), ("Send an e-mail to the dentist", "Telefon istendi."), ("Wait for the dentist's call", "Ece arayacak.")],
  "Nottan eylem çıkarma.", "Dr. sabah yok; geri ara.", "Ara ve değiştir.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("akilli_telefon", 0.86, 0.9, 0.3)]), (0.06, 0.1, 0.66, 0.8),
                   "VOICEMAIL - 9:15 a.m.\n\"Hello Ece, this is Dr. Kılıç's office.\nThe doctor can't see you on Tuesday morning.\nPlease call us back to choose a new time.\""),
  cizim="Sesli mesaj notu.", beceri="eylem çıkarma", uzun=True)

# 9
Q("Gönderim", "orta", "metin",
  "\"My grandfather has an old phone at home. It is very heavy, and it has a round dial. He still uses it every day because he loves it.\"\n**What does 'it' refer to in the last sentence?**",
  "the old phone",
  [("the dial", "Kullandığı telefon."), ("the house", "Ev değil."), ("every day", "Zaman ifadesi.")],
  "Gönderim.", "Sevdiği eski telefon.", "Eski telefon.", g=None, beceri="gönderim")

# 10
Q("Tablo · metin", "zor", "tablo",
  "Read the text and look at the table. Rows from top: Can, Elif, Emre.\n\"On school days, my parents let me use my phone, but I can't watch TV or play computer games.\"\n**Whose row matches the text?**",
  "Can's",
  [("Elif's", "Elif TV izleyebiliyor."), ("Emre's", "Emre telefon kullanamıyor."), ("Nobody's", "Can'ın satırı uyuyor.")],
  "Metin-tablo eşleme.", "Can: telefon ✓, TV ✗, bilgisayar ✗.", "Can.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["akilli_telefon", "televizyon", "bilgisayar"],
                    [["tik", "carpi", "carpi"], ["tik", "tik", "carpi"], ["carpi", "carpi", "tik"]]),
  cizim="3 kişi × telefon/TV/bilgisayar izin tablosu.", beceri="eşleme")

# 11
Q("Çıkarım · uzun şıklı", "zor", "metin",
  "Read Kerem's e-mail.\n\"Hi Yusuf, I called you five times yesterday, but you didn't answer. Your mum said you were at your grandmother's village. Is it true there is no phone signal there? Write to me when you come back!\"\n**What can we understand from the e-mail?**",
  "Yusuf probably couldn't answer because there was no signal in the village.",
  [("Yusuf didn't want to talk to Kerem, so he didn't answer his calls.", "Böyle bir ipucu yok."), ("Kerem visited Yusuf's grandmother in the village yesterday.", "Kerem gitmedi."),
   ("Yusuf's mother didn't answer the phone when Kerem called.", "Annesi bilgi verdi.")],
  "Çıkarım.", "Köyde sinyal yok.", "Doğru çıkarım.", g=None, beceri="çıkarım", uzun=True)

# 12
Q("Mesaj · yanlış anlama", "orta", "resim",
  "Read the text messages.\n**What is the problem?**",
  "Zeynep sent the message to the wrong person.",
  [("Ali doesn't want to go to the party.", "Parti Ali'yle ilgili değil."), ("Zeynep's phone is broken.", "Mesaj gönderebiliyor."), ("Ali forgot Zeynep's birthday.", "Doğum günü yok.")],
  "Mesajdan sorun bulma.", "'Mum' yerine Ali'ye gitti.", "Yanlış kişi.",
  g=lambda n: sohbet_genis(n, "zeynep", "ali", [("sol", "Mum, can you buy some bread on your way home?"), ("sag", "Zeynep? This is Ali, not your mum! :)"), ("sol", "Oh no! Sorry, Ali! Wrong person!")]),
  cizim="Zeynep–Ali yanlış kişiye mesaj.", beceri="sorun bulma")

# 13
Q("Adımlar · metin", "orta", "resim",
  "Read the instructions for a video call.\n\"First, turn on your computer. Then open the video call app. After that, choose your friend's name. Finally, press the camera button and say hello!\"\n**Which step is shown in picture 3 as a question mark?**",
  "Choose your friend's name.",
  [("Turn on your computer.", "Adım 1."), ("Open the video call app.", "Adım 2."), ("Press the camera button.", "Adım 4.")],
  "Metin-adım eşleme.", "1 bilgisayar, 2 uygulama, 3 ?, 4 kamera.", "Adım 3.",
  g=lambda n: adimlar(n, ["bilgisayar", "akilli_telefon", None, "kamera"], adlar=("1", "2", "3 ?", "4")),
  cizim="Görüntülü arama adımları.", beceri="sıra")

# 14
Q("Başlık", "orta", "metin",
  "\"Many teenagers use their phones for more than five hours a day. Doctors say this can be bad for their eyes and their sleep. They suggest turning off phones one hour before bedtime.\"\n**Which is the best title for the text?**",
  "Too Much Phone Time",
  [("How to Buy a Cheap Phone", "Fiyat yok."), ("The First Telephone", "Tarih yok."), ("Doctors' Favourite Phones", "İlgisiz.")],
  "Başlık = ana fikir.", "Aşırı kullanım zararı.", "Doğru başlık.", g=None, beceri="başlık")

# 15
Q("Grafikli · çıkarım", "orta", "grafik",
  "Read Mehmet's note and look at the chart (computer = internet, phone = calls, letter = messages).\n\"My phone bill is too high! I don't make many calls, and I don't send many messages. I spend most of the money on mobile internet.\"\n**Which slice shows the money for MOBILE INTERNET?**",
  "60%",
  [("25%", "Arama."), ("15%", "Mesaj."), ("100%", "Tüm fatura.")],
  "Metin + grafik.", "En büyük dilim internet.", "60%.",
  g=lambda n: grafik_pasta(f"{n:02d}", [60, 25, 15], ["bilgisayar", "akilli_telefon", "mektup"]),
  cizim="Telefon faturası dağılımı.", beceri="grafik yorumlama")

# 16
Q("Diyalog · uzun şıklı", "zor", "resim",
  "Read the conversation in the picture.\n**Which of the following is TRUE?**",
  "Defne can't hear Emre well because she is at a noisy concert.",
  [("Emre is at a concert, and he wants Defne to come there.", "Konserde Defne."), ("Defne's phone is broken, so she will buy a new one.", "Telefon bozuk değil."),
   ("Emre wants to cancel their plan for tomorrow.", "Plan iptali yok.")],
  "Metinden doğru bilgi.", "Konser gürültüsü.", "Doğru seçenek.",
  g=lambda n: arama(n, "emre", "defne", "ap_salon", "ap_sahne", "Defne, are we meeting tomorrow at ten?", "Sorry, I can't hear you! I'm at a concert. It's very loud here!"),
  cizim="Emre salonda, Defne sahnede.", beceri="ayrıntı", uzun=True)

# 17
Q("Doğru bilgi", "orta", "metin",
  "\"Smartphones are useful. You can take photos, listen to music, and find your way with maps. But some people forget to talk to the people around them because they look at their phones all the time.\"\n**According to the text, which is TRUE?**",
  "Some people don't talk to others because of their phones.",
  [("Smartphones can't take photos.", "Fotoğraf çekiyor."), ("Maps on phones are not useful.", "Yararlı."), ("Nobody listens to music on phones.", "Müzik dinleniyor.")],
  "Metne göre doğruluk.", "Telefon yüzünden konuşmama.", "Doğru seçenek.", g=None, beceri="ayrıntı")

# 18
Q("Görsel seçenek · tanım", "kolay", "resim",
  "Read the riddle.\n\"It is small, and you can carry it in your pocket. You can call your friends with it, and you need to charge it every day.\"\n**Which picture is it?**",
  "C",
  [("A", "Cepte taşınmaz."), ("B", "Telefon edilemez."), ("D", "Cebe sığmaz.")],
  "Tanımdan nesne.", "Cep + arama + şarj.", "Akıllı telefon (C).",
  g=lambda n: P4(n, [dict(bg="ap_salon", nesneler=[("televizyon", 0.5, 0.75, 0.4)]), dict(bg="ap_salon", nesneler=[("radyo", 0.5, 0.75, 0.35)]),
                     dict(bg="ap_salon", nesneler=[("akilli_telefon", 0.5, 0.75, 0.4)]), dict(bg="ap_salon", nesneler=[("bilgisayar", 0.5, 0.75, 0.4)])]),
  cizim="4 panel: TV, radyo, telefon, bilgisayar.", beceri="tanım-nesne")

# 19
Q("Amaç · uzun şıklı", "orta", "metin",
  "\"Dear students, please turn off your mobile phones before the exam starts. Put them in your bags under your desks. If a phone rings during the exam, the student will have to leave the room.\"\n**What is the purpose of this text?**",
  "To tell students the rules about phones during the exam",
  [("To advertise a new mobile phone for students", "Reklam değil."), ("To invite students to a phone exhibition", "Davet değil."), ("To explain how to charge a phone quickly", "Şarj yok.")],
  "Metnin amacı.", "Sınav kuralları.", "Kuralları bildirmek.", g=None, beceri="amaç", uzun=True)

# 20
Q("Not · ayrıntı", "orta", "resim",
  "Read the message that Kerem's mother left for him.\n**What time will Kerem's mother come home?**",
  "At 7 p.m.",
  [("At 5 p.m.", "Kerem'in Tom'u araması."), ("At 6 p.m.", "Metinde yok."), ("At 9 p.m.", "Metinde yok.")],
  "Nottan ayrıntı.", "'I'll be home at 7.'", "7.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak"), (0.08, 0.1, 0.84, 0.75),
                   "Kerem,\nYour friend Tom called. Please call him back before 5 p.m.\nThere's soup in the fridge.\nI'll be home at 7. Love, Mum"),
  cizim="Annenin notu.", beceri="ayrıntı")

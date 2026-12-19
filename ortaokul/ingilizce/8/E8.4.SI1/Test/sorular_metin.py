# E8.4.SI1 · 20 soru (telefonda soru sorma ve yanıtlama).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Görselli · yanıt", "kolay", "resim",
  "Kerem calls Elif's house. Elif is at her grandmother's. Elif's mother answers.\n**Which sentence completes the conversation?**",
  "Sorry, she's not at home. Can I take a message?",
  [("Speaking. How are you, Kerem?", "Elif evde değil; annesi açtı."), ("Hold on. I'll call her now.", "Elif evde değil."), ("Sorry, you have the wrong number.", "Doğru ev.")],
  "Durum + uygun telefon yanıtı.", "Elif yok → mesaj teklifi.", "Doğru yanıt.",
  g=lambda n: arama(n, "kerem", "anne", "ap_salon", "ap_mutfak", "Hello, this is Kerem. Can I speak to Elif, please?", BOS),
  cizim="Kerem arıyor; Elif'in annesi yanıtlıyor (boş balon).", beceri="uygun yanıt verme")

# 2
Q("Görselli · soru", "orta", "resim",
  "Defne calls Mr. Ak's office, but he is in a meeting.\n**Which question completes the conversation?**",
  "Can I leave a message for him, please?",
  [("Can I speak to him now?", "Toplantıda; zaten olmuyor."), ("What's your phone number?", "Sekreter sorar."), ("Who's calling, please?", "Arayan sormaz.")],
  "Mesaj bırakma isteği.", "Yanıt: 'Sure, go ahead.'", "Doğru soru.",
  g=lambda n: arama(n, "defne", "ogrt_k", "ap_salon", "ap_sinif", BOS, "Sure, go ahead. I'm writing it down."),
  cizim="Defne arıyor; sekreter not alıyor.", beceri="soru kurma")

# 3
Q("Diyalog tamamlama", "orta", "metin",
  "**Emre:** Hello, is that Sports Centre?\n**Receptionist:** Yes. How can I help you?\n**Emre:** ______\n**Receptionist:** At 9 a.m. on weekdays.\n**Which question completes the conversation?**",
  "What time do you open?",
  [("How much is the ticket?", "Yanıt saat."), ("Where is the sports centre?", "Yanıt yer değil."), ("Can I speak to the manager?", "Yanıt saat.")],
  "Yanıttan soruya.", "'At 9 a.m.' → saat sorusu.", "Doğru soru.", g=None, beceri="soru kurma")

# 4
Q("Görselli · tepki", "kolay", "resim",
  "Ali is on a noisy bus. Zeynep can't hear him.\n**Which sentence should Ali say next?**",
  "Sorry! Is this better? Can you hear me now?",
  [("No, thanks. I don't need any help.", "İlgisiz."), ("Hold on, I'll get Zeynep.", "Zeynep konuşuyor."), ("You have the wrong number.", "İlgisiz.")],
  "'Speak up' isteğine uygun tepki.", "Sesi yükseltip kontrol eder.", "Doğru tepki.",
  g=lambda n: arama(n, "zeynep", "ali", "ap_yatak_oda", "ap_sehir", "Could you speak up, please? I can't hear you.", BOS, n2=[("otobus", 0.2, 0.95, 0.25)]),
  cizim="Zeynep odada; Ali şehirde otobüs yanında.", beceri="istek karşısında tepki")

# 5
Q("Grafikli · yanıt", "orta", "grafik",
  "The graph shows how long Elif talked to her friends on the phone last week. Can asks her: \"How long did you talk on the phone on Wednesday?\"\n**Which answer is correct?**",
  "I talked for about forty-five minutes.",
  [("I talked for about fifteen minutes.", "Salı."), ("I talked for about half an hour.", "Pazartesi."), ("I didn't talk on Wednesday.", "45 dk var.")],
  "Grafikten yanıt verme.", "Pzt 30, Sal 15, Çar 45, Per 60.", "45 dk.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [30, 15, 45, 60], ["akilli_telefon"] * 4, 70, 7, adlar=["Mon", "Tue", "Wed", "Thu"]),
  cizim="Elif'in günlük konuşma süreleri.", beceri="grafikten yanıt")

# 6
Q("Öncüllü", "orta", "metin",
  "Kerem calls a bookshop.\nI. What time do you close today?\nII. Do you have the new Harry Potter book?\nIII. Hold on, please.\nIV. How much is it?\n**Which of them can Kerem ASK the shop assistant?**",
  "I, II and IV",
  [("I and III", "III dükkânın söyleyeceği."), ("II and III", "III dükkânın söyleyeceği."), ("III and IV", "III dükkânın söyleyeceği.")],
  "Arayanın soruları.", "'Hold on' telefonu açan söyler.", "I, II, IV.", g=None, beceri="rol ayırt etme")

# 7
Q("Görselli · yanıt", "orta", "resim",
  "Defne calls the cinema.\n**Which answer completes the conversation?**",
  "It starts at 7 p.m., and the tickets are 100 liras.",
  [("Sorry, she isn't here now.", "Kişi sorulmuyor."), ("Yes, I'd love to come with you.", "Davet değil."), ("I'm watching it at home now.", "Sinema görevlisi.")],
  "İki soruya iki bilgi.", "Saat + fiyat.", "Doğru yanıt.",
  g=lambda n: arama(n, "defne", "ogrt_k", "ap_salon", "ap_sahne", "What time does the film start? And how much are the tickets?", BOS),
  cizim="Defne sinemayı arıyor.", beceri="bilgi verme", uzun=True)

# 8
Q("Adımlar · eksik", "orta", "resim",
  "The pictures show the steps of Can's call to Pizza Planet.\n1. Can: \"Hello. Is that Pizza Planet?\"\n2. Waiter: \"Yes. How can I help you?\"\n3. Can: \"______\"\n4. Waiter: \"Sure. What's your address?\"\n**What does Can say in step 3?**",
  "I'd like to order a large pizza, please.",
  [("Where do you live?", "Adresi garson soruyor."), ("Can I speak to the chef?", "Yanıtla uyuşmuyor."), ("Bye, see you later.", "Konuşma devam ediyor.")],
  "Akış tamamlama.", "Sipariş → adres sorusu.", "Sipariş cümlesi.",
  g=lambda n: adimlar(n, ["akilli_telefon", "pizza", None, "mustakil_ev"], adlar=("1", "2", "3 ?", "4")),
  cizim="Pizza siparişi adımları; 3 boş.", beceri="akış tamamlama")

# 9
Q("Uygunsuz eşleme", "zor", "metin",
  "**Which question and answer DON'T match?**",
  "Who's calling, please? — Yes, I'm calling you.",
  [("Can I take a message? — Yes, please tell him to call me.", "Uygun."), ("Is Ece there? — Sorry, she's out.", "Uygun."), ("Could you speak up? — Sure, is that better?", "Uygun.")],
  "'Who's calling?' isim ister.", "Yanıt isim değil.", "Uyumsuz çift.", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 10
Q("Görselli · selamlaşma", "kolay", "resim",
  "Can calls his grandfather.\n**Which answer completes the conversation?**",
  "I'm fine, thanks. And you?",
  [("It's 0532 456 78 90.", "Numara sorulmadı."), ("Hold on, please.", "Hal soruldu."), ("Sorry, wrong number.", "Torunu arıyor.")],
  "Hal hatır sorusuna yanıt.", "'How are you?'", "Doğru yanıt.",
  g=lambda n: arama(n, "can", "dede", "ap_yatak_oda", "ap_koy", "Hi Grandpa! It's Can. How are you?", BOS),
  cizim="Can odasında; dede köyde.", beceri="selamlaşma")

# 11
Q("İlan · uzun şıklı", "zor", "resim",
  "Kerem calls Pizza Planet at 10 a.m. on Monday. Look at the information.\n**What will he probably hear?**",
  "Sorry, we're closed now. We open at 11 a.m. Please call again later.",
  [("Good morning! Your pizza is ready, and it's on the way to your house.", "Kapalı."), ("Sorry, we're closed on Mondays. Please call us tomorrow.", "Pazartesi açık."),
   ("Yes, we're open. What would you like to order this morning?", "Saat 11'de açılıyor.")],
  "Bilgiye göre olası yanıt.", "11 a.m.–11 p.m., her gün.", "Kapalı yanıtı.",
  g=lambda n: ilan(n, dict(bg="ap_sehir", nesneler=[("pizza", 0.85, 0.9, 0.25)]), (0.08, 0.1, 0.62, 0.78),
                   "PIZZA PLANET\nPhone: 0216 444 55 66\nOpen every day\n11 a.m. – 11 p.m."),
  cizim="Pizza dükkânı bilgisi.", beceri="bilgiye dayalı yanıt", uzun=True)

# 12
Q("Tablo · yanıt", "orta", "tablo",
  "Elif is planning a party. She calls her friends and asks what they can bring. The table shows their answers. Rows from top: Can, Emre, Defne.\nElif: \"Can, can you bring a present and a cake?\"\n**What does Can answer?**",
  "I can bring a present, but I can't bring a cake.",
  [("I can bring a cake, but I can't bring a present.", "Ters."), ("I can bring both of them.", "Kek ✗."), ("I can't bring anything.", "Hediye ✓.")],
  "Tablodan yanıt kurma.", "Can: hediye ✓, kek ✗, pizza ✓.", "Doğru yanıt.",
  g=lambda n: tablo(n, ["can", "emre", "defne"], ["hediye_kutusu", "kek", "pizza"],
                    [["tik", "carpi", "tik"], ["carpi", "tik", "tik"], ["tik", "tik", "carpi"]]),
  cizim="3 arkadaş × hediye/kek/pizza.", beceri="tablodan yanıt")

# 13
Q("Sıralama", "orta", "metin",
  "I. Sure. Is 4 p.m. OK?\nII. Hello, Dr. Ay's clinic.\nIII. Yes, that's fine. Thank you.\nIV. Hi, I'd like to make an appointment for tomorrow.\n**Which is the correct order?**",
  "II – IV – I – III",
  [("IV – II – I – III", "Önce açan konuşur."), ("II – I – IV – III", "Saat istekten sonra."), ("II – IV – III – I", "Teşekkür saatten sonra.")],
  "Randevu görüşmesi akışı.", "Açılış → istek → öneri → kabul.", "II – IV – I – III.", g=None, beceri="konuşma akışı")

# 14
Q("Görselli · soru", "orta", "resim",
  "Ali calls Defne.\n**Which question completes the conversation?**",
  "Hi Defne! What are you doing?",
  [("Hi Defne! Where were you born?", "Yanıtla uyumsuz."), ("Hi Defne! Who's calling?", "Arayan sormaz."), ("Hi Defne! How old are you?", "Yanıtla uyumsuz.")],
  "Yanıttan soruya.", "'I'm studying…' → What are you doing?", "Doğru soru.",
  g=lambda n: arama(n, "ali", "defne", "ap_park", "ap_kutuphane", BOS, "Not much. I'm studying for the maths exam."),
  cizim="Ali parkta, Defne kütüphanede.", beceri="soru kurma")

# 15
Q("Grafikli · yanıt", "orta", "grafik",
  "The chart shows why the students in Emre's class make phone calls (boy = friends, book = homework, woman = family). His teacher calls him and asks: \"Why do most students in your class make phone calls?\"\n**Which answer is correct?**",
  "Most of them call to chat with their friends.",
  [("Most of them call to ask about homework.", "30%."), ("Most of them call their family members.", "20%."), ("Nobody in the class makes phone calls.", "Grafikle çelişir.")],
  "Grafiğe dayalı yanıt.", "Sohbet 50, ödev 30, aile 20.", "Sohbet.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["emre_on_duz", "kitap_acik", "anne_on_duz"]),
  cizim="Arama nedenleri pasta: arkadaş 50, ödev 30, aile 20.", beceri="grafikten yanıt")

# 16
Q("Görselli · yanıt", "orta", "resim",
  "Zeynep calls the library.\n**Which answer completes the conversation?**",
  "Yes, we do. You can borrow it for two weeks.",
  [("Yes, she does. Hold on, please.", "Kişi sorulmadı."), ("No, I don't like reading.", "Görevli yanıtı değil."), ("It's on Monday at 5 p.m.", "Soru kitap.")],
  "'Do you have…?' → Yes, we do.", "Kitap sorusu.", "Doğru yanıt.",
  g=lambda n: arama(n, "zeynep", "ogrt_k", "ap_yatak_oda", "ap_kutuphane", "Hello. Do you have the book 'The Little Prince'?", BOS),
  cizim="Zeynep kütüphaneyi arıyor.", beceri="yanıt verme")

# 17
Q("Kibar istek", "kolay", "metin",
  "Ece calls Mr. Ateş's office and wants to talk to him.\n**Which is the most polite way to ask?**",
  "Could I speak to Mr. Ateş, please?",
  [("Give me Mr. Ateş now!", "Kaba."), ("Mr. Ateş. Where?", "Eksik/kaba."), ("I want Mr. Ateş.", "Kibar değil.")],
  "Could I… please?", "Kibarlık.", "Doğru seçenek.", g=None, beceri="kibar istek")

# 18
Q("Görsel seçenek · yer", "orta", "resim",
  "Listen to (read) Mrs. Arslan on the phone.\n\"Hello. I'd like to make an appointment with the doctor for my son. He has a terrible toothache.\"\n**Which place is she calling?**",
  "C",
  [("A", "Market randevu vermez."), ("B", "Kütüphane ilgisiz."), ("D", "Okul ilgisiz.")],
  "Doktor + randevu → hastane/klinik.", "Diş ağrısı.", "Hastane (C).",
  g=lambda n: P4(n, [dict(bg="ap_market"), dict(bg="ap_kutuphane"), dict(bg="ap_hastane"), dict(bg="ap_sinif")]),
  cizim="4 mekân: market, kütüphane, hastane, sınıf.", beceri="arama yeri çıkarma")

# 19
Q("Kibar ret · uzun şıklı", "orta", "metin",
  "Yusuf calls Kerem: \"Can you come to my house tomorrow? We can play computer games.\" Kerem has a piano lesson tomorrow.\n**Which is the best answer for Kerem?**",
  "I'd love to, but I have a piano lesson tomorrow. How about Sunday?",
  [("Yes, of course! I'll come to your house tomorrow at ten.", "Dersi var."), ("I don't like you, so I won't come.", "Kaba."),
   ("Hold on, please. Who's calling?", "Yusuf kendini tanıttı.")],
  "Kibar ret + gerekçe + öneri.", "Piyano dersi.", "Doğru yanıt.", g=None, beceri="kibar ret", uzun=True)

# 20
Q("Görselli · kapanış", "kolay", "resim",
  "Emre and Can are talking on the phone.\n**Which sentence completes the conversation?**",
  "OK. Talk to you later. Bye!",
  [("Hello! Who's calling, please?", "Açılış ifadesi."), ("Can I speak to Emre, please?", "Zaten konuşuyor."), ("Speak up, please!", "Ses sorunu yok.")],
  "Kapanış ifadesi.", "Emre gitmesi gerektiğini söylüyor.", "Kapanış.",
  g=lambda n: arama(n, "emre", "can", "ap_salon", "ap_park", "I have to go now. My mum is calling me.", BOS),
  cizim="Emre salonda, Can parkta.", beceri="görüşmeyi bitirme")

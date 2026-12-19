# E8.4.SP1 · 20 soru (konuşma anında verilen kararları ifade etme: will).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan, bg="ap_salon": sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Görselli · anlık karar", "kolay", "resim",
  "Defne calls Ali.\n**Which sentence completes the conversation?**",
  "Don't worry. I'll bring mine to your house.",
  [("I brought my book to school yesterday.", "Geçmiş; karar değil."), ("I'm going to buy a new book next year.", "Uzak plan."), ("Yes, I forget my books every day.", "İlgisiz.")],
  "Anlık karar = will.", "Defne'nin kitabı okulda.", "I'll bring…",
  g=lambda n: arama(n, "defne", "ali", "ap_yatak_oda", "ap_salon", "Oh no! I forgot my maths book at school, and we have homework!", BOS),
  cizim="Defne odasında, Ali salonda.", beceri="anlık karar bildirme")

# 2
Q("Diyalog tamamlama", "kolay", "metin",
  "**Mum:** It's really cold in here.\n**Kerem:** ______\n**Which response shows a decision made at the moment?**",
  "Oh, the window is open. I'll close it.",
  [("I closed the window last night.", "Geçmiş."), ("I'm going to visit Grandma tomorrow.", "İlgisiz plan."), ("It was hot yesterday.", "Karar yok.")],
  "Anlık karar.", "Soğuk → pencere.", "I'll close it.", g=None, beceri="anlık karar")

# 3
Q("Görsel seçenek", "orta", "resim",
  "**Mum:** We don't have any milk for breakfast.\n**Elif:** Really? I'll go out and buy some now.\n**Where will Elif go?**",
  "B",
  [("A", "Kütüphanede süt yok."), ("C", "Park ilgisiz."), ("D", "Okul ilgisiz.")],
  "Kararın içeriği.", "Süt almak → market.", "Market (B).",
  g=lambda n: P4(n, [dict(bg="ap_kutuphane"), dict(bg="ap_market"), dict(bg="ap_park"), dict(bg="ap_okul_bahce")]),
  cizim="4 mekân: kütüphane, market, park, okul.", beceri="kararı anlama")

# 4
Q("Ayırt etme", "orta", "metin",
  "**Which sentence is a decision made at the moment of speaking?**",
  "Oh, the phone is ringing. I'll answer it.",
  [("We are going to fly to Paris next week. We have the tickets.", "Önceden plan."), ("I always answer the phone politely.", "Alışkanlık."), ("She answered the phone two minutes ago.", "Geçmiş.")],
  "will = anlık karar; going to = plan.", "Telefon şimdi çalıyor.", "I'll answer it.", g=None, beceri="will / going to")

# 5
Q("Grafikli · karar", "orta", "grafik",
  "The graph shows ticket prices. Elif has only 100 liras.\n**Elif:** Hmm, I can't pay for most of these. OK, ______\n**Which sentence completes Elif's words?**",
  "I'll go to the zoo then.",
  [("I'll go to the cinema then.", "150 TL."), ("I'll go to the concert then.", "200 TL."), ("I'll go to the museum then.", "120 TL.")],
  "Grafikten karar.", "Sinema 150, müze 120, hayvanat 80, konser 200.", "Hayvanat bahçesi.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [150, 120, 80, 200], ["bilet_bos"] * 4, 220, 11, adlar=["cinema", "museum", "zoo", "concert"]),
  cizim="Bilet fiyatları (TL).", beceri="grafikten karar")

# 6
Q("Öncüllü", "zor", "metin",
  "I. \"Those bags look heavy. I'll help you.\"\nII. \"We're going to visit Rome next summer. We bought the tickets last month.\"\nIII. Waiter: \"What would you like?\" — \"Hmm… I'll have the chicken, please.\"\nIV. \"My sister is going to study medicine at university.\"\n**Which of them are decisions made at the moment of speaking?**",
  "I and III",
  [("I and II", "II önceden plan."), ("II and IV", "İkisi de plan."), ("III and IV", "IV plan.")],
  "Anlık karar / plan ayrımı.", "I ve III konuşma anında.", "I ve III.", g=None, beceri="ayırt etme")

# 7
Q("Görselli · karar", "orta", "resim",
  "Zeynep calls Can.\n**Which sentence completes the conversation?**",
  "Oh no! I'll take a taxi.",
  [("I'm going to watch it next year.", "Uyumsuz."), ("I took a taxi last week.", "Geçmiş."), ("I'll start the film at 7.", "Filmi o başlatmaz.")],
  "Acil durum → anlık karar.", "Film 7'de, saat 6.30.", "Taksiye binecek.",
  g=lambda n: arama(n, "zeynep", "can", "ap_sehir", "ap_yatak_oda", "Can, where are you? The film starts at 7, and it's 6.30 now!", BOS, n2=[("saat_6_30", 0.2, 0.55, 0.15)]),
  cizim="Zeynep şehirde, Can odasında; saat 6.30.", beceri="anlık karar")

# 8
Q("Menü · karar", "orta", "resim",
  "Defne is at a café. She has 70 liras, and she doesn't like soup. Look at the menu.\n**Waiter:** What would you like?\n**What does Defne say?**",
  "I'll have the salad, please.",
  [("I'll have the pizza, please.", "120 TL; parası yetmez."), ("I'll have the soup, please.", "Çorba sevmiyor."), ("I had a salad yesterday.", "Karar değil.")],
  "Bilgiye göre karar.", "Çorba 50, pizza 120, salata 60.", "Salata.",
  g=lambda n: ilan(n, dict(bg="ap_mutfak", nesneler=[("salata", 0.85, 0.9, 0.2)]), (0.08, 0.1, 0.62, 0.78), "MENU\nSoup .......... 50 TL\nPizza ......... 120 TL\nSalad ......... 60 TL"),
  cizim="Kafe menüsü.", beceri="karar verme")

# 9
Q("Diyalog tamamlama", "kolay", "metin",
  "**Mr. Er:** This box is very heavy.\n**Yusuf:** ______\n**Which response fits best?**",
  "Wait, I'll help you carry it.",
  [("I'm going to carry boxes every day.", "Uyumsuz."), ("I carried a box last year.", "Geçmiş."), ("Boxes are heavy.", "Karar yok.")],
  "Yardım teklifi = will.", "Ağır kutu.", "I'll help you.", g=None, beceri="teklif")

# 10
Q("Görselli · karar", "kolay", "resim",
  "Emre and his grandfather are talking on the phone.\n**What does Emre decide to do?**",
  "To go to his grandfather's house and fix the computer",
  [("To buy a new computer for his grandfather", "Tamir edecek."), ("To call a computer shop", "Kendisi gelecek."), ("To send an e-mail to his grandfather", "Bilgisayar bozuk.")],
  "I'll come and fix it.", "Yarın gelip tamir.", "Gelip tamir edecek.",
  g=lambda n: arama(n, "dede", "emre", "ap_koy", "ap_yatak_oda", "Emre, my computer isn't working again!", "Don't worry, Grandpa. I'll come and fix it tomorrow."),
  cizim="Emre odasında, dede köyde.", beceri="kararı anlama")

# 11
Q("İşaret · karar", "orta", "resim",
  "Elif and her friends wanted to swim in the pool, but they see this notice.\n**Which is the best decision for Elif?**",
  "Then we'll go to the beach and swim in the sea.",
  [("Great! We'll swim in the pool now.", "Havuz kapalı."), ("We went to the pool yesterday.", "Karar değil."), ("I'll close the pool.", "Uyumsuz.")],
  "Duruma göre yeni karar.", "Havuz kapalı.", "Denize gitmek.",
  g=lambda n: ilan(n, dict(bg="ap_sahil"), (0.15, 0.15, 0.7, 0.5), "SWIMMING POOL\nCLOSED TODAY"),
  cizim="Sahilde 'havuz kapalı' tabelası.", beceri="duruma göre karar")

# 12
Q("Uzun şıklı · teklif", "orta", "metin",
  "**Ece:** I have to finish my project tonight, but my computer isn't working.\n**Which is the best response from her brother?**",
  "Don't worry. I'll lend you my laptop, so you can finish it tonight.",
  [("I'm going to buy a computer when I'm twenty years old.", "Uzak plan."), ("I finished my project last week, and I got a high mark.", "İlgisiz."),
   ("Computers are very useful for students these days.", "Genel yorum.")],
  "Anlık teklif.", "Bilgisayar bozuk.", "Laptop ödünç.", g=None, beceri="anlık teklif", uzun=True)

# 13
Q("Görsel seçenek", "kolay", "resim",
  "**Kerem:** I'm so thirsty after the match.\n**Ece:** Sit down. I'll get you something cold to drink.\n**What will Ece get for Kerem?**",
  "B",
  [("A", "Yiyecek."), ("C", "Yiyecek."), ("D", "Yiyecek.")],
  "Kararın nesnesi.", "İçecek.", "Meyve suyu (B).",
  g=lambda n: P4(n, [dict(bg="ap_mutfak", nesneler=[("pizza", 0.5, 0.75, 0.35)]), dict(bg="ap_mutfak", nesneler=[("meyve_suyu", 0.5, 0.75, 0.4)]),
                     dict(bg="ap_mutfak", nesneler=[("kek", 0.5, 0.75, 0.35)]), dict(bg="ap_mutfak", nesneler=[("sandvic", 0.5, 0.75, 0.3)])]),
  cizim="4 panel: pizza, meyve suyu, kek, sandviç.", beceri="kararı anlama")

# 14
Q("Hata düzeltme", "orta", "metin",
  "**A:** Someone's at the door.\n**B:** I'm going to open it.\n**How should B's answer be corrected?**",
  "I'll open it.",
  [("I opened it.", "Geçmiş."), ("I open it every day.", "Alışkanlık."), ("I'm opening it tomorrow.", "Gelecek plan.")],
  "Anlık karar will ile.", "Kapı şimdi çaldı.", "I'll open it.", g=None, beceri="dilbilgisi")

# 15
Q("Grafikli · karar", "orta", "grafik",
  "The class voted for the food at the end-of-year party. The graph shows the results.\n**Teacher:** OK, everyone. ______\n**Which sentence completes the teacher's words?**",
  "Most of you want pizza, so we'll order pizza.",
  [("Most of you want cake, so we'll buy a cake.", "Kek 8 oy."), ("Nobody wants sandwiches, so we'll make sandwiches.", "Çelişkili."), ("We'll order sandwiches because they're the most popular.", "Sandviç 5 oy.")],
  "Grafiğe dayalı karar.", "Pizza 14, kek 8, sandviç 5.", "Pizza.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [14, 8, 5], ["pizza", "kek", "sandvic"], 16, 8, adlar=["pizza", "cake", "sandwiches"]),
  cizim="Parti yemeği oylaması.", beceri="grafikten karar", uzun=True)

# 16
Q("Görselli · karar", "orta", "resim",
  "Ali calls Defne about their project.\n**Which sentence completes the conversation?**",
  "I have them on my computer. I'll send them to you now.",
  [("I'm going to take photos next summer.", "Proje yarın."), ("I took a lot of photos in Paris.", "İlgisiz."), ("I'll find your photos next year.", "Zaman uyumsuz.")],
  "Sorun → anlık çözüm.", "Proje yarın; fotoğraflar kayıp.", "I'll send them.",
  g=lambda n: arama(n, "ali", "defne", "ap_salon", "ap_kutuphane", "Our project is due tomorrow, and I can't find the photos!", BOS),
  cizim="Ali salonda, Defne kütüphanede.", beceri="anlık çözüm")

# 17
Q("Görselli · teklif", "kolay", "resim",
  "Zeynep calls her friend Elif.\n**Which is the best response from Elif?**",
  "Oh, poor you! I'll bring you some soup after school.",
  [("I'm going to have a headache next week.", "Anlamsız."), ("I had a headache last year.", "İlgisiz."), ("I'll go to the party without you. Bye!", "Kaba.")],
  "Anlık iyilik teklifi.", "Zeynep hasta.", "Çorba getirecek.",
  g=lambda n: arama(n, "zeynep", "elif", "ap_yatak_oda", "ap_okul_bahce", "I can't come to school today. I've got a terrible headache.", BOS),
  cizim="Zeynep yatak odasında, Elif okul bahçesinde.", beceri="teklif")

# 18
Q("Görsel seçenek · ulaşım", "orta", "resim",
  "**Kerem:** It's 11 p.m. The last bus left an hour ago.\n**Yusuf:** Then I'll take a taxi.\n**Which picture shows Yusuf's decision?**",
  "C",
  [("A", "Otobüs gitti."), ("B", "Bisiklet seçilmedi."), ("D", "Tren seçilmedi.")],
  "Kararın içeriği.", "Taksi = sarı araba.", "Taksi (C).",
  g=lambda n: P4(n, [dict(bg="ap_sehir", nesneler=[("otobus", 0.5, 0.85, 0.4)]), dict(bg="ap_sehir", nesneler=[("bisiklet", 0.5, 0.85, 0.35)]),
                     dict(bg="ap_sehir", nesneler=[("araba_sari", 0.5, 0.85, 0.3)]), dict(bg="ap_sehir", nesneler=[("tren", 0.5, 0.85, 0.3)])]),
  cizim="4 panel: otobüs, bisiklet, sarı taksi, tren.", beceri="kararı anlama")

# 19
Q("Konuşmacı · uzun şıklı", "zor", "metin",
  "**Can:** We're going to have a picnic on Sunday. We planned it last week.\n**Elif:** Sounds fun! Who's bringing the drinks?\n**Emre:** Nobody yet? OK, I'll bring them.\n**Which statement is correct?**",
  "Emre decides to bring the drinks while they are talking.",
  [("Can decides to have a picnic while they are talking.", "Geçen hafta planlandı."), ("Elif decided to bring the drinks last week.", "Elif soruyor."),
   ("Nobody will bring drinks to the picnic on Sunday.", "Emre getirecek.")],
  "Plan ve anlık karar ayrımı.", "Emre 'I'll bring them'.", "Emre.", g=None, beceri="ayırt etme", uzun=True)

# 20
Q("Görselli · karar", "orta", "resim",
  "Emre and Can are talking on the phone.\n**Which sentence completes the conversation?**",
  "OK, I'll call your home phone right now.",
  [("I'm going to buy a phone next year.", "Uyumsuz."), ("My battery died yesterday.", "Geçmiş."), ("Hold on, I'll get Emre.", "Emre zaten konuşuyor.")],
  "Sorun → anlık karar.", "Pil bitiyor.", "Ev telefonunu arayacak.",
  g=lambda n: arama(n, "emre", "can", "ap_salon", "ap_park", "Can, my battery is dying. Call my home phone, OK?", BOS),
  cizim="Emre salonda, Can parkta.", beceri="anlık karar")

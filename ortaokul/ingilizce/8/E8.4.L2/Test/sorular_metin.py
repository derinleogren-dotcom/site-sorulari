# E8.4.L2 · 20 soru (telefon konuşmasını takip etme).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Görselli · amaç", "kolay", "resim",
  "Listen to (read) the beginning of the phone call between Elif and Can.\n**Why is Elif calling Can?**",
  "To invite him to the cinema on Saturday",
  [("To ask for his homework", "Ödev sorulmuyor."), ("To say sorry for being late", "Özür yok."), ("To learn his new phone number", "Numara sorulmuyor.")],
  "Arama amacı ilk cümlelerde.", "Cumartesi sinema daveti.", "Davet.",
  g=lambda n: arama(n, "elif", "can", "ap_salon", "ap_yatak_oda", "Hi Can! There's a new film at the cinema. Would you like to see it with me on Saturday?", "Sounds great! What time does it start?"),
  cizim="Elif salonda, Can odasında.", beceri="aramanın amacını bulma")

# 2
Q("Görsel seçenek · saat", "orta", "resim",
  "Listen to (read) the rest of the call.\n**Elif:** The first show starts at three o'clock.\n**Can:** Sorry, I have a guitar lesson at three. Is there a later show?\n**Elif:** Yes, there's one at five.\n**Can:** Perfect! Let's go to that one.\n**What time will they see the film?**",
  "A",
  [("B", "İlk seans; Can'ın dersi var."), ("C", "Konuşmada geçmiyor."), ("D", "Konuşmada geçmiyor.")],
  "Değişen plan sonda kesinleşir.", "3'te ders → 5 seansı.", "Saat 5 (A).",
  g=lambda n: P4(n, [dict(bg="ap_salon", nesneler=[("saat_5", 0.5, 0.75, 0.45)]), dict(bg="ap_salon", nesneler=[("saat_3", 0.5, 0.75, 0.45)]),
                     dict(bg="ap_salon", nesneler=[("saat_4", 0.5, 0.75, 0.45)]), dict(bg="ap_salon", nesneler=[("saat_2", 0.5, 0.75, 0.45)])]),
  cizim="4 saat: 5, 3, 4, 2.", beceri="kesinleşen saati bulma")

# 3
Q("Konuşan kişi", "orta", "metin",
  "Listen to (read) the phone call.\n**Woman:** Hello?\n**Kerem:** Hi, Mrs. Aksoy. It's Kerem. Is Yusuf there?\n**Woman:** Hi Kerem. Yes, he is. Just a moment, I'll call him.\n**Who answered the phone?**",
  "Yusuf's mother",
  [("Yusuf", "Yusuf çağrılıyor; açmadı."), ("Kerem's mother", "Arayan Kerem."), ("Yusuf's teacher", "Mrs. Aksoy evde; Yusuf'un annesi.")],
  "Hitap ve bağlamdan kişi.", "Mrs. Aksoy Yusuf'u çağırıyor.", "Yusuf'un annesi.", g=None, beceri="konuşmacıyı belirleme")

# 4
Q("Görselli · randevu", "orta", "resim",
  "Listen to (read) the call to Şifa Clinic.\n**Receptionist:** Good morning, Şifa Clinic.\n**Ali:** Hello. I'd like to make an appointment with Dr. Er for Thursday.\n**Receptionist:** I'm afraid Dr. Er isn't available on Thursday. Is Friday morning OK?\n**Ali:** Yes, that's fine.\n**When will Ali see the doctor?**",
  "On Friday morning",
  [("On Thursday morning", "Perşembe dolu."), ("On Thursday afternoon", "Perşembe hiç yok."), ("On Friday afternoon", "Sabah denildi.")],
  "Önerilen ve kabul edilen gün.", "Perşembe yok → Cuma sabah.", "Cuma sabahı.",
  g=lambda n: arama(n, "ali", "ogrt_k", "ap_salon", "ap_hastane", "I'd like to make an appointment for Thursday.", "I'm afraid the doctor isn't available on Thursday."),
  cizim="Ali evde; resepsiyonist hastanede.", beceri="ayrıntı takibi")

# 5
Q("Grafikli", "orta", "grafik",
  "The graph shows how long Emre talked on the phone last week. Listen to (read) Emre and his mother.\n**Mum:** You talked on the phone for an hour on Wednesday!\n**Emre:** No, Mum. That was on Monday. On Wednesday I talked to Ali for forty minutes.\n**On which day did Emre talk for the SHORTEST time?**",
  "Tuesday",
  [("Monday", "En uzun: 60."), ("Wednesday", "40 dk."), ("Thursday", "30 dk.")],
  "Grafik + diyalog.", "Pzt 60, Sal 20, Çar 40, Per 30.", "Salı.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [60, 20, 40, 30], ["akilli_telefon"] * 4, 70, 7, adlar=["Mon", "Tue", "Wed", "Thu"]),
  cizim="Gün gün konuşma süresi (dk).", beceri="grafik okuma")

# 6
Q("Öncüllü", "zor", "metin",
  "Listen to (read) the phone call.\n**Defne:** Hi Zeynep, are you coming to the school trip tomorrow?\n**Zeynep:** I'm not sure. I have a bad cold.\n**Defne:** Oh no! Call me in the morning and tell me, OK?\n**Zeynep:** OK, I will.\nI. Zeynep is ill.\nII. Zeynep is definitely going on the trip.\nIII. Zeynep will call Defne tomorrow morning.\n**Which of the statements are correct?**",
  "I and III",
  [("I only", "III de doğru."), ("II and III", "II yanlış: emin değil."), ("I, II and III", "II yanlış.")],
  "Diyalogdan doğrulama.", "Soğuk algınlığı; sabah arayacak.", "I ve III.", g=None, beceri="ayrıntı doğrulama")

# 7
Q("Görselli · sonraki eylem", "kolay", "resim",
  "Listen to (read) Zeynep and Defne.\n**What will Defne do tomorrow?**",
  "She will bring her science book to Zeynep.",
  [("She will buy a new science book.", "Satın alma yok."), ("She will go to school with Zeynep's book.", "Kitap Defne'nin."), ("She will call Zeynep again.", "Arama sözü yok.")],
  "'I'll bring it' = getireceğim.", "Zeynep kitabını okulda unuttu.", "Kitabı getirecek.",
  g=lambda n: arama(n, "zeynep", "defne", "ap_yatak_oda", "ap_kutuphane", "I left my science book at school. Can I borrow yours?", "Sure! I'll bring it to your house tomorrow."),
  cizim="Zeynep odasında, Defne kütüphanede.", beceri="gelecek eylemi bulma")

# 8
Q("Sıralama", "orta", "metin",
  "The lines of a phone call are mixed.\nI. Great! See you at four then.\nII. Hello, Can speaking.\nIII. Hi Can, it's Emre. Do you want to play football this afternoon?\nIV. Sure. What time?\n**Which is the correct order?**",
  "II – III – IV – I",
  [("III – II – IV – I", "Önce telefonu açan konuşur."), ("II – IV – III – I", "Saat sorusu davetten sonra."), ("II – III – I – IV", "Saat sorulmadan 'four' denmez.")],
  "Telefon görüşmesinin akışı.", "Açılış → davet → soru → kapanış.", "II – III – IV – I.", g=None, beceri="konuşma akışı")

# 9
Q("Görsel seçenek · yer", "orta", "resim",
  "Listen to (read) Kerem and Ali.\n**Kerem:** Where shall we meet?\n**Ali:** Let's meet in front of the library. I need to return some books first.\n**Kerem:** Good idea.\n**Where will they meet?**",
  "A",
  [("B", "Park önerilmedi."), ("C", "Sahil önerilmedi."), ("D", "Market önerilmedi.")],
  "Buluşma yeri ve gerekçe.", "Kitap iadesi → kütüphane.", "Kütüphane (A).",
  g=lambda n: P4(n, [dict(bg="ap_kutuphane"), dict(bg="ap_park"), dict(bg="ap_sahil"), dict(bg="ap_market")]),
  cizim="4 mekân: kütüphane, park, sahil, market.", beceri="yer bilgisini takip")

# 10
Q("Görselli · neden", "orta", "resim",
  "Listen to (read) Emre and Can's father.\n**Why will Emre call again tomorrow?**",
  "Because it is very late and Can is sleeping.",
  [("Because Can is at football practice.", "Uyuyor."), ("Because Can's phone is broken.", "Telefon bozuk değil."), ("Because Emre dialled the wrong number.", "Doğru ev.")],
  "Neden-sonuç takibi.", "Saat 11; Can uyuyor.", "Geç ve uyuyor.",
  g=lambda n: arama(n, "emre", "baba", "ap_yatak_oda", "ap_salon", "Hello, can I talk to Can, please?", "Emre, it's 11 p.m.! Can is sleeping. Call him tomorrow, please.", n2=[("saat_11", 0.2, 0.55, 0.15)]),
  cizim="Emre odasında; Can'ın babası salonda, duvarda saat 11.", beceri="neden bulma")

# 11
Q("Özet · uzun şıklı", "zor", "metin",
  "Listen to (read) the phone call.\n**Elif:** Hi Grandma! How are you?\n**Grandma:** I'm fine, dear. I'm baking a cake for your birthday on Sunday.\n**Elif:** Oh, thank you! Can I help you?\n**Grandma:** Of course. Come early on Sunday and we can decorate it together.\n**Which sentence summarises the call best?**",
  "Elif and her grandma plan to decorate a birthday cake together on Sunday.",
  [("Elif's grandma is ill, so Elif is going to bake a cake for her.", "Büyükanne iyi; pastayı o yapıyor."), ("Elif invites her grandma to a birthday party at a restaurant.", "Restoran yok."),
   ("Elif's grandma can't come to the birthday party on Sunday.", "Böyle bir bilgi yok.")],
  "Konuşmanın ana fikri.", "Pasta + Pazar + birlikte süsleme.", "Doğru özet.", g=None, beceri="özetleme", uzun=True)

# 12
Q("Tablo · görselli", "zor", "tablo",
  "Can, Elif and Emre are planning a picnic on the phone. The table shows what each of them will bring. Rows from top: Can, Elif, Emre.\n**Can:** I'll bring the football and some sandwiches.\n**Elif:** I'll bring fruit juice.\n**Emre:** I'll bring sandwiches and fruit juice.\n**Whose row in the table is WRONG?**",
  "Elif's",
  [("Can's", "Top ✓, sandviç ✓, meyve suyu ✗: doğru."), ("Emre's", "Top ✗, sandviç ✓, meyve suyu ✓: doğru."), ("Nobody's", "Elif'in satırında sandviç ✓ olmamalı.")],
  "Tablo ile konuşmayı karşılaştırma.", "Elif yalnızca meyve suyu.", "Elif.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["futbol_topu", "sandvic", "meyve_suyu"],
                    [["tik", "tik", "carpi"], ["carpi", "tik", "tik"], ["carpi", "tik", "tik"]]),
  cizim="3 kişi × top/sandviç/meyve suyu; Elif satırı hatalı.", beceri="bilgi karşılaştırma")

# 13
Q("Görselli · ayrıntı", "kolay", "resim",
  "Listen to (read) Emre and his grandmother.\n**What did Grandma give Emre?**",
  "A bike",
  [("A football", "Bahsedilmiyor."), ("A book", "Bahsedilmiyor."), ("A mobile phone", "Bahsedilmiyor.")],
  "Hediye ayrıntısı.", "'The bike is great.'", "Bisiklet.",
  g=lambda n: arama(n, "emre", "nine", "ap_okul_bahce", "ap_koy", "Thank you for the present, Grandma! The bike is great.", "Happy birthday, Emre! I'm glad you like it."),
  cizim="Emre okul bahçesinde, nine köyde.", beceri="ayrıntı")

# 14
Q("İfade anlamı", "orta", "metin",
  "Listen to (read) the call.\n**Defne:** Hello, can I speak to Ms. Yılmaz, please?\n**Secretary:** I'm afraid she's not in. She's at a meeting.\n**What does the secretary mean?**",
  "Ms. Yılmaz isn't in the office now.",
  [("Ms. Yılmaz is afraid of meetings.", "'I'm afraid' kibar üzüntü kalıbı."), ("Ms. Yılmaz will answer the phone soon.", "Toplantıda."), ("Defne has the wrong number.", "Doğru yer.")],
  "'I'm afraid…' = maalesef.", "Toplantıda.", "Ofiste değil.", g=None, beceri="kalıp ifade")

# 15
Q("Görselli · sıra", "orta", "resim",
  "Listen to (read) Defne on the phone.\n\"Tomorrow is busy for me. First, I'm going to the dentist. Then I'm going shopping with my mum. After that, I'll call you and we can study together.\"\n**What will Defne do SECOND?**",
  "Go shopping with her mother",
  [("Go to the dentist", "İlk."), ("Call her friend", "Üçüncü."), ("Study alone", "Birlikte çalışacaklar.")],
  "Sıralama sözcükleri.", "Diş → alışveriş → arama.", "Alışveriş.",
  g=lambda n: adimlar(n, ["dis", "sepet", "akilli_telefon"], adlar=("1", "2", "3")),
  cizim="Defne'nin yarınki 3 adımı.", beceri="sıra takibi")

# 16
Q("Not · hata", "zor", "resim",
  "Listen to (read) Coach Demir's call. Kerem's brother wrote a note for Kerem.\n**Coach:** Please tell Kerem that the match is on Sunday at 10 a.m., not on Saturday. And he must bring his blue shirt.\n**What is WRONG in the note?**",
  "The day of the match",
  [("The time of the match", "10 a.m. doğru."), ("The colour of the shirt", "Mavi doğru."), ("The name of the caller", "Coach Demir doğru.")],
  "Dinlenen ile not karşılaştırılır.", "Notta Saturday yazıyor.", "Gün.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("futbol_topu", 0.85, 0.9, 0.2)]), (0.08, 0.1, 0.62, 0.78),
                   "MESSAGE for Kerem\nFrom: Coach Demir\nMatch: Saturday, 10 a.m.\nBring: blue shirt"),
  cizim="Kerem için not; gün yanlış.", beceri="bilgi karşılaştırma")

# 17
Q("Duygu çıkarımı", "orta", "metin",
  "Listen to (read) the call.\n**Ece:** Guess what! I passed the exam and I got the highest mark in the class!\n**Yusuf:** Wow! Well done!\n**How does Ece feel?**",
  "Happy and proud",
  [("Bored and tired", "Heyecanlı."), ("Angry and upset", "Olumsuz yok."), ("Worried and nervous", "Sınav geçti.")],
  "Duygu ipuçları.", "En yüksek not.", "Mutlu ve gururlu.", g=None, beceri="duygu çıkarma")

# 18
Q("Görsel seçenek · ulaşım", "orta", "resim",
  "Listen to (read) Can and Emre.\n**Can:** How are we going to the stadium? By bus?\n**Emre:** No, the buses are always full on match days. My dad can drive us.\n**How will they go to the stadium?**",
  "B",
  [("A", "Otobüs reddedildi."), ("C", "Bisiklet konuşulmadı."), ("D", "Okul servisi konuşulmadı.")],
  "Reddedilen ve kabul edilen seçenek.", "Otobüs dolu → baba arabayla.", "Araba (B).",
  g=lambda n: P4(n, [dict(bg="ap_sehir", nesneler=[("otobus", 0.5, 0.85, 0.4)]), dict(bg="ap_sehir", nesneler=[("araba_mavi", 0.5, 0.85, 0.3)]),
                     dict(bg="ap_sehir", nesneler=[("bisiklet", 0.5, 0.85, 0.35)]), dict(bg="ap_sehir", nesneler=[("okul_servisi", 0.5, 0.85, 0.4)])]),
  cizim="4 panel: otobüs, araba, bisiklet, servis.", beceri="karar takibi")

# 19
Q("Neden · uzun şıklı", "orta", "metin",
  "Listen to (read) the call.\n**Kerem:** Elif, are you coming to my party tonight?\n**Elif:** I really want to, but my cousins are visiting us from Ankara, and my mum wants me to stay at home.\n**Why can't Elif go to the party?**",
  "Her relatives are visiting, so she has to stay at home.",
  [("She doesn't like parties, so she wants to stay at home.", "'I really want to' diyor."), ("She is travelling to Ankara to visit her cousins.", "Kuzenler geliyor; o gitmiyor."),
   ("Her mother is ill, so she must look after her.", "Hastalık yok.")],
  "Neden takibi.", "Kuzenler geliyor.", "Doğru gerekçe.", g=None, beceri="neden bulma", uzun=True)

# 20
Q("Grafikli · sonuç", "zor", "grafik",
  "Defne called her classmates and asked where they want to go on the class trip. The chart shows the results. Listen to (read) Defne and the teacher.\n**Teacher:** So, where do most students want to go?\n**Defne:** Half of the class chose the same place, and only a few chose the science centre.\n**Where will the class most probably go?**",
  "The zoo",
  [("The science centre", "En küçük dilim (20%)."), ("The park", "30%."), ("The cinema", "Grafikte yok.")],
  "Grafik + 'half of the class'.", "Hayvanat bahçesi 50%, park 30%, bilim merkezi 20%.", "Hayvanat bahçesi.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["aslan", "sonbahar_agaci", "teleskop"]),
  cizim="Gezi tercihleri pasta grafiği: aslan, ağaç, teleskop.", beceri="grafik + dinleme")

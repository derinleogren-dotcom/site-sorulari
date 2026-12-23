# E8.5.R2 · 20 soru (internet hakkında çeşitli metinlerde özel bilgi bulma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Fiyat listesi", "kolay", "resim",
  "Look at the price list of an Internet café.\n**How much does Can pay for two hours?**",
  "35 TL",
  [("20 TL", "1 saat."), ("40 TL", "2×20 değil; paket fiyat."), ("50 TL", "3 saat.")],
  "Tablodan bilgi.", "2 saat = 35 TL.", "35 TL.",
  g=lambda n: ilan(n, dict(bg="ap_sehir", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.08, 0.08, 0.64, 0.84),
                   "NET CAFÉ PRICES\n1 hour .......... 20 TL\n2 hours ......... 35 TL\n3 hours ......... 50 TL\nPrinting ........ 2 TL a page"),
  cizim="İnternet kafe fiyatları.", beceri="bilgi tarama")

# 2
Q("Tarih", "kolay", "metin",
  "\"Ray Tomlinson sent the first e-mail in 1971. He chose the @ symbol for e-mail addresses. Today, people send more than 300 billion e-mails every day.\"\n**When was the first e-mail sent?**",
  "In 1971",
  [("In 1991", "İlk web sitesi (metinde yok)."), ("In 2001", "Metinde yok."), ("In 1917", "Rakamlar karışık.")],
  "Özel bilgi.", "1971.", "1971.", g=None, beceri="bilgi tarama")

# 3
Q("Mesaj · bilgi", "kolay", "resim",
  "Read Elif and her aunt's messages.\n**What is the Wi-Fi password?**",
  "sun2025",
  [("SunnyHouse", "Ağ adı."), ("2025sun", "Ters."), ("Elif2025", "Yok.")],
  "Mesajdan bilgi.", "Ağ adı ≠ şifre.", "sun2025.",
  g=lambda n: sohbet_genis(n, "elif", "anne", [("sol", "Hi Aunt Selma! What's your Wi-Fi password?"), ("sag", "The network is 'SunnyHouse' and the password is 'sun2025'."), ("sol", "Thanks! It works!")]),
  cizim="Elif–teyze mesajı.", beceri="bilgi tarama")

# 4
Q("Grafikli · bilgi", "orta", "grafik",
  "The graph shows how many people downloaded the 'StudyBuddy' app each month (in thousands).\n**In which month did 400 thousand people download the app?**",
  "March",
  [("January", "100 bin."), ("February", "250 bin."), ("April", "300 bin.")],
  "Grafikten özel bilgi.", "Oca 100, Şub 250, Mar 400, Nis 300.", "Mart.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [100, 250, 400, 300], ["akilli_telefon"] * 4, 450, 9, adlar=["Jan", "Feb", "Mar", "Apr"]),
  cizim="Aylık indirme sayısı.", beceri="grafik okuma")

# 5
Q("Tablo · bilgi", "orta", "tablo",
  "The table shows the online courses three friends take (book = English, guitar = guitar, camera = photography). Rows from top: Can, Elif, Emre.\n**Who takes BOTH the guitar and the photography course?**",
  "Emre",
  [("Can", "Can fotoğraf almıyor."), ("Elif", "Elif gitar almıyor."), ("All of them", "Yalnızca Emre.")],
  "Tablo tarama.", "Emre: gitar ✓, fotoğraf ✓.", "Emre.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["kitap_acik", "gitar", "kamera"],
                    [["tik", "tik", "carpi"], ["tik", "carpi", "tik"], ["carpi", "tik", "tik"]]),
  cizim="3 kişi × İngilizce/gitar/fotoğraf.", beceri="tablo tarama")

# 6
Q("Öncüllü", "zor", "metin",
  "\"The school's new online library opens on 1 March. Students can borrow up to five e-books at a time for two weeks. They need their student number to log in.\"\nI. The opening date of the online library\nII. How many e-books students can borrow\nIII. The price of each e-book\n**Which information is given in the text?**",
  "I and II",
  [("I only", "II de var."), ("II and III", "Fiyat yok."), ("I, II and III", "Fiyat yok.")],
  "Verilen bilgi.", "Tarih, 5 kitap; fiyat yok.", "I ve II.", g=None, beceri="bilgi tarama")

# 7
Q("Afiş · yer", "orta", "resim",
  "Look at the poster.\n**Where will the event take place?**",
  "At the Science Centre",
  [("At the City Library", "Yok."), ("At school", "Yok."), ("Online only", "Yer belirtilmiş.")],
  "Afişten bilgi.", "Place: Science Centre.", "Bilim Merkezi.",
  g=lambda n: ilan(n, dict(bg="ap_sehir", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.06, 0.06, 0.66, 0.88),
                   "CODING DAY FOR KIDS\nDate: 12 April\nTime: 10 a.m. – 4 p.m.\nPlace: Science Centre\nAge: 10–15\nFree!"),
  cizim="Kodlama günü afişi.", beceri="bilgi tarama")

# 8
Q("Ekran mesajı", "orta", "resim",
  "Look at the message on Emre's screen.\n**What should Emre do first?**",
  "Check his Wi-Fi connection",
  [("Buy a new computer", "İstenmiyor."), ("Change his password", "İstenmiyor."), ("Download a game", "İlgisiz.")],
  "Ekrandan bilgi.", "'Check your Wi-Fi'.", "Wi-Fi kontrolü.",
  g=lambda n: bilgisayarda(n, "emre", "ap_yatak_oda", "NO INTERNET CONNECTION. Please check your Wi-Fi and try again."),
  cizim="Emre bilgisayar başında; hata mesajı.", beceri="bilgi tarama")

# 9
Q("İstatistik", "orta", "metin",
  "\"A new survey shows that teenagers in Türkiye spend about 6 hours online every day. Adults spend about 4 hours. Children under 10 spend about 2 hours.\"\n**How long do ADULTS spend online every day?**",
  "About four hours",
  [("About six hours", "Gençler."), ("About two hours", "10 yaş altı."), ("About ten hours", "Yok.")],
  "Özel bilgi.", "Yetişkin 4.", "Dört saat.", g=None, beceri="bilgi tarama")

# 10
Q("Mesaj · tarih", "orta", "resim",
  "Read the messages from an online shop.\n**When will Ali's package arrive?**",
  "On Friday",
  [("On Monday", "Sipariş günü."), ("On Wednesday", "Kargoya veriliş."), ("On Sunday", "Yok.")],
  "Mesajdan bilgi.", "Teslimat Cuma.", "Cuma.",
  g=lambda n: sohbet_genis(n, "ali", "ogrt_k", [("sol", "Hello, I ordered headphones on Monday. Where are they?"), ("sag", "We sent them on Wednesday. They will arrive on Friday."), ("sol", "Great, thank you!")]),
  cizim="Ali–mağaza mesajı.", beceri="bilgi tarama")

# 11
Q("Doğru bilgi · uzun şıklı", "zor", "metin",
  "\"Wikipedia started in 2001. Anyone can write or change its articles. Today, it has more than 60 million articles in over 300 languages. It is free and has no advertisements.\"\n**Which of the following is TRUE according to the text?**",
  "Wikipedia has articles in more than 300 languages.",
  [("Wikipedia started in 2010, and only experts can write articles.", "2001; herkes yazabilir."), ("You have to pay to read Wikipedia articles.", "Ücretsiz."),
   ("Wikipedia shows a lot of advertisements to its users.", "Reklam yok.")],
  "Doğru bilgi.", "300+ dil.", "Doğru seçenek.", g=None, beceri="bilgi doğrulama", uzun=True)

# 12
Q("Grafikli · yüzde", "orta", "grafik",
  "The chart shows what students in Kerem's school use the Internet for (book = homework, ball = games, phone = music).\n**What percentage of students use it for MUSIC?**",
  "15%",
  [("50%", "Ödev."), ("35%", "Oyun."), ("100%", "Tümü.")],
  "Grafikten yüzde.", "Ödev 50, oyun 35, müzik 15.", "15%.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 35, 15], ["kitap_acik", "top_oyuncak", "akilli_telefon"]),
  cizim="İnternet kullanım amaçları pasta.", beceri="yüzde okuma")

# 13
Q("Sayı", "orta", "metin",
  "\"Our school's online science club started last year with 12 members. This year, 18 more students joined, so now we have 30 members.\"\n**How many students joined this year?**",
  "Eighteen",
  [("Twelve", "Başlangıç."), ("Thirty", "Toplam."), ("Six", "Yok.")],
  "Sayısal bilgi.", "12 + 18 = 30.", "On sekiz.", g=None, beceri="bilgi tarama")

# 14
Q("Görselli · saat", "orta", "resim",
  "Defne calls the library.\n**When does the computer room close on Saturdays?**",
  "At 2 p.m.",
  [("At 6 p.m.", "Hafta içi."), ("At 9 a.m.", "Açılış."), ("At 10 a.m.", "Cumartesi açılış.")],
  "Konuşmadan bilgi.", "Cmt 10–2.", "Saat 2.",
  g=lambda n: arama(n, "defne", "ogrt_k", "ap_salon", "ap_kutuphane", "When is the computer room open?", "From 9 a.m. to 6 p.m. on weekdays, and from 10 a.m. to 2 p.m. on Saturdays."),
  cizim="Defne kütüphaneyi arıyor.", beceri="bilgi tarama")

# 15
Q("Kurallar · uygulama", "zor", "resim",
  "Read the password rules on the screen.\n**Which password follows ALL the rules?**",
  "Moon2026",
  [("moon2026", "Büyük harf yok."), ("Moonlight", "Sayı yok."), ("Mo26", "8 karakterden kısa.")],
  "Kurallara göre seçim.", "8+ karakter, büyük harf, sayı.", "Moon2026.",
  g=lambda n: bilgisayarda(n, "kerem", "ap_yatak_oda", "PASSWORD RULES: at least 8 characters / at least ONE capital letter / at least ONE number"),
  cizim="Kerem; ekranda şifre kuralları.", beceri="bilgi uygulama")

# 16
Q("Görsel seçenek · ödül", "kolay", "resim",
  "Read the advertisement.\n\"Join our online reading competition and win a free E-READER! Read ten e-books before June.\"\n**Which picture shows the prize?**",
  "D",
  [("A", "Bisiklet değil."), ("B", "Top değil."), ("C", "Gitar değil.")],
  "Ödül bilgisi.", "E-okuyucu.", "E-okuyucu (D).",
  g=lambda n: P4(n, [dict(bg="ap_salon", nesneler=[("bisiklet", 0.5, 0.8, 0.35)]), dict(bg="ap_salon", nesneler=[("futbol_topu", 0.5, 0.75, 0.25)]),
                     dict(bg="ap_salon", nesneler=[("gitar", 0.5, 0.85, 0.45)]), dict(bg="ap_salon", nesneler=[("e_kitap", 0.5, 0.75, 0.35)])]),
  cizim="4 panel: bisiklet, top, gitar, tablet.", beceri="bilgi tarama")

# 17
Q("E-posta · gönderen", "orta", "metin",
  "From: zeynep.yildiz@mail.com\nTo: class8b@school.com\nSubject: Science project\n\"Hi everyone! Don't forget: we must upload our science projects to the school website by Thursday. — Zeynep\"\n**What must the students do by Thursday?**",
  "Upload their science projects",
  [("Send Zeynep an e-mail", "İstenmiyor."), ("Buy a new computer", "Yok."), ("Visit the science museum", "Yok.")],
  "E-postadan bilgi.", "Proje yükleme.", "Yükleme.", g=None, beceri="bilgi tarama")

# 18
Q("Uygulama bilgisi", "orta", "resim",
  "Look at the information about the 'WordFun' app.\n**How much does the app cost?**",
  "It's free.",
  [("It's 4.5 TL.", "Puan."), ("It's 50 TL.", "Boyut (MB)."), ("It's 10 TL.", "Yaş sınırı.")],
  "Tarama: fiyat.", "Price: FREE.", "Ücretsiz.",
  g=lambda n: ilan(n, dict(bg="ap_salon", nesneler=[("akilli_telefon", 0.86, 0.9, 0.35)]), (0.08, 0.08, 0.64, 0.84),
                   "WordFun - English Games\nRating: 4.5 / 5\nSize: 50 MB\nAge: 10+\nPrice: FREE"),
  cizim="Uygulama bilgi kartı.", beceri="bilgi tarama")

# 19
Q("Verilmeyen bilgi · uzun şıklı", "zor", "metin",
  "\"Our town's free Wi-Fi is now available in the main square and the city park. It works from 7 a.m. to 11 p.m. You need to sign up with your phone number.\"\n**Which question CANNOT be answered from the text?**",
  "How fast is the free Wi-Fi in the main square?",
  [("Where is the free Wi-Fi available in the town?", "Meydan ve park."), ("What time does the free Wi-Fi stop working?", "23.00."),
   ("What do people need to sign up for the free Wi-Fi?", "Telefon numarası.")],
  "Metinde olmayan bilgi.", "Hız yok.", "Hız sorusu.", g=None, beceri="bilgi tarama", uzun=True)

# 20
Q("Ekran · saat", "orta", "resim",
  "Look at the reminder on Ece's screen.\n**What time does Ece's video call with Grandma start?**",
  "At 7.30 p.m.",
  [("At 7.20 p.m.", "Şimdiki saat."), ("At 10 p.m.", "Yok."), ("At 8 p.m.", "Yok.")],
  "Ekrandan bilgi.", "Başlangıç 7.30.", "7.30.",
  g=lambda n: bilgisayarda(n, "ece", "ap_salon", "REMINDER (7.20 p.m.): Your video call with Grandma starts in 10 minutes, at 7.30 p.m."),
  cizim="Ece; ekranda hatırlatma.", beceri="bilgi tarama")

# E8.5.L2 · 20 soru (internetle ilgili ifade ve sözcükler).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])

# 1
Q("Görselli · sözcük", "kolay", "resim",
  "Listen to (read) Can.\n**Which word completes what Can says?**",
  "password",
  [("keyboard", "Klavye unutulmaz."), ("screen", "Ekranla giriş yapılmaz."), ("website", "Site değil, şifre.")],
  "Hesaba giriş = şifre.", "E-postalarını açamıyor.", "password.",
  g=lambda n: bilgisayarda(n, "can", "ap_yatak_oda", "Oh no! I can't open my e-mails. I forgot my ______ again!"),
  cizim="Can bilgisayar başında.", beceri="sözcük")

# 2
Q("Görsel seçenek", "kolay", "resim",
  "Listen to (read) Elif.\n\"Turn on your camera, Grandma! I want to see you during our video call.\"\n**Which picture shows the thing Elif wants Grandma to turn on?**",
  "C",
  [("A", "Telefonun kendisi."), ("B", "Bilgisayar."), ("D", "E-kitap.")],
  "Sözcük-görsel.", "camera.", "Kamera (C).",
  g=lambda n: P4(n, [dict(bg="ap_salon", nesneler=[("akilli_telefon", 0.5, 0.75, 0.4)]), dict(bg="ap_salon", nesneler=[("bilgisayar", 0.5, 0.75, 0.4)]),
                     dict(bg="ap_salon", nesneler=[("kamera", 0.5, 0.75, 0.3)]), dict(bg="ap_salon", nesneler=[("e_kitap", 0.5, 0.75, 0.35)])]),
  cizim="4 panel: telefon, bilgisayar, kamera, e-kitap.", beceri="sözcük-görsel")

# 3
Q("Anlam", "kolay", "metin",
  "Listen to (read) Kerem.\n\"I download songs from the Internet and listen to them on the bus.\"\n**What does 'download' mean?**",
  "to copy something from the Internet to your device",
  [("to send something to the Internet", "Bu upload."), ("to delete a file", "Silmek değil."), ("to turn off a computer", "Kapatmak değil.")],
  "download = indirmek.", "Şarkıları cihaza alıyor.", "Doğru tanım.", g=None, beceri="sözcük anlamı")

# 4
Q("Görselli · sorun", "orta", "resim",
  "Listen to (read) Ali and Defne.\n**What is Ali's problem?**",
  "His Internet connection is very slow.",
  [("He forgot his password.", "Şifre yok."), ("His keyboard is broken.", "Klavye yok."), ("He can't find Defne's e-mail address.", "Adres yok.")],
  "'Connection' anahtar sözcük.", "Video yüklenmiyor.", "Yavaş bağlantı.",
  g=lambda n: arama(n, "ali", "defne", "ap_yatak_oda", "ap_salon", "My Internet connection is so slow today. The video won't load!", "Turn off the modem and turn it on again."),
  cizim="Ali odasında, Defne salonda.", beceri="sözcük + bağlam")

# 5
Q("Grafikli · sözcük", "orta", "grafik",
  "The graph shows the websites students in Emre's class use. One label is missing (?).\nListen to (read) Emre: \"Most of us use this to find information quickly. We type a few words, and it shows us many websites.\"\n**Which word is the missing label?**",
  "search engine",
  [("online shop", "Etikette var; bilgi aramaz."), ("video site", "Etikette var."), ("social media", "Etikette var.")],
  "Tanımdan sözcük.", "Arama → search engine.", "search engine.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [16, 8, 6, 3], ["bilgisayar", "kamera", "akilli_telefon", "sepet"], 18, 6, adlar=["?", "video site", "social media", "online shop"]),
  cizim="Kullanılan site türleri; ilk etiket '?'.", beceri="tanım-sözcük")

# 6
Q("Öncüllü", "orta", "metin",
  "I. log in\nII. password\nIII. virus\nIV. sandwich\n**Which of the words are related to computers and the Internet?**",
  "I, II and III",
  [("I and IV", "IV yiyecek."), ("II and IV", "IV yiyecek."), ("III and IV", "IV yiyecek.")],
  "Sözcük alanı.", "sandwich ilgisiz.", "I, II, III.", g=None, beceri="sözcük alanı")

# 7
Q("Mesaj · sözcük", "orta", "resim",
  "Listen to (read) Zeynep and Emre's messages.\n**What does 'comment' mean here?**",
  "a short message you write under a post",
  [("a photo you take with your phone", "Fotoğraf değil."), ("a game you play online", "Oyun değil."), ("a password for your account", "Şifre değil.")],
  "Bağlamda anlam.", "Gönderinin altına yazmak.", "Yorum.",
  g=lambda n: sohbet_genis(n, "zeynep", "emre", [("sol", "Did you see my new post about the school trip?"), ("sag", "Yes! I loved the photos. I left a comment under it."), ("sol", "Thanks! I'll read it now.")]),
  cizim="Zeynep–Emre mesajı.", beceri="bağlamda anlam")

# 8
Q("Tanım", "orta", "metin",
  "Listen to (read) the IT teacher.\n\"It is a bad program. It can get into your computer through e-mails and damage your files.\"\n**What is the teacher talking about?**",
  "a virus",
  [("a keyboard", "Donanım."), ("a website", "Zararlı program değil."), ("a search engine", "Arama aracı.")],
  "Tanımdan sözcük.", "Zarar veren program.", "virus.", g=None, beceri="tanım")

# 9
Q("Görselli · ekran", "orta", "resim",
  "Look at Defne's computer screen. Listen to (read) the message on it.\n**What is happening?**",
  "Defne is sending her project file to the Internet.",
  [("Defne is deleting her project.", "Silinmiyor."), ("Defne is downloading a game.", "Yükleme; oyun değil."), ("Defne's computer has a virus.", "Virüs yok.")],
  "upload = internete göndermek.", "%80 yüklendi.", "Dosya gönderiliyor.",
  g=lambda n: bilgisayarda(n, "defne", "ap_kutuphane", "Uploading 'Science Project.pdf' … 80% complete. Please don't close this page."),
  cizim="Defne kütüphanede; ekran mesajı.", beceri="sözcük anlamı")

# 10
Q("Ekran · ifade", "orta", "resim",
  "Ece can't remember her password. Look at the login page.\n**What should she click?**",
  "Forgot your password?",
  [("LOG IN", "Şifre olmadan giremez."), ("Username", "Kullanıcı adı alanı."), ("Sign out", "Ekranda yok; çıkış.")],
  "Ekrandaki ifadeler.", "Şifre unutuldu.", "Forgot your password?",
  g=lambda n: ilan(n, dict(bg="ap_yatak_oda", nesneler=[("bilgisayar", 0.86, 0.92, 0.3)]), (0.08, 0.08, 0.64, 0.84),
                   "SCHOOL WEBSITE\nUsername: ________\nPassword: ________\n[ LOG IN ]\nForgot your password?"),
  cizim="Giriş ekranı.", beceri="ekran ifadeleri")

# 11
Q("Zıt anlam", "kolay", "metin",
  "\"My brother is always online. He chats with his friends all day.\"\n**What is the opposite of 'online'?**",
  "offline",
  [("download", "Zıt değil."), ("upload", "Zıt değil."), ("website", "Zıt değil.")],
  "Zıt anlam.", "online ↔ offline.", "offline.", g=None, beceri="zıt anlam")

# 12
Q("Tablo · sözcük", "zor", "tablo",
  "The table shows how three friends contact others online (phone = chat, camera = video call, letter = e-mail). Rows from top: Can, Elif, Emre.\nListen to (read): \"I send e-mails, but I never make video calls.\"\n**Who is speaking?**",
  "Emre",
  [("Can", "Can görüntülü arama yapıyor."), ("Elif", "Elif e-posta göndermiyor."), ("Nobody", "Emre'nin satırı uyuyor.")],
  "Tablo + sözcük.", "Emre: e-posta ✓, video ✗.", "Emre.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["akilli_telefon", "kamera", "mektup"],
                    [["tik", "tik", "tik"], ["tik", "tik", "carpi"], ["tik", "carpi", "tik"]]),
  cizim="3 kişi × sohbet/video/e-posta.", beceri="eşleme")

# 13
Q("Eşdizim", "orta", "metin",
  "\"On rainy days, I stay at home and surf the ______ for hours.\"\n**Which word completes the sentence?**",
  "Internet",
  [("keyboard", "Eşdizim değil."), ("password", "Eşdizim değil."), ("screen", "Eşdizim değil.")],
  "surf the Internet.", "Eşdizim.", "Internet.", g=None, beceri="eşdizim")

# 14
Q("Görselli · sözcük", "orta", "resim",
  "Listen to (read) the phone call between Kerem and his teacher.\n**What does 'attachment' mean here?**",
  "a file that you send with an e-mail",
  [("a photo on a wall", "Duvar fotoğrafı değil."), ("a phone number", "Numara değil."), ("a new computer", "Bilgisayar değil.")],
  "Bağlamda anlam.", "E-postaya eklenen dosya.", "Ek.",
  g=lambda n: arama(n, "kerem", "ogrt_k", "ap_yatak_oda", "ap_sinif", "Where should I send my homework?", "Send it to my e-mail address as an attachment, please."),
  cizim="Kerem odasında; öğretmen sınıfta.", beceri="bağlamda anlam")

# 15
Q("Grafikli · ifade", "orta", "grafik",
  "The chart shows how Ali spends his time online (camera = watching videos, ball = playing games, phone = chatting).\n**Which sentence is correct?**",
  "Ali spends most of his online time watching videos.",
  [("Ali spends most of his online time chatting.", "20%."), ("Ali never plays online games.", "30%."), ("Ali spends the same time on games and videos.", "30 ve 50.")],
  "Grafik + ifade.", "Video 50, oyun 30, sohbet 20.", "Videolar.",
  g=lambda n: grafik_pasta(f"{n:02d}", [50, 30, 20], ["kamera", "top_oyuncak", "akilli_telefon"]),
  cizim="Ali'nin çevrimiçi zamanı.", beceri="ifade")

# 16
Q("Görselli · ifade", "zor", "resim",
  "Listen to (read) Yusuf.\n**Which of the following is 'personal information' in Yusuf's words?**",
  "his home address",
  [("the name of the game", "Kişisel değil."), ("the website", "Kişisel değil."), ("the colour of his computer", "Kişisel bilgi değil.")],
  "personal information = kişisel bilgi.", "Ev adresi.", "Adres.",
  g=lambda n: bilgisayarda(n, "yusuf", "ap_salon", "This game website asks for my home address. I don't want to share my personal information with strangers!"),
  cizim="Yusuf bilgisayar başında.", beceri="ifade anlamı")

# 17
Q("Öbek fiil", "orta", "metin",
  "Listen to (read) the librarian.\n\"When you finish using the library computers, please log out of your account.\"\n**What does 'log out' mean?**",
  "to leave your account so that others can't use it",
  [("to make a new account", "Bu sign up."), ("to turn on the computer", "Açmak değil."), ("to write a long e-mail", "İlgisiz.")],
  "Öbek fiil.", "Hesaptan çıkmak.", "Doğru tanım.", g=None, beceri="öbek fiil")

# 18
Q("Görsel seçenek", "orta", "resim",
  "Listen to (read) Mrs. Aksoy.\n\"I put the shoes in my online shopping cart, but I didn't pay for them yet.\"\n**Which picture shows the meaning of 'shopping cart'?**",
  "A",
  [("B", "Bisiklet."), ("C", "Pasta."), ("D", "Radyo.")],
  "Sözcük-görsel.", "Alışveriş sepeti.", "Sepet (A).",
  g=lambda n: P4(n, [dict(bg="ap_market", nesneler=[("sepet", 0.5, 0.8, 0.35)]), dict(bg="ap_sehir", nesneler=[("bisiklet", 0.5, 0.85, 0.35)]),
                     dict(bg="ap_mutfak", nesneler=[("kek", 0.5, 0.75, 0.3)]), dict(bg="ap_salon", nesneler=[("radyo", 0.5, 0.75, 0.3)])]),
  cizim="4 panel: sepet, bisiklet, pasta, radyo.", beceri="sözcük-görsel")

# 19
Q("Bağlamda anlam · uzun şıklı", "zor", "metin",
  "Listen to (read) Can's father.\n\"My computer was very slow, so I installed the new update last night. Now it works much faster, and it's safer too.\"\n**What does 'update' mean here?**",
  "a new version of a program that makes it better",
  [("an old computer that doesn't work anymore", "Tersine; iyileştirme."), ("a website where you can buy cheap computers", "Satış yok."),
   ("a game that you play with your friends online", "Oyun değil.")],
  "Bağlamdan anlam.", "Daha hızlı ve güvenli.", "Güncelleme.", g=None, beceri="bağlamda anlam", uzun=True)

# 20
Q("Mesaj · sözcük", "orta", "resim",
  "Listen to (read) Elif and Can's messages.\n**Why didn't Elif answer Can's messages?**",
  "She wasn't connected to the Internet all day.",
  [("She was angry with Can.", "Özür diliyor."), ("She forgot her password.", "Şifre yok."), ("Her computer had a virus.", "Virüs yok.")],
  "offline = bağlı değil.", "Köyde Wi-Fi yok.", "Çevrimdışıydı.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "Elif! Why didn't you answer my messages?"), ("sag", "Sorry! I was offline all day. There's no Wi-Fi in my grandma's village.")]),
  cizim="Can–Elif mesajı.", beceri="sözcük anlamı")

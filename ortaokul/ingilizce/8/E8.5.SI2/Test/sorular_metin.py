# E8.5.SI2 · 20 soru (internet hakkında bilgi alışverişi).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Mesaj · bilgi verme", "kolay", "resim",
  "Read Can and Defne's conversation.\n**Which line completes it?**",
  "Never share your password with anyone.",
  [("Share your password with all your friends.", "Güvensiz."), ("I don't have a computer.", "Soruya yanıt değil."), ("The Internet is very fast.", "Güvenlik bilgisi değil.")],
  "Güvenlik önerisi.", "Soru: güvenli kalmanın yolu.", "Doğru satır.",
  g=lambda n: sohbet_genis(n, "can", "defne", [("sol", "What's the best way to stay safe online?"), ("sag", "......"), ("sol", "Good advice! Thanks.")]),
  cizim="Can–Defne mesajı.", beceri="bilgi verme")

# 2
Q("Görselli · bilgi", "orta", "resim",
  "Defne asks Ali a question on the phone.\n**Which is the best answer for Ali?**",
  "No, it isn't. Some websites have viruses.",
  [("Yes, every website is safe.", "Yanlış bilgi."), ("I downloaded a song yesterday.", "Soruya yanıt değil."), ("My computer is new.", "İlgisiz.")],
  "Doğru ve gerekçeli bilgi.", "Virüs riski.", "Güvenli değil.",
  g=lambda n: arama(n, "defne", "ali", "ap_salon", "ap_yatak_oda", "Is it safe to download games from any website?", BOS),
  cizim="Defne salonda, Ali odasında.", beceri="bilgi verme")

# 3
Q("Ayırt etme", "orta", "metin",
  "Elif and Kerem are talking about the good and bad sides of the Internet.\n**Which sentence is about a DISADVANTAGE of the Internet?**",
  "Some people spend too much time online and don't sleep enough.",
  [("We can find information quickly.", "Avantaj."), ("We can talk to friends in other countries.", "Avantaj."), ("We can learn new languages for free.", "Avantaj.")],
  "Avantaj / dezavantaj.", "Uykusuzluk.", "Dezavantaj.", g=None, beceri="ayırt etme")

# 4
Q("Grafikli · bilgi", "orta", "grafik",
  "The graph shows the percentage of students in each grade with a social media account.\n**Teacher:** How many 8th graders have an account?\n**Which answer is correct?**",
  "Seventy percent of them do.",
  [("Fifty percent of them do.", "7. sınıf."), ("Thirty-five percent of them do.", "6. sınıf."), ("Twenty percent of them do.", "5. sınıf.")],
  "Grafikten bilgi verme.", "5: 20, 6: 35, 7: 50, 8: 70.", "70%.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [20, 35, 50, 70], ["akilli_telefon"] * 4, 80, 8, adlar=["5th", "6th", "7th", "8th"]),
  cizim="Sınıflara göre sosyal medya hesabı (%).", beceri="grafikten bilgi")

# 5
Q("Tablo · bilgi", "orta", "tablo",
  "The table shows which devices three friends use to go online (phone, computer, e-reader). Rows from top: Can, Elif, Emre.\n**Can:** Which devices does Elif use to go online?\n**Which answer is correct?**",
  "She uses a phone and an e-reader, but not a computer.",
  [("She only uses a computer.", "Bilgisayar ✗."), ("She uses all three devices.", "Bilgisayar ✗."), ("She uses a computer and a phone.", "Bilgisayar ✗.")],
  "Tablodan bilgi.", "Elif: telefon ✓, bilgisayar ✗, e-okuyucu ✓.", "Doğru yanıt.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["akilli_telefon", "bilgisayar", "e_kitap"],
                    [["tik", "tik", "carpi"], ["tik", "carpi", "tik"], ["carpi", "tik", "tik"]]),
  cizim="3 kişi × telefon/bilgisayar/e-okuyucu.", beceri="tablodan bilgi")

# 6
Q("Öncüllü", "orta", "metin",
  "Yusuf is giving tips about online safety to his little brother.\nI. Use strong passwords with letters and numbers.\nII. Click on every link that a stranger sends you.\nIII. Tell an adult if a stranger sends you messages.\n**Which tips are good?**",
  "I and III",
  [("I and II", "II tehlikeli."), ("II only", "Tehlikeli."), ("II and III", "II tehlikeli.")],
  "Doğru bilgi.", "Yabancı linkine tıklanmaz.", "I ve III.", g=None, beceri="bilgi değerlendirme")

# 7
Q("Görselli · bilgi", "kolay", "resim",
  "Listen to (read) Ece.\n**What information does Ece give?**",
  "The year the first website was made",
  [("The name of her favourite website", "Söylemiyor."), ("How to make a website", "Anlatmıyor."), ("The price of the Internet", "Fiyat yok.")],
  "Verilen bilgi.", "1991.", "İlk sitenin yılı.",
  g=lambda n: bilgisayarda(n, "ece", "ap_kutuphane", "Did you know? The first website was made in 1991. Today there are more than a billion websites!"),
  cizim="Ece kütüphanede bilgisayar başında.", beceri="bilgi alışverişi")

# 8
Q("İnfografik", "orta", "resim",
  "Look at the poster in the IT class.\n**Which sentence is TRUE according to the poster?**",
  "Watching videos is the most popular online activity.",
  [("Fewer than one million people use the Internet.", "5 milyardan fazla."), ("People spend about ten hours online every day.", "Ortalama 6 saat."), ("Most people go online with a computer.", "Çoğu telefonla.")],
  "Görselden bilgi.", "Video en popüler; 6 saat; telefon.", "Doğru cümle.",
  g=lambda n: ilan(n, dict(bg="ap_sinif", nesneler=[("bilgisayar", 0.86, 0.92, 0.25)]), (0.06, 0.06, 0.66, 0.88),
                   "INTERNET FACTS\nUsers: more than 5 billion\nAverage time online: 6 hours a day\nMost popular activity: watching videos\nMost people go online with: a phone"),
  cizim="İnternet bilgileri afişi.", beceri="bilgi tarama")

# 9
Q("Kibar katılmama", "orta", "metin",
  "**Kerem:** I think online friends are as good as real friends.\n**Which response disagrees politely?**",
  "I'm not sure about that. I think real friends are more important.",
  [("You're right. I totally agree.", "Katılıyor."), ("That's a stupid idea!", "Kaba."), ("I have a new phone.", "İlgisiz.")],
  "Kibar katılmama.", "I'm not sure…", "Doğru yanıt.", g=None, beceri="görüş alışverişi")

# 10
Q("Mesaj · soru", "orta", "resim",
  "Read Emre and Zeynep's conversation.\n**Which question should Zeynep ask?**",
  "What kind of website is it?",
  [("How old is your brother?", "Yanıtla uyumsuz."), ("When is your birthday?", "Yanıtla uyumsuz."), ("Where do you live?", "Yanıtla uyumsuz.")],
  "Yanıttan soru.", "Yanıt sitenin türünü açıklıyor.", "Doğru soru.",
  g=lambda n: sohbet_genis(n, "emre", "zeynep", [("sol", "I found a great website called 'Space Kids'."), ("sag", "......"), ("sol", "It's a science website. You can watch videos about planets.")]),
  cizim="Emre–Zeynep; ikinci satır boş.", beceri="soru sorma")

# 11
Q("Öneri · uzun şıklı", "zor", "metin",
  "**Ali:** I always feel tired because I play online games until late at night. What should I do?\n**Which is the best advice?**",
  "You should stop playing an hour before bedtime and put your phone in another room.",
  [("You should play more games so you get used to staying awake.", "Kötü öneri."), ("You should buy a faster computer for your games.", "Soruna çözüm değil."),
   ("You should drink coffee every evening before you play.", "Sağlıksız.")],
  "Uygun öneri.", "Ekranı bırak, telefonu uzaklaştır.", "Doğru öneri.", g=None, beceri="öneri verme", uzun=True)

# 12
Q("Grafikli · bilgi", "orta", "grafik",
  "The chart shows the devices students in Defne's class use to go online (phone, computer, e-reader).\n**Teacher:** Which device do most students use?\n**Which is Defne's answer?**",
  "Most of them use their phones.",
  [("Most of them use computers.", "30%."), ("Most of them use e-readers.", "10%."), ("Nobody uses a phone.", "60%.")],
  "Grafikten bilgi.", "Telefon 60, bilgisayar 30, e-okuyucu 10.", "Telefon.",
  g=lambda n: grafik_pasta(f"{n:02d}", [60, 30, 10], ["akilli_telefon", "bilgisayar", "e_kitap"]),
  cizim="Cihaz kullanımı pasta.", beceri="grafikten bilgi")

# 13
Q("Görüş ifadesi", "kolay", "metin",
  "**Which sentence gives an OPINION about the Internet?**",
  "In my opinion, the Internet makes our lives easier.",
  [("The Internet started in the 1960s.", "Bilgi."), ("There are many websites.", "Bilgi."), ("My father works for an Internet company.", "Bilgi.")],
  "Görüş / bilgi.", "In my opinion.", "Görüş cümlesi.", g=None, beceri="görüş")

# 14
Q("Görselli · tepki", "orta", "resim",
  "Kerem calls Elif with some news.\n**Which is the best response from Elif?**",
  "Really? What can we do on it?",
  [("Sorry, wrong number.", "Uyumsuz."), ("I don't have any news.", "Haberi Kerem veriyor."), ("Bye! See you.", "Konuşma devam ediyor.")],
  "Habere tepki + soru.", "Yeni okul sitesi.", "Doğru tepki.",
  g=lambda n: arama(n, "emre", "elif", "ap_okul_bahce", "ap_salon", "Did you hear? Our school has a new website!", BOS),
  cizim="Kerem (Emre figürü) okulda, Elif salonda.", beceri="bilgi alışverişi")

# 15
Q("Görselli · avantaj", "orta", "resim",
  "Listen to (read) Emre.\n\"One great thing about the Internet is that you can talk to people in other countries, and it's free!\"\n**Which picture shows the advantage Emre talks about?**",
  "I",
  [("II", "Okuma."), ("III", "Alışveriş."), ("IV", "E-kitap.")],
  "Avantaj belirleme.", "İletişim.", "Telefon (I).",
  g=lambda n: adimlar(n, ["akilli_telefon", "kitap_acik", "sepet", "e_kitap"], adlar=("I", "II", "III", "IV")),
  cizim="I telefon, II kitap, III sepet, IV e-kitap.", beceri="avantaj")

# 16
Q("Görsel seçenek · yer", "orta", "resim",
  "**Ali:** Where can we use free Wi-Fi in our town?\n**Defne:** At the library. You just need your library card.\n**Where is the free Wi-Fi?**",
  "D",
  [("A", "Park değil."), ("B", "Market değil."), ("C", "Sahil değil.")],
  "Verilen bilgi.", "Kütüphane.", "Kütüphane (D).",
  g=lambda n: P4(n, [dict(bg="ap_park"), dict(bg="ap_market"), dict(bg="ap_sahil"), dict(bg="ap_kutuphane")]),
  cizim="4 mekân: park, market, sahil, kütüphane.", beceri="bilgi alma")

# 17
Q("Takip sorusu", "orta", "metin",
  "**Zeynep:** I use a free app to learn Spanish.\n**Which follow-up question asks for MORE information?**",
  "How long do you study with it every day?",
  [("Do you have a phone?", "Bilgi derinleştirmez."), ("Is your name Zeynep?", "Anlamsız."), ("Bye, see you!", "Soru değil.")],
  "Takip sorusu.", "Uygulama kullanımı hakkında.", "Doğru soru.", g=None, beceri="soru sorma")

# 18
Q("Görselli · istek türü", "orta", "resim",
  "Listen to (read) Zeynep.\n**What is Zeynep asking for?**",
  "A recommendation",
  [("A password", "Şifre istemiyor."), ("A new computer", "Bilgisayar istemiyor."), ("A phone number", "Numara istemiyor.")],
  "İsteğin türü.", "Can you recommend…?", "Öneri.",
  g=lambda n: bilgisayarda(n, "zeynep", "ap_yatak_oda", "Can you recommend a good website for learning English? I want to improve my listening."),
  cizim="Zeynep bilgisayar başında.", beceri="istek türü")

# 19
Q("Özet · uzun şıklı", "zor", "metin",
  "**Can:** Do you think we should use the Internet for homework?\n**Elif:** Yes, it helps us find information fast.\n**Can:** But some websites have wrong information.\n**Elif:** That's true. We should check more than one website.\n**Which sentence summarises the conversation?**",
  "They agree the Internet is useful for homework, but information should be checked.",
  [("They think students should never use the Internet for homework.", "Elif destekliyor."), ("They agree every website gives correct information.", "Can tersini söylüyor."),
   ("They decide to buy new computers for their homework.", "Alışveriş yok.")],
  "Konuşmanın özeti.", "Yararlı + kontrol.", "Doğru özet.", g=None, beceri="özetleme", uzun=True)

# 20
Q("Mesaj · tepki", "orta", "resim",
  "Read Kerem and Defne's messages.\n**Which is the best reply from Defne?**",
  "Are you sure? Check if the website is reliable.",
  [("Great! Let's eat chocolate all day.", "Bilgiyi sorgulamıyor."), ("I don't like websites.", "İlgisiz."), ("Send me your password.", "Güvensiz.")],
  "Bilgiyi sorgulama.", "Şüpheli bilgi.", "Doğru tepki.",
  g=lambda n: sohbet_genis(n, "kerem", "defne", [("sol", "I read on a website that eating chocolate every day makes you a genius!"), ("sag", "......")]),
  cizim="Kerem–Defne mesajı.", beceri="bilgiyi sorgulama")

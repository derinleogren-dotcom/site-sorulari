# E8.4.W1 · 20 soru (kısa ve basit konuşmalar yazma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
P4 = lambda n, pan: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=pan), 1800, 700, ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])])
BOS = "______________"

# 1
Q("Mesaj · eksik satır", "kolay", "resim",
  "Can is writing a conversation with Elif. One line is missing.\n**Which line should Elif write?**",
  "Yes, I am. Why?",
  [("No, I'm not. Great idea!", "Çelişkili."), ("I went cycling yesterday.", "Soruya yanıt değil."), ("See you at 10.", "Plan henüz yapılmadı.")],
  "Akışa uygun satır.", "Soru → evet → öneri.", "Doğru satır.",
  g=lambda n: sohbet_genis(n, "can", "elif", [("sol", "Hi Elif! Are you free tomorrow?"), ("sag", "......"), ("sol", "Let's go cycling in the park."), ("sag", "Great idea! See you at 10.")]),
  cizim="Can–Elif mesajı; 2. satır boş.", beceri="satır yazma")

# 2
Q("Sıralama", "orta", "metin",
  "Kerem wrote a phone conversation, but the lines are mixed.\nI. Hi Ali, it's Kerem. Can you help me with my homework?\nII. Hello?\nIII. Thanks! See you soon.\nIV. Of course. Come to my house at five.\n**Which is the correct order?**",
  "II – I – IV – III",
  [("I – II – IV – III", "Önce telefonu açan."), ("II – IV – I – III", "Davet istekten sonra."), ("II – I – III – IV", "Teşekkür kabulden sonra.")],
  "Konuşma akışı.", "Açılış → istek → kabul → kapanış.", "II – I – IV – III.", g=None, beceri="sıralama")

# 3
Q("Görselli · en iyi konuşma", "zor", "resim",
  "Ali calls Zeynep. He wants to invite her to his birthday party on Friday.\n**Which conversation is the best for the situation?**",
  "Ali: Hi Zeynep! Would you like to come to my birthday party on Friday? / Zeynep: I'd love to! What time?",
  [("Ali: Hi Zeynep! Where were you on Friday? / Zeynep: I was at home.", "Davet yok."),
   ("Ali: Hello, can I take a message? / Zeynep: Yes, please call me back.", "Roller ve durum uyumsuz."),
   ("Ali: Happy birthday, Zeynep! / Zeynep: Thank you for the present!", "Doğum günü Ali'nin.")],
  "Duruma uygun konuşma.", "Davet + kabul.", "Doğru konuşma.",
  g=lambda n: arama(n, "ali", "zeynep", "ap_salon", "ap_yatak_oda", None, None, n1=[("hediye_kutusu", 0.8, 0.95, 0.2)]),
  cizim="Ali (yanında hediye) ve Zeynep telefonda.", beceri="duruma uygun konuşma", uzun=True)

# 4
Q("Hata bulma", "orta", "metin",
  "Read Defne's conversation.\n(I) Hello, can I speak to Ece, please?\n(II) Sorry, she not at home.\n(III) Can I leave a message?\n(IV) Sure, go ahead.\n**Which line has a grammar mistake?**",
  "II",
  [("I", "Doğru."), ("III", "Doğru."), ("IV", "Doğru.")],
  "'she isn't'.", "Fiil eksik.", "II.", g=None, beceri="hata bulma")

# 5
Q("Grafikli · satır", "orta", "grafik",
  "Ece is writing a conversation about her class survey. Look at the graph.\n**Friend:** Which is the most popular way to contact friends in your class?\n**Ece:** ______\n**Which line should Ece write?**",
  "Video calls. Twelve students use them most.",
  [("Phone calls. Twelve students use them most.", "Arama 7."), ("Text messages. Nobody uses them.", "Mesaj 9."), ("E-mails. Twelve students use them most.", "E-posta 2.")],
  "Grafiğe dayalı satır.", "Görüntülü 12, mesaj 9, arama 7, e-posta 2.", "Görüntülü arama.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [7, 9, 12, 2], ["akilli_telefon", "mektup", "kamera", "bilgisayar"], 14, 7, adlar=["calls", "texts", "video", "e-mails"]),
  cizim="Sınıf iletişim anketi.", beceri="grafikten satır")

# 6
Q("Öncüllü", "orta", "metin",
  "Tuna is planning to write a phone conversation.\nI. a greeting\nII. asking for the person he wants to talk to\nIII. saying goodbye\nIV. his bank password\n**Which parts should a polite phone conversation include?**",
  "I, II and III",
  [("I and IV", "Şifre paylaşılmaz."), ("II and IV", "Şifre paylaşılmaz."), ("III and IV", "Şifre paylaşılmaz.")],
  "Konuşma bölümleri.", "Selam, istek, veda.", "I, II, III.", g=None, beceri="planlama")

# 7
Q("Mesaj · kapanış", "kolay", "resim",
  "Emre is writing the last line of the conversation.\n**Which line is the best?**",
  "OK! See you at the bus stop then. Bye!",
  [("Hello! Who's calling?", "Açılış."), ("Can I speak to Defne?", "Zaten konuşuyor."), ("Hold on, please.", "Bekletme.")],
  "Uygun kapanış.", "Buluşma kararlaştı.", "Doğru kapanış.",
  g=lambda n: sohbet_genis(n, "defne", "emre", [("sol", "Shall we go to the museum on Saturday?"), ("sag", "Sure! Where shall we meet?"), ("sol", "At the bus stop at nine."), ("sag", "......")]),
  cizim="Defne–Emre mesajı; son satır boş.", beceri="kapanış yazma")

# 8
Q("Rol kartı · uzun şıklı", "zor", "resim",
  "Look at Kerem's role card.\n**Which conversation follows the role card?**",
  "Kerem: Hello. What time do you open on Saturdays? / Centre: At 8 a.m. / Kerem: And how much is a ticket? / Centre: It's 50 liras.",
  [("Kerem: Hello. Can I speak to my coach? / Centre: Sorry, he's out. / Kerem: OK, bye.", "Kartta saat ve fiyat var."),
   ("Kerem: Hello. Where is the sports centre? / Centre: It's next to the bank. / Kerem: Thanks!", "Adres sorulmuyor."),
   ("Kerem: Hi! I'm going to play football on Saturday. / Centre: Have fun!", "Soru yok.")],
  "Role uygun konuşma.", "Açılış saati + fiyat.", "Doğru konuşma.",
  g=lambda n: ilan(n, dict(bg="ap_okul_bahce", nesneler=[("futbol_topu", 0.86, 0.92, 0.18)]), (0.1, 0.1, 0.65, 0.75),
                   "ROLE CARD\nYou call the sports centre.\nAsk:\n- opening time on Saturdays\n- the ticket price"),
  cizim="Rol kartı.", beceri="role göre yazma", uzun=True)

# 9
Q("Yazım", "orta", "metin",
  "**Which line is written correctly?**",
  "Hello, this is Defne. Is Kerem there?",
  [("hello this is defne is kerem there", "Büyük harf ve noktalama yok."), ("Hello. this is Defne, is Kerem there.", "Büyük harf ve soru işareti hatalı."), ("Hello, This Is Defne. Is Kerem There?", "Gereksiz büyük harf.")],
  "Büyük harf ve noktalama.", "Doğru yazım.", "Doğru satır.", g=None, beceri="yazım kuralları")

# 10
Q("Mesaj · orta satır", "orta", "resim",
  "Zeynep is writing a conversation with Ali.\n**Which line completes it?**",
  "Sorry, I can't. I'm ill.",
  [("Yes, I'd love to!", "Sonraki satır 'geçmiş olsun'."), ("I'm going to the cinema too.", "Uyumsuz."), ("The film was great.", "Henüz gitmedi.")],
  "Önceki ve sonraki satırdan çıkarım.", "'Feel better soon'.", "Hasta olduğu için gelemez.",
  g=lambda n: sohbet_genis(n, "ali", "zeynep", [("sol", "Can you come to the cinema with me tonight?"), ("sag", "......"), ("sol", "Oh, I hope you feel better soon!"), ("sag", "Thanks, Ali!")]),
  cizim="Ali–Zeynep mesajı.", beceri="çıkarımla satır yazma")

# 11
Q("Tablo · satır", "orta", "tablo",
  "Elif is writing a conversation about who can come to the picnic. Look at the table. Rows from top: Can, Emre, Defne.\n**Elif:** Can Emre bring the ball and the sandwiches?\n**Which reply is correct?**",
  "He can bring the sandwiches, but he can't bring the ball.",
  [("He can bring the ball, but he can't bring the sandwiches.", "Ters."), ("He can bring both of them.", "Top ✗."), ("He can't bring anything.", "Sandviç ✓.")],
  "Tablodan satır.", "Emre: top ✗, sandviç ✓, meyve suyu ✓.", "Doğru yanıt.",
  g=lambda n: tablo(n, ["can", "emre", "defne"], ["futbol_topu", "sandvic", "meyve_suyu"],
                    [["tik", "carpi", "tik"], ["carpi", "tik", "tik"], ["tik", "tik", "carpi"]]),
  cizim="3 kişi × top/sandviç/meyve suyu.", beceri="tablodan yazma")

# 12
Q("Görselli · yanıt", "orta", "resim",
  "Defne calls the library. She writes the librarian's answer.\n**Which line should she write?**",
  "Yes, we do. They're on the second floor.",
  [("Yes, I do. I like space.", "Kütüphane adına 'we'."), ("No, she isn't here.", "Kişi sorulmadı."), ("It's 0212 555 66 77.", "Numara sorulmadı.")],
  "Soruya uygun yanıt.", "Uzay kitapları.", "Doğru satır.",
  g=lambda n: arama(n, "defne", "ogrt_k", "ap_yatak_oda", "ap_kutuphane", "Hello. Do you have any books about space?", BOS),
  cizim="Defne kütüphaneyi arıyor.", beceri="yanıt yazma")

# 13
Q("Kibar dil", "kolay", "metin",
  "Kaan wrote: \"Give me Mr. Uz!\"\n**Which is the best way to rewrite this line politely?**",
  "Could I speak to Mr. Uz, please?",
  [("Mr. Uz, now!", "Kaba."), ("Where is Mr. Uz? Tell me!", "Kaba."), ("I want Mr. Uz.", "Kibar değil.")],
  "Kibar istek kalıbı.", "Could I…, please?", "Doğru satır.", g=None, beceri="kibar dil")

# 14
Q("Plan → satır", "orta", "resim",
  "Look at Yusuf's plan for a phone conversation.\n1 greet  2 invite to a film  3 ?  4 say goodbye\n**Which line is best for step 3?**",
  "The film starts at 4 p.m. Let's meet at 3.30.",
  [("Hello, Ali! It's Yusuf.", "Adım 1."), ("Bye! See you tomorrow.", "Adım 4."), ("Would you like to see a film?", "Adım 2.")],
  "Plana göre satır.", "Saat/buluşma bilgisi.", "Adım 3.",
  g=lambda n: O8.adim_telefon(GD, n),
  cizim="Konuşma planı: telefon, bilet, kum saati, boş.", beceri="planla yazma")

# 15
Q("Grafikli · satır", "orta", "grafik",
  "Look at the graph. It shows how long Can talked to his grandmother on the phone last week.\n**Mum:** When did you talk to Grandma the longest?\n**Can:** ______\n**Which line should Can write?**",
  "On Sunday. We talked for fifty minutes.",
  [("On Monday. We talked for fifty minutes.", "Pazartesi 10."), ("On Friday. We didn't talk.", "Cuma 20."), ("On Wednesday. We talked for an hour.", "Çarşamba 30.")],
  "Grafikten yanıt yazma.", "Pzt 10, Çar 30, Cum 20, Paz 50.", "Pazar.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [10, 30, 20, 50], ["nine_on_duz"] * 4, 60, 6, adlar=["Mon", "Wed", "Fri", "Sun"]),
  cizim="Nineyle konuşma süreleri.", beceri="grafikten satır")

# 16
Q("Görsel seçenek", "kolay", "resim",
  "Read the conversation Ece wrote.\n**Ece:** Where are you, Kerem?\n**Kerem:** I'm at the beach. The sea is lovely today!\n**Which picture shows where Kerem is?**",
  "B",
  [("A", "Park."), ("C", "Kütüphane."), ("D", "Market.")],
  "Konuşmadaki yer bilgisi.", "Beach → sahil.", "Sahil (B).",
  g=lambda n: P4(n, [dict(bg="ap_park"), dict(bg="ap_sahil"), dict(bg="ap_kutuphane"), dict(bg="ap_market")]),
  cizim="4 mekân: park, sahil, kütüphane, market.", beceri="anlam kontrolü")

# 17
Q("Uzun şıklı · yanıt", "orta", "metin",
  "Ece wrote the first line of a conversation:\n**Ece:** I'm sorry, I broke your pencil case. I'll buy you a new one.\n**Which is the best reply?**",
  "Don't worry, it was old. You don't need to buy a new one.",
  [("Yes, I'll break it again tomorrow.", "Anlamsız."), ("Hello, who's calling, please?", "Açılış satırı."), ("Let's meet at the cinema at seven.", "İlgisiz.")],
  "Özre uygun yanıt.", "Kabul + rahatlatma.", "Doğru yanıt.", g=None, beceri="uygun yanıt", uzun=True)

# 18
Q("Mesaj · ilk satır", "orta", "resim",
  "The first line of Elif's conversation is missing.\n**Which line should be first?**",
  "Hi Kerem! What are you doing this weekend?",
  [("Thanks! See you then.", "Kapanış."), ("Yes, I am.", "Soru yok."), ("Speaking!", "Telefonu açan söyler.")],
  "Akışa uygun ilk satır.", "Yanıt: 'Nothing special. Why?'", "Doğru ilk satır.",
  g=lambda n: sohbet_genis(n, "elif", "kerem", [("sol", "......"), ("sag", "Nothing special. Why?"), ("sol", "Let's go to the science museum!"), ("sag", "Great idea!")]),
  cizim="Elif–Kerem; ilk satır boş.", beceri="açılış yazma")

# 19
Q("Birleştirme", "orta", "metin",
  "Can wrote two short lines:\n\"I can't come to the party. I have a cold.\"\n**Which is the best way to join them?**",
  "I can't come to the party because I have a cold.",
  [("I can't come to the party but I have a cold.", "Zıtlık yok."), ("I can't come to the party or I have a cold.", "Anlamsız."), ("I have a cold so I can come to the party.", "Mantık ters.")],
  "Neden bağlacı.", "because.", "Doğru birleştirme.", g=None, beceri="birleştirme")

# 20
Q("Görselli · yanıt", "kolay", "resim",
  "Emre dialled the wrong number. A woman answered.\n**Which line should Emre write next?**",
  "Oh, I'm sorry. I have the wrong number.",
  [("Can I take a message?", "Mesajı açan alır."), ("Hold on, please.", "Uyumsuz."), ("Yes, Can is speaking.", "Emre konuşuyor.")],
  "Yanlış numara özrü.", "'There's no Can here.'", "Özür satırı.",
  g=lambda n: arama(n, "emre", "anne", "ap_salon", "ap_mutfak", "Hello, is Can there?", "Sorry, there's no Can here. This is 555 12 34."),
  cizim="Emre yanlış numarayı aradı.", beceri="uygun satır")

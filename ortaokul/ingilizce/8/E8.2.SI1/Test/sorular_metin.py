# E8.2.SI1 · 20 soru (gençlerin düzenli etkinlikleri hakkında konuşma).
exec(open("/home/user/ing8/ortak8.py", encoding="utf-8").read())
B2b = [(0.03, 0.04, 0.38, 0.2, 0.3, 0.33), (0.59, 0.04, 0.38, 0.2, 0.7, 0.33)]

# 1
Q("K2 En uygun yanıt", "kolay", "resim",
  "Can asks Defne a question in the schoolyard. Look at the picture.\n**What is Defne's best answer?**",
  "I love taking photos of nature.",
  [("I'm taking a photo now.", "Şu anki eylem; serbest zaman alışkanlığı sorulmuş."), ("Yes, I do. I like it.", "'What do you do…?' sorusuna 'Yes' ile yanıt verilmez."),
   ("I took some photos yesterday.", "Geçmiş tek olay; düzenli etkinlik değil.")],
  "'What do you do in your free time?' → geniş zamanla alışkanlık.", "Defne'nin elinde fotoğraf makinesi.", "Fotoğraf çekmeyi seviyor.",
  g=lambda n: sahne(n, dict(bg="ap_okul_bahce", kisiler=[("can", "yan_duz", 0.3, 0.88), ("defne", "yan_duz", 0.7, 0.88, True)], nesneler=[("kamera", 0.6, 0.6, 0.1, "merkez")], balon=B2b),
                    ogeler=[balon(*B2b[0][:4], "What do you do in your free time, Defne?"), balon(*B2b[1][:4], "?")]),
  cizim="Okul bahçesinde Can ve fotoğraf makineli Defne.", beceri="serbest zaman sorusuna yanıt")

# 2
Q("K7 Sıralama", "orta", "resim",
  "Emre and Kerem are messaging. The first and the last messages are given. Put the lines a–d in order.\na) Yes, I'm into skateboarding.\nb) How often do you do it?\nc) Almost every day after school.\nd) Wow! Where do you go?\n**Which is the correct order?**",
  "a – b – c – d",
  [("b – a – c – d", "Sıklık sorusu hobi söylenmeden gelemez."), ("a – d – c – b", "'Where' sorusuna 'every day' yanıtı uymaz."),
   ("a – c – b – d", "Yanıt sorudan önce gelmiş.")],
  "Hobi sorusu → hobi → sıklık sorusu → sıklık → yer sorusu → yer.", "İlk: 'Do you have any hobbies?' Son: 'To the park near my house…'", "a – b – c – d.",
  g=lambda n: sohbet_genis(n, "emre", "kerem", [("sol", "Do you have any hobbies, Kerem?"), ("sag", "......"), ("sol", "......"), ("sag", "......"), ("sol", "......"),
                                                ("sag", "To the park near my house. Come with me tomorrow!")]),
  cizim="Emre–Kerem mesajları.", beceri="konuşmayı sıralama")

# 3
Q("K2 En uygun soru", "kolay", "resim",
  "Look at the picture.\n**Which question does Elif ask Emre?**",
  "How often do you go to football practice?",
  [("When did you start playing football?", "Yanıt bir başlangıç zamanı değil, sıklık."), ("Do you like football?", "Yanıt 'Yes/No' olmalıydı."),
   ("Where do you play football?", "Yanıt yer değil.")],
  "Yanıt sıklık bildiriyor → 'How often…?'", "Emre: 'Twice a week, on Tuesdays and Fridays.'", "Sıklık sorusu.",
  g=lambda n: sahne(n, dict(bg="ap_okul_bahce", kisiler=[("elif", "yan_duz", 0.3, 0.88), ("emre", "yan_duz", 0.7, 0.88, True)], nesneler=[("futbol_topu", 0.62, 0.9, 0.1)], balon=B2b),
                    ogeler=[balon(*B2b[0][:4], "?"), balon(*B2b[1][:4], "Twice a week, on Tuesdays and Fridays.")]),
  cizim="Elif ve toplu Emre; iki balon.", beceri="sıklık sorusu kurma")

# 4
Q("Tablo · konuşmacı", "orta", "resim",
  "The table shows what three teenagers do (✓) and don't do (✗) in their free time. (Rows from top: Can, Elif, Emre)\n**A:** Do you play chess?\n**B:** Yes, I do, but I don't take photos.\n**A:** Do you ride a bike?\n**B:** No, I don't.\n**Who is B?**",
  "Can",
  [("Elif", "Elif bisiklete biniyor."), ("Emre", "Emre fotoğraf çekiyor."), ("Can or Elif", "Yalnız bir kişi üç koşulu sağlıyor.")],
  "Üç yanıt aynı satırda doğrulanır.", "Can: bisiklet ✗, satranç ✓, kamera ✗.", "Can.",
  g=lambda n: tablo(n, ["can", "elif", "emre"], ["bisiklet", "satranc", "kamera", "piyano_dik"],
                    [["carpi", "tik", "carpi", "tik"], ["tik", "tik", "carpi", "carpi"], ["carpi", "tik", "tik", "carpi"]]),
  cizim="3 genç × 4 etkinlik tablosu.", beceri="diyalog-tablo eşleme")

# 5
Q("Grafikli", "orta", "grafik",
  "28 students answered the question \"How often do you help with housework?\"\n**Which of the following is correct?**",
  "Only three students never help with housework.",
  [("Most students always help with housework.", "'Always' 5; en yüksek 'sometimes' (11)."),
   ("Nine students sometimes help with housework.", "'Sometimes' 11."), ("More students always help than usually help.", "Always 5 < usually 9.")],
  "Her çubuk bir sıklık zarfıdır.", "always 5, usually 9, sometimes 11, never 3.", "Yalnız 3 öğrenci hiç yardım etmiyor.",
  g=lambda n: grafik_cubuk(f"{n:02d}", [5, 9, 11, 3], ["supurge", "supurge", "supurge", "supurge"], 12, 12, adlar=["always", "usually", "sometimes", "never"]),
  cizim="Ev işine yardım sıklığı grafiği.", beceri="sıklık grafiği")

# 6
Q("Panel · yanıt", "zor", "resim",
  "Picture I shows Defne on a Sunday morning. Picture II shows her on a weekday morning.\n**Emre:** Are you an early bird, Defne?\n**Which is the best answer for Defne?**",
  "On weekdays I get up at six and go jogging, but on Sundays I sleep until ten.",
  [("Yes, I always get up at six, even on Sundays.", "Pazar saat 10'da uyuyor."), ("No, I never get up early.", "Hafta içi 6'da koşuyor."),
   ("On Sundays I go jogging at six, but on weekdays I sleep late.", "Günler ters.")],
  "İki panelin saati ve etkinliği günlere göre karşılaştırılır.", "I: pazar 10:00 uyuyor; II: hafta içi 6:00 koşuyor.", "Hafta içi erken, pazar geç.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=2, satir=1, bant=0.12, paneller=[
      dict(bg="ap_yatak_oda", kisiler=[("defne", "yan_uyuyan", 0.55, 0.9)], nesneler=[("saat_10", 0.85, 0.3, 0.2, "merkez")]),
      dict(bg="ap_park", kisiler=[("defne", "yan_kosan", 0.45, 0.9)], nesneler=[("saat_6", 0.85, 0.3, 0.2, "merkez")])]), 1600, 800,
                    ogeler=[bant(2, 1, 0.12, ["I", "II"])]),
  cizim="I pazar 10'da uyuyan, II hafta içi 6'da koşan Defne.", beceri="rutini karşılaştırarak anlatma", uzun=True)

# 7
Q("K2 En uygun tepki", "orta", "resim",
  "**Mum:** How much time do you spend on the computer every day, Emre?\n**Emre:** About five hours.\n**Which is the best reply for Mum?**",
  "That's too much! You should go out more.",
  [("That's a good idea. I agree.", "Öneriye verilen yanıt; burada bilgi verildi."), ("Yes, you do.", "Bağlamla ilgisiz kısa yanıt."),
   ("I'm five years old.", "Sayıyı yanlış anlama.")],
  "Annenin tepkisi; süreyi değerlendirip öneri vermesi uygundur.", "Bilgisayar başında Emre, annesi.", "Fazla bulup öneri verir.",
  g=lambda n: sahne(n, dict(bg="ap_salon", kisiler=[("emre", "yan_oturan", 0.62, 0.88, True), ("anne", "yan_gosteren", 0.2, 0.9)], nesneler=[("bilgisayar", 0.85, 0.7, 0.25)])),
  cizim="Salonda bilgisayar başında Emre; annesi.", beceri="tepki verme")

# 8
Q("Görsel seçenek", "orta", "resim",
  "**Reporter:** What do you do to stay fit?\n**Zeynep:** I go swimming three times a week. It's the best exercise for me.\n**Which picture shows Zeynep's activity?**",
  "A",
  [("B", "Kitap okumak spor değil."), ("C", "Koşu; havuz değil."), ("D", "Piyano; spor değil.")],
  "'pool' → yüzme.", "Yanıt yüzmeyi anlatıyor.", "A.",
  g=lambda n: sahne(n, dict(tur="panel", sutun=4, satir=1, bant=0.14, paneller=[
      dict(bg="ap_sahil", kisiler=[("zeynep", "yan_yuzen", 0.5, 0.75)]), dict(bg="ap_kutuphane", kisiler=[("zeynep", "yan_oturan", 0.5, 0.9)], nesneler=[("kitap_acik", 0.72, 0.65, 0.15, "merkez")]),
      dict(bg="ap_park", kisiler=[("zeynep", "yan_kosan", 0.5, 0.9)]), dict(bg="ap_salon", kisiler=[("zeynep", "yan_oturan", 0.35, 0.9)], nesneler=[("piyano_dik", 0.72, 0.9, 0.5)])]), 1800, 700,
                    ogeler=[bant(4, 1, 0.14, ["A", "B", "C", "D"])]),
  cizim="4 panel: yüzme, okuma, koşu, piyano.", beceri="anlatılan etkinliği bulma")

# 9
Q("Uygunsuz yanıt", "kolay", "resim",
  "Look at Elif's question to Ali.\n**Which answer is NOT suitable?**",
  "At the restaurant near my school.",
  [("Once a week, usually on Fridays.", "Sıklık; uygun."), ("Hardly ever. I prefer home-made food.", "Sıklık; uygun."), ("Almost every day, I'm afraid!", "Sıklık; uygun.")],
  "'How often' sorusu yer yanıtı istemez.", "Soru: 'How often do you eat fast food?'", "Yer bildiren yanıt uygun değil.", kt="olumsuz",
  g=lambda n: sohbet_genis(n, "elif", "ali", [("sol", "How often do you eat fast food, Ali?"), ("sag", "?")]), cizim="Elif'in sorusu.", beceri="sıklık yanıtı")

# 10
Q("Çoklu boşluk", "orta", "resim",
  "Elif meets Zeynep at the library.\n**Elif:** (1) ______\n**Zeynep:** Yes, I come here every Wednesday.\n**Elif:** (2) ______\n**Zeynep:** Because it's quiet and I can study better.\n**Which of the following completes the dialogue?**",
  "(1) Do you often come to the library? (2) Why do you like studying here?",
  [("(1) Where do you study? (2) Why do you like studying here?", "(1) 'Where' sorusuna 'Yes' ile yanıt verilmez."),
   ("(1) Do you often come to the library? (2) What do you study here?", "(2) Yanıt 'Because…' ile başlıyor; 'Why' gerekir."),
   ("(1) Did you come here yesterday? (2) Why do you like studying here?", "(1) Yanıt geniş zamanla alışkanlık bildiriyor.")],
  "Her soru, ardından gelen yanıtın türüne uymalı.", "Yes + sıklık; Because + neden.", "(1) Do you often…? (2) Why…?",
  g=lambda n: sahne(n, dict(bg="ap_kutuphane", kisiler=[("elif", "yan_duz", 0.3, 0.9), ("zeynep", "yan_duz", 0.7, 0.9, True)])),
  cizim="Kütüphanede Elif ve Zeynep.", beceri="soru-yanıt kurma", uzun=True)

# 11
Q("Takvim · yanıt", "kolay", "resim",
  "Look at Elif's week.\n**Ali:** Do you play the piano every day, Elif?\n**Which is the best answer?**",
  "No, only three times a week.",
  [("Yes, I play it every day.", "Yalnız pazartesi, çarşamba, cuma."), ("No, I never play it.", "Üç gün piyano var."), ("No, only on Saturdays.", "Cumartesi yüzme.")],
  "Simgeli günler sayılır.", "Pzt, Çarş, Cuma piyano; Cmt yüzme.", "Haftada üç kez.",
  g=lambda n: sahne(n, dict(takvim=(0.25, 0.25, 0.72, 0.45, 7, 1, {(0, 0): "piyano_dik", (2, 0): "piyano_dik", (4, 0): "piyano_dik", (5, 0): "balik_yuzen"}),
                            kisiler=[("elif", "on_gosteren", 0.12, 0.8)], bant=[(0.25, 0.25, 0.72, 0.07)]), ogeler=gunler(0.25, 0.25, 0.72, 0.07)),
  cizim="Elif'in haftalık çizelgesi.", beceri="sıklık bildirme")

# 12
Q("Olumsuz kök", "kolay", "resim",
  "Can says: \"I never cook, but I always set the table and wash the dishes after dinner.\"\n**Which of the following is NOT true about Can?**",
  "He cooks dinner every evening.",
  [("He washes the dishes after dinner.", "'always … wash the dishes'."), ("He sets the table.", "'always set the table'."),
   ("He helps at home.", "Masa kurma ve bulaşık yardım.")],
  "'never cook' yemek yapmadığını kesinleştirir.", "Mutfakta Can ve annesi.", "Yemek yapmıyor.", kt="olumsuz",
  g=lambda n: sahne(n, dict(bg="ap_mutfak", kisiler=[("can", "yan_duz", 0.35, 0.9), ("anne", "yan_duz", 0.7, 0.9, True)], nesneler=[("yemek_sofrasi", 0.52, 0.92, 0.25)])),
  cizim="Mutfakta Can ve annesi.", beceri="sıklık zarfı")

# 13
Q("Mesaj · karşılaştırma", "orta", "resim",
  "Elif writes the first message, and Defne answers it.\n**Which of the following is correct?**",
  "Both girls go to drama club on Mondays.",
  [("Elif has art class on Thursdays.", "Sanat dersi Defne'nin."), ("Defne usually goes to the cinema on Thursdays.", "Sinemaya giden Elif."),
   ("Neither of them has lessons on Mondays.", "İkisinin de pazartesi drama kulübü var.")],
  "'Me too' ortak etkinliği gösterir.", "Elif: drama pazartesi; Defne: 'Me too!' + perşembe sanat; Elif perşembe sinema.", "İkisi de pazartesi drama.",
  g=lambda n: sohbet_genis(n, "elif", "defne", [("sol", "I go to drama club on Mondays. What about you?"), ("sag", "Me too! And I have art class on Thursdays."),
                                               ("sol", "I don't have any lessons on Thursdays, so I usually go to the cinema.")]),
  cizim="Elif–Defne mesajları.", beceri="karşılaştırmalı anlatım")

# 14
Q("Neden", "kolay", "resim",
  "**Can:** Do you cycle to school, Emre?\n**Emre:** Yes, every day. It's faster than walking, and I love it.\n**Why does Emre cycle to school?**",
  "Because it is faster and he enjoys it.",
  [("Because the bus is too expensive.", "Otobüsten söz edilmiyor."), ("Because his school is very far.", "Uzaklık söylenmiyor."), ("Because his dad tells him to.", "Geçmiyor.")],
  "Neden, 'It's faster… I love it' cümlesindedir.", "Bisikletli Emre.", "Daha hızlı ve seviyor.",
  g=lambda n: sahne(n, dict(bg="ap_sokak", kisiler=[("can", "on_el_sallama", 0.25, 0.9), ("emre", "yan_duz", 0.62, 0.9, True)], nesneler=[("bisiklet", 0.8, 0.92, 0.3)])),
  cizim="Sokakta Can ve bisikletli Emre.", beceri="neden anlama")

# 15
Q("Eşleşme hatası", "orta", "metin",
  "**Which question–answer pair is NOT correct?**",
  "Do you like rock music? – I'm listening to it now.",
  [("What do you do after school? – I usually do my homework.", "Uygun."), ("How often do you go swimming? – Twice a month.", "Uygun."),
   ("Who do you play tennis with? – My older brother.", "Uygun.")],
  "'Do you like…?' sorusu beğeni yanıtı ister.", "Dört çift.", "Şu anki eylem beğeni yanıtı değil.", kt="olumsuz", g=None, beceri="soru-yanıt uyumu", uzun=True)

# 16
Q("Öneri", "orta", "metin",
  "**Kerem:** I'm so bored at weekends. I don't know what to do.\n**Which is the best reply?**",
  "Why don't you join the sports club? They meet every Saturday.",
  [("I'm bored too, so I'm going to bed.", "Öneri değil."), ("Yes, I did it last weekend.", "Zaman ve işlev uyumsuz."), ("Because I don't like weekends.", "Neden bildiriyor; öneri değil.")],
  "Sıkılan birine öneri ('Why don't you…?') uygun yanıttır.", "Kerem sıkılıyor.", "Kulüp önerisi.", g=None, beceri="öneri sunma")

# 17
Q("Sıklık zarfı", "kolay", "metin",
  "\"I ______ brush my teeth before I go to bed. I do it every single night.\"\n**Which word completes the sentence?**",
  "always",
  [("never", "'every single night' ile çelişir."), ("sometimes", "Her gece değil."), ("rarely", "Nadiren; çelişir.")],
  "'every single night' → always.", "Her gece.", "always.", g=None, beceri="sıklık zarfı")

# 18
Q("Röportaj", "kolay", "metin",
  "**Reporter:** What's your daily routine like, Selin?\n**Which is the best answer?**",
  "I get up at seven, go to school and do my homework in the evening.",
  [("I'm fourteen years old.", "Yaş sorulmadı."), ("Yes, I like it very much.", "Evet/hayır sorusu değil."), ("I went to İzmir last summer.", "Geçmiş olay; rutin değil.")],
  "Rutin = günlük düzenli etkinlikler (geniş zaman).", "Soru günlük rutin.", "Rutin anlatan yanıt.", g=None, beceri="rutin anlatma")

# 19
Q("Yanıt + gerekçe", "zor", "metin",
  "**Ali:** How often do you surf the Internet?\n**Which answer gives BOTH frequency AND a reason?**",
  "Every evening, because I chat with my cousins in Germany.",
  [("Every evening, on my laptop.", "Sıklık var, neden yok."), ("Because I love online games.", "Neden var, sıklık yok."),
   ("I surfed the Internet for two hours yesterday.", "Geçmiş tek olay.")],
  "Sıklık ifadesi + 'because' ile neden.", "İki öğe aranıyor.", "Her ikisini içeren yanıt.", g=None, beceri="ayrıntılı yanıt", uzun=True)

# 20
Q("Diyalog tamamlama", "zor", "metin",
  "**Yusuf:** Do you play any sports, Ece?\n**Ece:** (1) ______\n**Yusuf:** Really? How often do you train?\n**Ece:** (2) ______\n**Which of the following completes the dialogue?**",
  "(1) Yes, I'm in the school volleyball team. (2) Three times a week, after school.",
  [("(1) No, I hate sports. (2) Three times a week, after school.", "(1) sporu reddedince antrenman sorusu anlamsız."),
   ("(1) Yes, I'm in the school volleyball team. (2) In the school gym.", "(2) Sıklık sorusuna yer yanıtı."),
   ("(1) Yes, I played tennis yesterday. (2) Because I love it.", "(2) Neden; sıklık değil.")],
  "Her boşluk, kendinden sonraki soruya ve önceki soruya uymalı.", "'Really? How often…?' bir spor yaptığını gösterir.", "(1) takım (2) sıklık.", g=None, beceri="konuşma sürdürme", uzun=True)

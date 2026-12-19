# E8.1.R1 · 20 soru (arkadaşlık temalı kısa metinler).
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
G01N = [kutu(x, y, 0.18, 0.06, a, kalin=True, maks=40) for x, y, a in [(0.2, 0.07, "Can"), (0.69, 0.07, "Elif"), (0.2, 0.56, "Emre"), (0.69, 0.56, "Defne")]]
G03S = [kutu(x, y - 0.09, 0.11, 0.08, v, kalin=True, maks=44) for x, y, v in [(0.2, 0.16, "8"), (0.38, 0.38, "5"), (0.56, 0.23, "7"), (0.74, 0.52, "3")]]
G08S = [kutu(0.35, 0.09, 0.1, 0.07, "15%", kalin=True, maks=44), kutu(0.72, 0.34, 0.1, 0.07, "40%", kalin=True, maks=44),
        kutu(0.42, 0.89, 0.1, 0.07, "25%", kalin=True, maks=44), kutu(0.03, 0.47, 0.1, 0.07, "20%", kalin=True, maks=44)]
G14R = [kutu(0.2, 0.09, 0.6, 0.11, "OUR FRIENDSHIP RULES", kalin=True, maks=48)] + [kutu(0.325, y - 0.05, 0.45, 0.1, t, maks=36) for y, t in
        [(0.35, "Share your things."), (0.51, "Help each other with homework."), (0.66, "Play fair in games."), (0.81, "Remember your friends' birthdays.")]]

# 1
Q("Okuma · eşleştirme", "kolay", "resim",
  "Look at the profile cards and read the text.\n\"My best friend loves music and board games. He plays the guitar every evening, and we often play chess at weekends.\"\n**Who is the writer's best friend?**",
  "Can",
  [("Elif", "Elif'in kartında boya paleti ve kitap var; ayrıca metin 'He' diyor."),
   ("Emre", "Emre'nin kartında top ve kamera var; gitar yok."),
   ("Defne", "Defne'nin kartında pasta ve kamera var; 'He' ile uyuşmaz.")],
  "Metindeki ipuçları (gitar, satranç, he) kartlardaki ikonlarla eşlenir.", "Can: gitar + satranç.", "Yazarın arkadaşı Can.",
  g=lambda n: O8.profil4(GD, n), cizim="4 profil kartı, ikişer hobi ikonu.", beceri="metin-görsel eşleme")

# 2
Q("K6 Eşleştirme", "orta", "resim",
  "Read the sentences from a school poster and look at the pictures I–IV. (In picture I, Can is offering Emre his sandwich.)\na) A good friend helps you with your lessons.\nb) A good friend shares things with you.\nc) A good friend stays with you when you are sad.\nd) A good friend plays games with you.\n**Which of the following matches them correctly?**",
  "I–b, II–a, III–c, IV–d",
  [("I–a, II–b, III–c, IV–d", "Paylaşma (I) ile ders yardımını (II) karıştırma."),
   ("I–b, II–c, III–a, IV–d", "Üzgün arkadaşa destek (III) ile ödev yardımını karıştırma."),
   ("I–d, II–a, III–c, IV–b", "Futbol (IV) ile paylaşmayı karıştırma.")],
  "Her cümlenin eylemi (share, help with lessons, stay when sad, play) bir panelde görülür.", "I paylaşma, II ödev, III üzgün Elif'in yanında Defne, IV futbol.",
  "I–b, II–a, III–c, IV–d.",
  g=lambda n: gorsel(n, "ING8_E81R_G02", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel iyi arkadaş davranışı.", beceri="cümle-resim eşleme")

# 3
Q("K1 Öncüllü · grafikli", "zor", "grafik",
  "A class answered the question \"What is the most important thing in a good friend?\" Each student chose one answer.\n(books = helping with lessons, sandwich = sharing, ball = playing together, gift = giving presents)\nI. Twenty-three students answered the question.\nII. More students chose playing together than sharing.\nIII. Giving presents was the most popular answer.\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "II'yi gözden kaçırma: 7 > 5."),
   ("II and III", "Hediye en kısa çubuk (3); III yanlış. I'de 8+5+7+3=23."),
   ("I, II and III", "En kısa ve en uzun çubuğu karıştırma.")],
  "Toplam = çubuklar toplamı; karşılaştırma çubuk boylarıyla.", "8 + 5 + 7 + 3 = 23.", "I ve II doğru.",
  g=lambda n: gorsel(n, "ING8_E81R_G03", G03S), cizim="İyi arkadaş özellikleri sütun grafiği.", beceri="grafik + metin yorumlama")

# 4
Q("Okuma · resim", "orta", "resim",
  "Read the text and look at the pictures.\n\"Last week, Elif and Defne had an argument because Defne forgot Elif's birthday. They didn't talk to each other for three days. Then Defne said sorry and gave Elif a card. Now they are best friends again.\"\n**Which of the following is correct?**",
  "Picture I shows the girls before Defne said sorry.",
  [("They argued because Elif forgot Defne's birthday.", "Doğum gününü unutan Defne."),
   ("They didn't talk to each other for a week.", "Metinde üç gün."),
   ("Defne gave Elif a birthday cake.", "Defne kart verdi, pasta değil.")],
  "Önce (I: küs) ve sonra (II: gülüyorlar) metindeki olay sırasıyla eşlenir.", "Küslük 3 gün; özür + kart; I kızgın, II mutlu.",
  "Resim I özürden önceki küslüğü gösterir.",
  g=lambda n: gorsel(n, "ING8_E81R_G04", [bant(2, 1, 0.12, ["I", "II"])]), cizim="Önce sırt sırta kızgın, sonra bankta gülen Elif ve Defne.", beceri="metin + resim ayrıntısı", uzun=True)

# 5
Q("Okuma · olumsuz kök", "orta", "resim",
  "Elif is reading her diary.\n\"Defne is my best friend. We met in the first grade. She is funny and honest. She never tells my secrets to anyone. Sometimes we disagree, but we always solve our problems by talking.\"\n**Which of the following is NOT true about Defne?**",
  "She sometimes tells Elif's secrets to others.",
  [("She met Elif in the first grade.", "Metinde var."), ("She is honest and funny.", "Metinde var."), ("She solves problems with Elif by talking.", "Metinde var.")],
  "'never' ifadesi sır saklamayı kesinleştirir.", "'She never tells my secrets to anyone.'", "Sır söylemesi metinle çelişir.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81R_G05"), cizim="Elif günlüğünü okuyor; duvarda Elif-Defne fotoğrafı.", beceri="metinden ayrıntı")

# 6
Q("Okuma · albüm", "kolay", "resim",
  "Look at the photos I–IV in Elif's photo album.\n**Which caption is correct for photo III?**",
  "Can and Defne were on stage at the school show.",
  [("Elif and Defne had a picnic in the park.", "Fotoğraf II'nin açıklaması."),
   ("Can and Emre spent the day at the beach.", "Fotoğraf I'in açıklaması."),
   ("Elif and Emre baked a cake in the kitchen.", "Fotoğraf IV'ün açıklaması.")],
  "Açıklama; kişi, yer ve etkinlikle (sahne, gitar) uyuşmalı.", "III: okul sahnesi, gitarlı Can, Defne.", "III sahne gösterisidir.",
  g=lambda n: gorsel(n, "ING8_E81R_G06", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 fotoğraflı albüm sayfası.", beceri="resim-açıklama eşleme", uzun=True)

# 7
Q("K7 Panel sıralama", "kolay", "resim",
  "Read the sentences and look at the pictures I, II and III.\na) Can thought about his friend and bought him a present.\nb) Can and Emre had a fight about a football game.\nc) Emre liked the present, and they became friends again.\n**Which sentences go with pictures I, II and III in order?**",
  "b – a – c",
  [("a – b – c", "Hediye düşüncesi kavgadan önce olamaz."), ("b – c – a", "Barışma, düşünmeden önce gelmiş."), ("c – a – b", "Sıra tersine çevrilmiş.")],
  "Kavga (kızgın yüz) → düşünme (balonda hediye) → barışma (gülen yüz).", "I kızgın, II düşünce balonu, III gülüyorlar.", "b – a – c.",
  g=lambda n: gorsel(n, "ING8_E81R_G07", [bant(3, 1, 0.13, ["I", "II", "III"])]), cizim="3 panel küslük-düşünme-barışma.", beceri="olay sırası")

# 8
Q("Grafikli · daire", "orta", "grafik",
  "100 students answered the question \"How do you usually spend time with your friends?\"\n(ball = doing sports, chess = playing games, camera = watching films, book = reading together)\n**According to the graph, which of the following is correct?**",
  "Twice as many students do sports as watch films.",
  [("Most students read books with their friends.", "Okuma en küçük dilim (%15)."),
   ("Playing games is less popular than watching films.", "Oyun %25, film %20."),
   ("Half of the students play games with their friends.", "Oyun %25; yarısı değil.")],
  "Dilim yüzdeleri karşılaştırılır.", "Spor %40, oyun %25, film %20, kitap %15.", "40 = 2 × 20.",
  g=lambda n: gorsel(n, "ING8_E81R_G08", G08S), cizim="Arkadaşlarla zaman geçirme daire grafiği.", beceri="daire grafiği yorumlama", uzun=True)

# 9
Q("Venn şeması", "kolay", "resim",
  "Can and Defne are good friends. The diagram shows their hobbies. The left circle is Can's, the right circle is Defne's.\n**Which sentence is correct?**",
  "Both of them like taking photos.",
  [("Defne likes playing chess.", "Satranç yalnız Can'ın dairesinde."),
   ("Can likes painting pictures.", "Boya paleti yalnız Defne'nin dairesinde."),
   ("Both of them play the guitar.", "Gitar yalnız Can'da.")],
  "Kesişim = ortak ilgi alanları (kamera, pizza).", "Ortak: kamera, pizza.", "İkisi de fotoğraf çekmeyi sever.",
  g=lambda n: gorsel(n, "ING8_E81R_G09"), cizim="Can-Defne Venn şeması.", beceri="Venn şemasıyla ortak özellik")

# 10
Q("Okuma · neden", "kolay", "resim",
  "Read Elif's text and look at the picture.\n\"My best friend Defne moved to İzmir last week because her father got a new job there. I miss her a lot, but we talk on the phone every evening. Next summer, I'm going to visit her.\"\n**Why did Defne move to İzmir?**",
  "Because her father started a new job there.",
  [("Because she wanted to live by the sea.", "Metinde geçmiyor."), ("Because she had an argument with Elif.", "Kavga yok; her akşam konuşuyorlar."),
   ("Because Elif is going to visit her next summer.", "Bu taşınmanın nedeni değil, sonraki plan.")],
  "Neden 'because' ile verilir.", "'because her father got a new job there'", "Babasının yeni işi.",
  g=lambda n: gorsel(n, "ING8_E81R_G10"), cizim="Otobüse binen Defne, el sallayan üzgün Elif.", beceri="metinden neden bulma")

# 11
Q("Görsel seçenek", "orta", "resim",
  "\"Emre forgot his lunch box today. At lunchtime, Can shared his sandwich with him. Emre was very happy.\"\n**Which picture shows what Can did?**",
  "III",
  [("I", "Hediye vermedi."), ("II", "Ders yardımı değil."), ("IV", "Yalnız mutluluğu gösterir; paylaşmayı göstermez.")],
  "Eylem = yiyeceğini paylaşmak.", "'gave him half of his food'", "Resim III (sandviç + iki yüz).",
  g=lambda n: gorsel(n, "ING8_E81R_G12", [bant(4, 1, 0.13, ["I", "II", "III", "IV"])]), cizim="4 panel: hediye, kitap, sandviç paylaşma, iki gülen yüz.", beceri="metin-resim")

# 12
Q("K1 Öncüllü", "zor", "resim",
  "Read the text and look at the pictures.\n\"Emre lives in Ankara and Defne lives in Antalya. They have never met, but they have been pen pals for two years. Emre writes about his school, and Defne writes about the beach near her house.\"\nI. Emre and Defne live in different cities.\nII. They meet every summer.\nIII. Defne writes about the beach.\n**Which of the statements above are correct?**",
  "I and III",
  [("I only", "III: 'the beach near her house' = deniz."), ("II and III", "'They have never met' II'yi yanlışlar."), ("I, II and III", "II metinle çelişir.")],
  "Metindeki 'never met' ifadesi kesin bilgi verir.", "Ankara/Antalya; hiç buluşmadılar; Defne sahili anlatıyor.", "I ve III doğru.",
  g=lambda n: gorsel(n, "ING8_E81R_G13", [bant(2, 1, 0.12, ["Emre", "Defne"])]), cizim="Okulda Emre, sahilde Defne, aralarında mektup.", beceri="metinden doğru-yanlış")

# 13
Q("Okuma · afiş", "kolay", "resim",
  "Look at the poster in Can's classroom.\nCan says: \"I never lend my pencils or my books to anyone.\"\n**Which rule does Can break?**",
  "Share your things.",
  [("Help each other with homework.", "Ödev yardımıyla ilgili bir şey söylemiyor."), ("Play fair in games.", "Oyundan söz etmiyor."),
   ("Remember your friends' birthdays.", "Doğum gününden söz etmiyor.")],
  "Ödünç vermemek = paylaşmamak.", "Can kalem ve kitaplarını paylaşmıyor.", "Paylaşma kuralını çiğniyor.",
  g=lambda n: gorsel(n, "ING8_E81R_G14", G14R), cizim="Panoda dört kurallı arkadaşlık afişi.", beceri="kural-davranış eşleme")

# 14
Q("Tablo · okuma", "zor", "resim",
  "The table shows what three friends do for their friends. (Rows from top: Elif, Emre, Defne; ✓ = does, ✗ = doesn't)\nEce writes: \"My friend doesn't help me with my homework, and he never gives me presents. But he always shares his sandwiches and plays football with me.\"\n**Who is Ece writing about?**",
  "Emre",
  [("Elif", "Elif ödevde yardım ediyor ve hediye veriyor; ayrıca 'he' denmiş."), ("Defne", "Defne sandviç paylaşmıyor; 'he' ile uyuşmaz."),
   ("Can", "Can tabloda yok.")],
  "Dört bilginin tümü aynı satırda doğrulanmalı.", "Emre: kitap ✗, sandviç ✓, top ✓, hediye ✗.", "Ece Emre'yi anlatıyor.",
  g=lambda n: gorsel(n, "ING8_E81R_G15"), cizim="3 arkadaş × 4 davranış tik/çarpı tablosu.", beceri="tablo + metin eşleme")

# 15
Q("Ana fikir", "orta", "metin",
  "\"Real friends are not always the people who agree with you. Sometimes they tell you the truth even when you don't want to hear it. In this way, they help you become a better person.\"\n**What is the main idea of the text?**",
  "A true friend is honest with you.",
  [("Friends should always agree with each other.", "Metin bunun tersini söylüyor."), ("You should have a lot of friends.", "Sayıdan söz edilmiyor."),
   ("Good friends give presents.", "Hediye geçmiyor.")],
  "Ana fikir, metnin bütününü kapsayan cümledir.", "'tell you the truth'", "Gerçek arkadaş dürüsttür.", g=None, beceri="ana fikir bulma")

# 16
Q("Okuma · ayrıntı", "kolay", "metin",
  "\"Kerem is new at school. On his first day, nobody talked to him at break. Then Ali came and asked him to play basketball. Now they are best friends.\"\n**Which of the following is true?**",
  "Ali was friendly to Kerem on his first day.",
  [("Kerem talked to everyone at break.", "Kimse onunla konuşmadı."), ("Kerem asked Ali to play basketball.", "Daveti Ali yaptı."),
   ("Ali and Kerem were friends before school.", "Kerem okulda yeni.")],
  "Kim, kime, ne yaptı soruları metinden doğrulanır.", "Ali, Kerem'i basketbola davet etti.", "Ali ilk gün dostça davrandı.", g=None, beceri="ayrıntı bulma")

# 17
Q("Bağlamdan anlam", "orta", "metin",
  "\"My friend Zeynep is very reliable. She always keeps her promises, and she is never late.\"\n**What does 'reliable' mean in the text?**",
  "someone you can trust",
  [("someone who is very funny", "Metindeki ipuçları (söz tutma, dakiklik) mizahla ilgili değil."),
   ("someone who is lazy", "Söz tutan, geç kalmayan biri tembel değildir."), ("someone who talks a lot", "Konuşkanlıkla ilgili ipucu yok.")],
  "Bilinmeyen sözcük, ardından gelen açıklamalarla tahmin edilir.", "'keeps her promises, never late'", "Güvenilir biri.", g=None, beceri="bağlamdan sözcük anlamı")

# 18
Q("Okuma · karşılaştırma", "zor", "metin",
  "\"Ece and Zeynep are best friends, but they are very different. Ece is outgoing and loves parties, while Zeynep is shy and prefers reading at home. Ece is good at maths, so she helps Zeynep with her homework. Zeynep is creative, so she helps Ece with her art projects.\"\n**Which of the following is correct?**",
  "They help each other in different areas.",
  [("Both of them love going to parties.", "Yalnız Ece partileri sever."), ("Zeynep helps Ece with maths.", "Matematikte Ece yardım eder."),
   ("Ece is shy, but she is very creative.", "Utangaç ve yaratıcı olan Zeynep.")],
  "'while' ve 'so' ile kurulan karşılaştırma ve sonuçlar izlenir.", "Ece → matematik yardımı; Zeynep → sanat yardımı.", "Farklı derslerde birbirlerine yardım ediyorlar.",
  g=None, beceri="karşılaştırmalı okuma", uzun=True)

# 19
Q("Yazarın amacı", "orta", "metin",
  "\"Hey Emre, I'm sorry about yesterday. I shouldn't have laughed at your drawing. You are my best friend, and I don't want to lose you. Can we meet after school? – Can\"\n**Why did Can write this message?**",
  "to apologize and make up with his friend",
  [("to invite Emre to a drawing course", "Kurs daveti yok."), ("to thank Emre for a present", "Teşekkür yok."),
   ("to tell Emre about a funny drawing", "Resme güldüğü için özür diliyor.")],
  "Mesajın amacı ilk cümledeki işlevden (özür) çıkarılır.", "'I'm sorry… I don't want to lose you.'", "Özür dileyip barışmak.", g=None, beceri="yazarın amacı")

# 20
Q("Okuma · çıkarım", "zor", "metin",
  "\"Selin's best friend Ayşe moved to another city. At first, Selin felt very lonely. Then she joined the school drama club, and she met Ece and Kerem there. Now she spends most of her free time with them, but she still calls Ayşe every weekend.\"\n**What can we understand from the text?**",
  "Selin made new friends, but she didn't forget her old friend.",
  [("Selin stopped talking to Ayşe.", "Her hafta sonu arıyor."), ("Ayşe joined the drama club with Selin.", "Ayşe başka şehre taşındı."),
   ("Selin still feels very lonely.", "'At first' yalnızlığın geçtiğini gösterir.")],
  "'At first… Then… Now… but still' zaman akışı çıkarım yapmayı sağlar.", "Yeni arkadaşlar + Ayşe'yi her hafta arama.", "Yeni arkadaş edindi, eskisini unutmadı.",
  g=None, beceri="çıkarım", uzun=True)

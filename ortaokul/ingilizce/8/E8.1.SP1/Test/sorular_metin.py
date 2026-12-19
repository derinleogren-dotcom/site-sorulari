# E8.1.SP1 · 20 soru. Karakterler: Can (mor kapüşonlu, gözlüklü), Elif (sarı kazak), Defne (kırmızı ceket), Emre (çizgili tişört).
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(BURA, "..", "..", "_onarim")); import onar8 as O8   # denetim ing78 onarımı
G06K = [(0.325, 0.19, 0.205, 0.10), (0.37, 0.32, 0.2, 0.10), (0.325, 0.45, 0.205, 0.14), (0.37, 0.63, 0.2, 0.10), (0.325, 0.75, 0.205, 0.10)]
GUN7 = [kutu(0.25 + i * 0.103, 0.25, 0.103, 0.07, g, kalin=True, maks=30) for i, g in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])]
G04S = [kutu(x, y - 0.09, 0.11, 0.08, v, kalin=True, maks=44) for x, y, v in [(0.2, 0.18, "6"), (0.38, 0.37, "4"), (0.56, 0.46, "3"), (0.74, 0.56, "2")]]
G15B = [kutu(0.05, 0.05, 0.2, 0.1, "Name", kalin=True, maks=40), kutu(0.25, 0.05, 0.35, 0.1, "Reason / Note", kalin=True, maks=40), kutu(0.6, 0.05, 0.35, 0.1, "Answer", kalin=True, maks=40)]

# 1
Q("K2 En uygun açıklama", "kolay", "resim",
  "Look at the pictures. On Saturday, Elif asks Defne: \"Why didn't you go to the park?\"\n**What does Defne say?**",
  "Because it was raining, so we played chess at home.",
  [("Because it was sunny and too hot outside.", "Resim I'de yağmur bulutu var; güneşli değil."),
   ("Because I was ill, so I stayed in bed all day.", "Resim II'de Defne yatakta değil, satranç oynuyor."),
   ("Because we didn't have a chess board at home.", "Resim II'de satranç tahtası var; çelişki.")],
  "Neden (yağmur) ve sonuç (evde satranç) iki panelden okunur.", "I: parkta yağmur; II: Defne ve Emre evde satranç oynuyor.",
  "Yağmur nedeniyle evde satranç oynadılar.",
  g=lambda n: gorsel(n, "ING8_E81SP_G01", [bant(2, 1, 0.12, ["I", "II"])]), cizim="I yağmurlu park, II evde satranç.", beceri="because/so ile açıklama")

# 2
Q("K6 Eşleştirme", "orta", "resim",
  "Four students were late for school. Look at the pictures and read their explanations.\na) The traffic lights were red for a long time, so I waited.\nb) I'm sorry. I overslept because my alarm didn't ring.\nc) I missed the bus, so I walked to school.\nd) I had to help my grandma with her shopping.\n**Which of the following matches them correctly?**",
  "I–c, II–a, III–b, IV–d",
  [("I–a, II–c, III–b, IV–d", "Otobüs ile trafik ışığı panellerini karıştırma."),
   ("I–c, II–a, III–d, IV–b", "Saat ve uykulu yüzü büyükanne paneliyle karıştırma."),
   ("I–c, II–b, III–a, IV–d", "Trafik ışığını alarmla karıştırma.")],
  "Her açıklamanın anahtar sözcüğü (bus, traffic lights, alarm, grandma) bir panelde görülür.", "I: kalkan otobüs; II: trafik ışığı; III: saat ve şaşkın yüz; IV: büyükanneye alışveriş yardımı.",
  "Doğru eşleştirme I–c, II–a, III–b, IV–d.",
  g=lambda n: gorsel(n, "ING8_E81SP_G02", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel geç kalma nedeni.", beceri="açıklamayı resimle eşleme")

# 3
Q("K2 En uygun açıklama", "kolay", "resim",
  "The teacher asks Emre: \"Why didn't you do your homework, Emre?\" Look at Emre's thought bubble.\n**What is Emre's best answer?**",
  "I'm sorry. I couldn't do it because I went to the doctor yesterday.",
  [("I did it, but I forgot it at home.", "Düşünce balonunda doktor var; unutma gerekçesi resimle uyuşmaz."),
   ("Because I watched a film all evening.", "Resimde film yok; ayrıca kabul edilebilir bir özür değil."),
   ("Yes, I did. Here it is.", "Ödevi yapmadığı soruyla çelişir.")],
  "Özür + resme uygun gerekçe.", "Emre'nin balonunda doktor portresi.", "Doktora gittiği için ödev yapamadı.",
  g=lambda n: O8.emre_doktor(GD, n), cizim="Sınıfta Emre ve öğretmen; balonda doktor.", beceri="özür + gerekçe", uzun=True)

# 4
Q("K1 Öncüllü · grafikli", "zor", "grafik",
  "Some classmates couldn't come to Elif's party. The graph shows their reasons.\n(books = studying for an exam, grandma = visiting family, ball = a football match, doctor = being ill)\nI. Fifteen students couldn't come to the party.\nII. The most common reason was studying for an exam.\nIII. More students had a football match than visited their families.\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "II'yi gözden kaçırma: en uzun çubuk kitaplar (6)."),
   ("II and III", "Maç 3, aile ziyareti 4; III yanlış. I'deki toplamı (6+4+3+2=15) hesaplamama."),
   ("I, II and III", "Maç ve aile çubuklarını karıştırma.")],
  "Toplam = çubukların toplamı; en sık neden = en uzun çubuk.", "6 + 4 + 3 + 2 = 15; ders çalışma 6, aile 4, maç 3, hastalık 2.",
  "I ve II doğru, III yanlış.",
  g=lambda n: O8.grafik_parti(GD, n), cizim="Partiye gelememe nedenleri sütun grafiği.", beceri="grafikten gerekçe yorumlama")

# 5
Q("K7 Panel-cümle sıralama", "orta", "resim",
  "Look at the pictures I–IV and read the sentences.\na) Thank you, everyone!\nb) Defne, would you like to join the talent show with me?\nc) Look! There's a talent show at school next week.\nd) Hello, everyone! We are Can and Defne, and we are going to sing a song.\n**Which sentences go with pictures I, II, III and IV in order?**",
  "c – b – d – a",
  [("b – c – d – a", "Davet afişi görmeden önce yapılmış olur."),
   ("c – b – a – d", "Teşekkür ile sahneye çıkış yer değiştirmiş."),
   ("c – d – b – a", "Sahne tanıtımını davetten önceye koyma.")],
  "Afişi görme → davet → sahnede tanıtım → alkış/teşekkür.", "I pano; II Can Defne ile konuşuyor; III sahne; IV alkış.",
  "Doğru sıra c – b – d – a.",
  g=lambda n: gorsel(n, "ING8_E81SP_G05", [bant(2, 2, 0.12, ["I", "II", "III", "IV"])]), cizim="4 panel: afiş, davet, sahne, alkış.", beceri="konuşmayı sıraya koyma")

# 6
Q("K8 Boşluk doldurma", "orta", "resim",
  "Elif and Emre are messaging. Look at the chat and Emre's thought bubble.\n**Which of the following completes Emre's missing message?**",
  "My grandpa is ill, so I'm visiting him tonight.",
  [("I have a football match tonight.", "Elif'in son mesajındaki 'he' ve 'get well' hastalığa işaret eder."),
   ("Sure! What time does the film start?", "Emre zaten 'I'm afraid not' dedi; kabul çelişir."),
   ("Because my grandpa is coming to the cinema too.", "Gelemediğini açıklamıyor; 'get well soon' ile çelişir.")],
  "Eksik açıklama, sonraki mesajla (iyi dilek) ve düşünce balonuyla (dede) tutarlı olmalı.", "Elif: 'Oh no! I hope he gets well soon.'; balonda dede.",
  "Dedesi hasta olduğu için ziyarete gidiyor.",
  g=lambda n: gorsel(n, "ING8_E81SP_G06", [kutu(*G06K[0], "Are you coming to the cinema tonight?", maks=30), kutu(*G06K[1], "I'm afraid not.", maks=30),
                                         kutu(*G06K[2], "Why? What happened?", maks=30), kutu(*G06K[3], "?", maks=40), kutu(*G06K[4], "Oh no! I hope he gets well soon.", maks=30)]),
  cizim="Elif–Emre sohbeti; Emre'nin balonunda dede.", beceri="eksik açıklamayı tamamlama")

# 7
Q("K5 Çok sütunlu · tablo", "zor", "resim",
  "Look at Defne's plan for next week. (camera = photography club, book = reading club)\n**Emre:** Can you come to the cinema with me on Tuesday?\n**Which is the best answer for Defne?**",
  "Sorry, I have my photography club on Tuesday. How about Wednesday?",
  [("Sorry, I have a guitar lesson on Tuesday. How about Wednesday?", "Gitar pazartesi; salı fotoğraf (kamera)."),
   ("Sorry, I have my photography club on Tuesday. How about Thursday?", "Perşembe kitap okuma ile dolu."),
   ("Sure! I'm free on Tuesday. See you then.", "Salı kutusunda kamera var; boş değil.")],
  "Doğru gerekçe (salı = kamera) + boş güne öneri (çarşamba ya da cumartesi).", "Pzt gitar, Salı kamera, Çarş boş, Perş kitap, Cuma pizza, Cmt boş, Paz büyükanne.",
  "Salı fotoğraf kulübü var; çarşamba boş.",
  g=lambda n: gorsel(n, "ING8_E81SP_G07", GUN7), cizim="Defne'nin 7 günlük ikonlu planı.", beceri="gerekçe + alternatif öneri", uzun=True)

# 8
Q("K2 En uygun soru", "kolay", "resim",
  "Elif goes to Can's house. Can's mother opens the door. Look at the picture.\n**What does Elif ask?**",
  "Hello, Mrs. Yılmaz. Is Can at home?",
  [("Where is the library?", "Anne 'he isn't' diyor; soru bir kişiyi sormalı."),
   ("Would you like to come to the park?", "Davet; anneye yöneltilmesi ve yanıt uyuşmaz."),
   ("What is Can doing at the library?", "Kütüphane bilgisini Elif henüz bilmiyor; yanıt 'he isn't' ile başlamaz.")],
  "Yanıt 'I'm sorry, he isn't' → soru 'Is he at home?' biçiminde.", "Anne: 'I'm sorry, he isn't. He went to the library an hour ago.'",
  "Elif, Can'ın evde olup olmadığını sorar.",
  g=lambda n: gorsel(n, "ING8_E81SP_G08", [balon(*B2[0], "?"), balon(*B2[1], "I'm sorry, he isn't. He went to the library an hour ago.")]), cizim="Kapıda Elif ve Can'ın annesi.", beceri="basit bilgi sorma")

# 9
Q("K13 Görüş değerlendirme", "orta", "resim",
  "Emre (left) and Can (right) can't come to Defne's picnic on Saturday. Look at their thought bubbles and read the comments.\n**Elif:** Emre has a football match.\n**Ali:** Can is going to the football match with Emre.\n**Kerem:** Can has to study for an exam.\n**Ece:** Both boys are visiting their families.\n**Whose comments are correct?**",
  "Elif and Kerem",
  [("Elif and Ali", "Can'ın balonunda top değil kitaplar var."),
   ("Kerem and Ece", "Resimde aile ziyareti yok."),
   ("Ali and Ece", "İki balonu da yanlış okuma.")],
  "Her yorum, ilgili kişinin düşünce balonuyla doğrulanır.", "Emre: futbol topu; Can: kitaplar.",
  "Elif ve Kerem doğru.",
  g=lambda n: gorsel(n, "ING8_E81SP_G09"), cizim="Emre (top) ve Can (kitaplar) düşünce balonlu.", beceri="gerekçeleri doğrulama")

# 10
Q("K9 Doğru/Yanlış dizisi", "kolay", "resim",
  "Yesterday Can shouted at Elif and Emre. Today he says: \"I'm sorry I shouted at you. I was angry because I failed my maths test.\" Look at the pictures.\nI. In picture I, Can is alone and sad.\nII. Can explains why he was angry.\nIII. In picture II, his friends don't accept his apology.\n**Which of the following is correct?**",
  "T – T – F",
  [("T – F – F", "Can 'because I failed my maths test' diyerek nedeni açıklıyor."),
   ("F – T – F", "Resim I'de Can tek başına ve üzgün."),
   ("T – T – T", "Resim II'de arkadaşlarıyla gülümsüyor; özür kabul edilmiş.")],
  "Öncesi/sonrası paneli ve özür cümlesi birlikte okunur.", "I: üzgün yüz, tek; II: gülen yüz, üç arkadaş.",
  "I doğru, II doğru, III yanlış.",
  g=lambda n: gorsel(n, "ING8_E81SP_G10", [bant(2, 1, 0.12, ["I", "II"])]), cizim="Önce/sonra: yalnız üzgün Can → arkadaşlarıyla mutlu.", beceri="özür ve gerekçe yorumlama")

# 11
Q("K2 Resimle doğrulama", "orta", "resim",
  "Elif calls Defne: \"Would you like to go shopping with me now?\" Look at the picture.\n**What explanation does Defne give?**",
  "Sorry, I can't. I'm helping my mum make salad for dinner.",
  [("Sorry, I can't. I'm baking a birthday cake.", "Tezgâhta pasta yok; salata ve ekmek var."),
   ("Sorry, I can't. I'm cleaning my room.", "Defne mutfakta, odasında değil."),
   ("Sorry, I can't. I'm cooking pizza with my dad.", "Resimde baba değil anne var; pizza yok.")],
  "Gerekçe, resimdeki kişi, yer ve nesnelerle uyuşmalı.", "Mutfakta Defne ve annesi; masada salata ve ekmek.",
  "Annesine salata yapmada yardım ediyor.",
  g=lambda n: gorsel(n, "ING8_E81SP_G11"), cizim="Mutfakta Defne ve annesi; salata, ekmek.", beceri="resme uygun gerekçe", uzun=True)

# 12
Q("Görsel seçenek", "orta", "resim",
  "**Emre:** Why weren't you at school yesterday, Can?\n**Can:** I felt very ill and had a high fever, so my mum took me to see someone. Now I feel better.\n**Whom did Can see?**",
  "B",
  [("A", "Hava durumu kişi değil; Can hastalıktan söz ediyor."),
   ("C", "Otobüs ulaşım aracı; kimi gördüğünü göstermez."),
   ("D", "Büyükanne ziyareti hastalık tedavisiyle ilgili değil.")],
  "Hastalık + ateş → doktor.", "Can: 'very ill… high fever… took me to see someone'.",
  "Can doktora gitti (B).",
  g=lambda n: gorsel(n, "ING8_E81SP_G12", [bant(4, 1, 0.13, ["A", "B", "C", "D"])]), cizim="4 panel: yağmur, doktor, otobüs, büyükanne.", beceri="gerekçeden sonuca")

# 13
Q("K10 Uyumsuz cümle", "orta", "resim",
  "Elif is giving a short talk at school.\n(I) Today I want to tell you why I love our school library. (II) First, it is very quiet, so I can study there. (III) My brother plays football every weekend. (IV) Also, it has a lot of interesting books because our teachers buy new ones every month.\n**Which sentence does NOT fit Elif's talk?**",
  "III",
  [("I", "Konuyu tanıtan giriş cümlesi."), ("II", "Birinci gerekçe (sessizlik)."), ("IV", "İkinci gerekçe (kitaplar).")],
  "Konuşma tek konuya (kütüphaneyi sevme gerekçeleri) bağlı olmalı.", "III, kütüphaneyle ilgisiz.",
  "III konuşmanın akışını bozar.", kt="olumsuz",
  g=lambda n: gorsel(n, "ING8_E81SP_G13", [balon(0.56, 0.04, 0.38, 0.18, "Hello, everyone!")]), cizim="Sahnede konuşan Elif.", beceri="gerekçeli konuşmayı yapılandırma")

# 14
Q("K1 Öncüllü · tablo", "zor", "resim",
  "Ece invited her friends to the science fair on Saturday. The table shows their reasons or notes and their answers. (Rows from top: Can, Elif, Emre, Defne)\nI. Two friends accepted Ece's invitation.\nII. Emre refused because he is visiting his grandma.\nIII. Can is going to bring a present to the fair.\n**Which of the statements above are correct?**",
  "I and II",
  [("I only", "Emre satırında büyükanne + çarpı; II doğru."),
   ("II and III", "Hediye ikonu Defne'nin satırında; III yanlış."),
   ("I, II and III", "Satırları karıştırma.")],
  "Her satır: kişi + plan + yanıt (tik = kabul, çarpı = ret).", "Can: kitap ✗; Elif: pasta ✓; Emre: büyükanne ✗; Defne: hediye ✓.",
  "I ve II doğru.",
  g=lambda n: gorsel(n, "ING8_E81SP_G15", G15B), cizim="Portre × plan × yanıt tablosu.", beceri="tablodan kabul/ret ve gerekçe")

# 15
Q("Soru bulma", "kolay", "metin",
  "**Defne:** ______\n**Emre:** Because I want to be a vet in the future.\n**Which question does Defne ask?**",
  "Why do you love animals so much?",
  [("What do you want to be?", "Bu soruya 'A vet.' denir; 'Because…' ile başlanmaz."),
   ("When is your next lesson?", "Zaman sorusu; yanıt neden bildiriyor."),
   ("Where do you live?", "Yer sorusu; yanıtla ilgisiz.")],
  "'Because' ile başlayan yanıt 'Why' sorusuna verilir.", "Yanıt: 'Because I want to be a vet.'", "'Why…?' sorusu doğrudur.", g=None, beceri="neden sorusu kurma")

# 16
Q("Bağlam · uzun şıklı", "orta", "metin",
  "Emre wants to join the swimming course at the sports centre. He wants to learn the days of the course and its price.\n**Which questions should he ask?**",
  "Which days is the course on, and how much does it cost?",
  [("Is the course fun, and are the teachers nice?", "Görüş soruyor; gün ve fiyat yok."),
   ("Where is the sports centre, and what time does it close?", "Yer ve kapanış saati; istenen bilgi değil."),
   ("Can I swim now, and do you have a big pool?", "İzin ve havuz sorusu; gün ve fiyat yok.")],
  "Bilgi sorusu, öğrenilmek istenen bilgiye (gün, fiyat) uygun soru sözcüğüyle kurulur.", "İstenen: günler + ücret.",
  "Which days…? / How much…? doğru sorular.", g=None, beceri="hedefli bilgi sorma", uzun=True)

# 17
Q("Bağlaç boşluğu", "kolay", "metin",
  "Can: I didn't go to school yesterday (1) ______ I had a fever, (2) ______ I stayed in bed all day.\n**Which of the following completes the sentence?**",
  "(1) because – (2) so",
  [("(1) so – (2) because", "Neden ve sonuç bağlaçlarını ters kullanma."),
   ("(1) but – (2) or", "Zıtlık ve seçenek bağlaçları anlamı bozar."),
   ("(1) because – (2) but", "Yatakta kalmak ateşin sonucudur; 'but' zıtlık bildirir.")],
  "because → neden; so → sonuç.", "Ateş = neden; okula gitmemek ve yatakta kalmak = sonuç.",
  "(1) because, (2) so.", g=None, beceri="because/so ile açıklama")

# 18
Q("Okuma · olumsuz kök", "zor", "metin",
  "Read Can's e-mail.\n\"Hi Ece, thanks for inviting me to your camping trip. I'm really sorry, but I can't come. First, my cousins are visiting us this weekend. Also, I have a big science project, and I need to finish it by Monday. My parents also think the weather will be too cold for camping. I hope you have a great time! Can\"\n**Which of the following is NOT one of Can's reasons?**",
  "He doesn't like camping.",
  [("His cousins are coming to his house.", "E-postada geçen gerekçe."),
   ("He has to finish a project.", "E-postada geçen gerekçe."),
   ("The weather may be too cold.", "Ailesinin düşüncesi olarak geçen gerekçe.")],
  "Metinde açıkça verilen gerekçeler ile metinde olmayan çıkarım ayrılır.", "Gerekçeler: kuzenler, proje, soğuk hava.",
  "Kampı sevmediğini söylemiyor.", kt="olumsuz", g=None, beceri="metinden gerekçe bulma")

# 19
Q("İşlev bulma", "kolay", "metin",
  "**Which of the following sentences gives an explanation?**",
  "I'm late because the bus broke down.",
  [("Would you like to come with us?", "Davet."), ("Could you tell me the time, please?", "Bilgi isteme."), ("Thank you very much for the gift.", "Teşekkür.")],
  "Açıklama/gerekçe 'because' ile bir durumun nedenini verir.", "Yalnız bir cümlede neden var.", "Gerekçe veren cümle otobüs cümlesidir.", g=None, beceri="açıklama işlevini tanıma")

# 20
Q("Bağlam · çıkarım", "zor", "metin",
  "**Elif:** Mum, can I go to Defne's party tonight?\n**Mum:** But you have an English exam tomorrow.\n**Elif:** I know, but I studied all week.\n**Mum:** OK, but come home before 9 p.m., please.\n**Elif:** Actually, I'll stay at home. I want to sleep early before the exam.\n**Why does Elif decide not to go to the party?**",
  "She wants to be rested for her exam.",
  [("Her mum doesn't let her go.", "Annesi izin veriyor ('OK')."),
   ("She hasn't studied for the exam.", "'I studied all week' diyor."),
   ("The party finishes after 9 p.m.", "Partinin bitiş saati verilmemiş.")],
  "Karar, konuşmacının son açıklamasındaki gerekçeye dayanır.", "Elif: 'I want to sleep early before the exam.'",
  "Sınav öncesi erken uyumak istiyor.", g=None, beceri="gerekçeyi çıkarma")

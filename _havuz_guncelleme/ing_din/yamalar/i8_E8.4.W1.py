# İngilizce 8 · E8.4.W1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Boş satır, önceki soruya yanıt vermeli ve sonraki mesaja yol açmalıdır.", "'Are you free tomorrow?' sorusu ile 'Let's go cycling in the park.' önerisi arasında.", "Elif 'Yes, I am. Why?' yazmalıdır.",
  **sec("C", "Yes, I am. Why?", [("No, I'm not. Sorry.", "Soruya uyar; sonraki öneri ve 'Great idea!' ile çelişir."), ("Yes, I did. And you?", "'Are you…?' sorusuna 'did' ile yanıt verir."), ("At ten. Is that OK?", "Son mesajdaki saati görür; henüz bir plan yapılmadı.")])),
2: X("Telefon konuşması açılış → istek → kabul → teşekkür ve veda sırasıyla yazılır.", "II telefonu açar, I kendini tanıtıp yardım ister, IV kabul eder, III teşekkür eder.", "Doğru sıra II – I – IV – III'tür.",
  dict(A="Arayanın önce konuştuğunu sanır; önce açan 'Hello?' der.", C="'Of course' yanıtını, istek söylenmeden önce yazar.", D="Teşekkürü, yardım kabul edilmeden önce yazar.")),
3: X("Konuşma, durumdaki kişiye, güne ve amaca birlikte uymalıdır.", "Doğum günü olan Ali; gün cuma; amaç Zeynep'i davet etmek.", "Daveti doğru günle yapıp kabul eden konuşma A'dır.",
  **sec("A", "Ali: Hi Zeynep! Would you like to come to my birthday party on Friday? / Zeynep: I'd love to! What time?", [
    ("Ali: Hi Zeynep! Would you like to come to your birthday party on Friday? / Zeynep: I'd love to! What time?", "'My' ile 'your' farkını görmez; doğum günü Ali'nindir."),
    ("Ali: Hi Zeynep! Did you come to my birthday party on Friday? / Zeynep: Yes, I did! It was great.", "Partinin henüz yapılmadığını atlar, geçmiş zamanı seçer."),
    ("Ali: Hi Zeynep! Would you like to come to my birthday party on Friday? / Zeynep: You're welcome! Goodbye.", "Daveti denetler, Zeynep'in yanıtının davete uymadığına bakmaz.")])),
4: X("'Not' ile kurulan geniş zaman cümlesinde 'be' fiili bulunmalıdır.", "II: 'she not at home' → 'she's not / she isn't at home'.", "Dilbilgisi hatası II. satırdadır.",
  dict(A="'Can I speak to…?' kalıbını hatalı sanır; kullanım doğrudur.", C="'Leave a message' yerine 'take' gerektiğini düşünür; arayan mesaj bırakır.", D="'Go ahead' ifadesini eksik cümle sanır; 'buyurun' demektir.")),
5: X("Soru en çok kullanılan yolu sorar; en yüksek sütunun adı ve sayısı birlikte yazılır.", "Görüntülü arama 12, mesaj 9, telefon araması 7, e-posta 2.", "Ece 'Video calls. Twelve students…' yazmalıdır.",
  **sec("B", "Video calls. Twelve students use them most.", [("Phone calls. Seven students use them most.", "Sayıyı doğru okur, en yüksek sütunu seçmez."), ("Text messages. Nine students use them most.", "İkinci yüksek sütunu birinci sanır."), ("E-mails. Twelve students use them most.", "En yüksek değeri bulur, yanlış sütunun adını yazar.")])),
6: N("KG15", "diş kliniğini arama ödevi", "'banka şifresi' maddesi cevabı ele veriyordu",
  "Ms. Aydın wants these three things in a phone conversation about an appointment:\nI. The caller says who he is.\nII. The receptionist offers another day.\nIII. The caller gives his phone number.\nTuna writes the conversation on his card.\n\n**Which of the things on Ms. Aydın's list are in Tuna's conversation?**",
  "D", "I, II and III", [("I and II", "Son satırdaki rakamların telefon numarası olduğunu görmez."), ("I and III", "'How about Monday?' sorusunun yeni gün önerisi olduğunu atlar."), ("II and III", "'This is Tuna Ak' cümlesiyle kendini tanıttığını kaçırır.")],
  "Listedeki her madde, konuşmadaki bir satırla eşlenir.", "'This is Tuna Ak' → I; 'How about Monday at four?' → II; '0555…' → III.", "Üç madde de konuşmada vardır.",
  uyaran="belge", gorsel_islev="Tuna'nın yazdığı konuşma yalnız karttadır.",
  g=lambda y: K8.ekran(y, "At the dental clinic", [["Clinic", "Smile Dental Clinic. Good morning."], ["Tuna", "Hello, this is Tuna Ak. Can I see the dentist on Friday?"], ["Clinic", "I'm afraid we're full. How about Monday at four?"], ["Tuna", "Monday is fine. You can call me on 0555 000 08 08."]], tur="tahta", H=800)),
7: X("Kapanış satırı, kararlaştırılan yeri ya da saati onaylayıp vedalaşır.", "Defne'nin son mesajı: 'At the bus stop at nine.'", "Emre 'OK! See you at the bus stop then. Bye!' yazar.",
  **sec("C", "OK! See you at the bus stop then. Bye!", [("OK! See you at the museum gate then. Bye!", "Gezilecek yeri buluşma yeri sanır."), ("OK! What time shall we meet there? Bye!", "Saatin aynı mesajda verildiğini atlar."), ("OK! I'll see you on Sunday then. Bye!", "Gezinin cumartesi olduğunu gözden kaçırır.")])),
8: X("Rol kartındaki bütün görevler konuşmada yer almalıdır.", "Kart: cumartesi açılış saatini ve bilet fiyatını sor.", "İki soruyu da doğru soran konuşma A'dır.",
  **sec("A", "Kerem: What time do you open on Saturdays? / Centre: At 8 a.m. / Kerem: And how much is a ticket? / Centre: It's 50 liras.", [
    ("Kerem: What time do you close on Saturdays? / Centre: At 8 p.m. / Kerem: And how much is a ticket? / Centre: It's 50 liras.", "Fiyat sorusunu denetler, 'opening' yerine kapanışın sorulduğunu görmez."),
    ("Kerem: What time do you open on Saturdays? / Centre: At 8 a.m. / Kerem: And how many tickets do you have? / Centre: Fifty.", "'Ticket' sözcüğünü bulur, 'how much' ile 'how many'yi karıştırır."),
    ("Kerem: How much is a ticket on Sundays? / Centre: It's 50 liras. / Kerem: And what time do you open? / Centre: At 8 a.m.", "İki soruyu da görür, günün cumartesi olması gerektiğini atlar.")])),
9: X("Cümle büyük harfle başlar, özel ad büyük yazılır, soru cümlesi soru işaretiyle biter.", "Cümle başları 'Hello' ve 'Is'; özel adlar 'Defne' ve 'Kerem'; ikinci cümle soru.", "Bütün kurallara uyan satır D'dir.",
  **sec("D", "Hello, this is Defne. Is Kerem there?", [("hello this is Defne, is Kerem there?", "İlk harfi küçük yazar, iki cümleyi virgülle birbirine bağlar."), ("Hello, this is Defne. Is Kerem there.", "İkinci cümlenin soru olduğunu, noktayla bitmediğini görmez."), ("Hello This is Defne. is Kerem there?", "Selamdan sonra virgül koymaz, noktadan sonra küçük harf kullanır.")])),
10: X("Boş satır hem önceki davete yanıt vermeli hem sonraki 'feel better' dileğini açıklamalıdır.", "Davet: 'Can you come to the cinema?' Sonra: 'I hope you feel better soon!'", "Zeynep hasta olduğu için gelemeyeceğini yazmıştır.",
  **sec("C", "Sorry, I can't. I'm ill.", [("Sorry, I can't. I'm busy.", "Reddi bulur, 'feel better' dileğinin hastalık gerektirdiğini atlar."), ("Yes, I'd love to. Thanks!", "Davete uyar; ardından gelen geçmiş olsun dileğiyle bağdaşmaz."), ("Yes, I can. I feel great!", "'Feel' sözcüğüne bakar, dileğin anlamını tersine çevirir.")])),
11: N("KG7", "spor mağazası stok tablosu", "piknik getirme tablosu üç birimde tekrar ediyor",
  "Elif is writing a phone conversation at a sports shop. She uses this stock table for the assistant's answers:\nCustomer: Hello. Do you have the white trainers in size 38?\nAssistant: ______\n\n**Which line should Elif write for the assistant?**",
  "B", "I'm sorry, we don't. We have the black ones in that size.", [
    ("Yes, we do. We have the white and black ones in that size.", "Siyahın tikine bakar, beyaz sütunundaki çarpıyı görmez."),
    ("I'm sorry, we don't. We have the blue ones in that size.", "Beyazı doğru okur, mavi sütununda alt satıra kayar."),
    ("I'm sorry, we don't. We have the white ones in size 40.", "Beyaz sütununu izler, 40 numarada da çarpı olduğunu atlar.")],
  "Görevlinin yanıtı, 38 numara satırı ile renk sütunlarının kesiştiği hücrelere göre yazılır.", "38: siyah ✓, beyaz ✗, mavi ✗. Beyaz yalnız 39'da var.", "Beyaz yoktur, aynı numarada siyah vardır.",
  uyaran="tablo", gorsel_islev="Hangi numara ve rengin bulunduğu yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Trainers · in the shop today", ["Size", "black", "white", "blue"], [["38", "OK", "X", "X"], ["39", "X", "OK", "OK"], ["40", "OK", "X", "OK"]], ilk_gen=0.2, renk="mavi", H=720)),
12: N("KG17", "radyo canlı yayını", "SI1'deki kütüphane araması ile aynı",
  "Defne is writing a conversation about a call to a radio programme:\nPresenter: You're live on Radio Genç! Who are you, and where are you calling from?\nDefne: ______\nPresenter: Oh, the weather must be hot there now! Which song would you like?\n\n**Which line completes Defne's conversation?**",
  "A", "Hi! I'm Defne, and I'm calling from Antalya.", [
    ("Hi! I'm Defne, and I'm calling from my mobile.", "'Where' sorusunu telefon türü diye anlar; hava sorusu yere bağlıdır."),
    ("Hi! I'm Defne, and I'm calling for a song.", "'Where' yerine arama nedenini yanıtlar; şarkı sonra soruluyor."),
    ("Hi! I'm in Antalya, and it's very hot today.", "Yeri söyler, 'Who are you?' sorusunu yanıtsız bırakır.")],
  "Satır, iki soruyu birden yanıtlamalı ve sunucunun sonraki sözüne yol açmalıdır.", "Sorular: kim, nereden. Sonraki söz: 'The weather must be hot there' → bir yer adı söylenmiş.", "Adını ve aradığı şehri söyleyen A uygundur."),
13: X("Kibar istek 'Could I…, please?' kalıbıyla yazılır; emir kipine 'please' eklemek yetmez.", "'Give me Mr. Uz!' bir emirdir.", "En kibar biçim 'Could I speak to Mr. Uz, please?' olur.",
  **sec("C", "Could I speak to Mr. Uz, please?", [("Give me Mr. Uz now, please.", "'Please' sözcüğünü görüp emir cümlesini kibar sanır."), ("I want to speak to Mr. Uz.", "Tam cümle olduğu için uygun görür; 'want' istekte kaba kalır."), ("Where is Mr. Uz? Tell me.", "Soruyla başladığı için kibar sanır, 'Tell me' emrini atlar.")])),
14: X("Planın eksik adımı, davet ile veda arasındaki ayrıntıları vermelidir.", "1 selam, 2 filme davet, 3 ?, 4 veda.", "3. adımda filmin saati ve buluşma saati söylenir.",
  **sec("D", "The film starts at 4 p.m. Let's meet at 3.30.", [("Hello, Ali! It's Yusuf. How are you today?", "Selamlaşma satırını yazar; bu birinci adımdır."), ("OK, bye! See you in front of the cinema.", "Veda satırını bir adım öne alır; bu dördüncü adımdır."), ("Would you like to see a film with me?", "Davet cümlesini yineler; bu ikinci adımda yapıldı.")])),
15: N("KG7", "kargo takibi", "günlük konuşma süresi grafiği L2 ve SI1'de de var",
  "Can ordered a pair of football boots. He is writing a phone conversation between himself and the delivery company, and he uses the information on this page:\nCan: Hello. When will my parcel come?\nOfficer: ______\n\n**Which line should Can write for the officer?**",
  "A", "It's in İzmir now. It'll be at your house on Thursday.", [
    ("It's in Ankara now. It'll be at your house on Thursday.", "Teslim gününü bulur, paketin salı günkü eski yerini yazar."),
    ("It's in İzmir now. It'll be at your house on Wednesday.", "Bugünü teslim günü sanır; çarşamba paketin İzmir'de olduğu gündür."),
    ("It's in Ankara now. It'll be at your house on Monday.", "Sürecin başındaki günü ve yeri son durum diye okur.")],
  "Görevlinin satırı, 'bugün' ile işaretli yeri ve teslim gününü birlikte vermelidir.", "Bugün çarşamba, paket İzmir'de; teslim perşembe.", "Doğru satır A'dır.",
  uyaran="belge", gorsel_islev="Paketin yeri ve teslim günü yalnız takip sayfasındadır.",
  g=lambda y: K8.tablo(y, "Parcel 4417 · Can Aksoy, İzmir", ["Day", "Where is it?", ""], [["Monday", "in the shop (Ankara)", "OK"], ["Tuesday", "in Ankara", "OK"], ["Wednesday (today)", "in İzmir", "OK"], ["Thursday", "at your house", "…"]], ilk_gen=0.32, renk="turuncu", H=780)),
16: N("KG18", "yeri sezdiren replik yazma", "dört mekân resminden yer seçme işi üniteye yayılmış",
  "For a guessing game, Ece writes a phone conversation. She must not write the name of the place, but the reader must understand that Kerem is on a ferry:\nEce: Hi Kerem! Where are you?\nKerem: Guess! ______\n\n**Which line should Ece write for Kerem?**",
  "B", "We're leaving the port, and birds are flying over the water.", [
    ("We're leaving the station, and I can see the river below us.", "Su ipucuna bakar; 'station' treni gösterir."),
    ("We're leaving the ground, and the sea looks very small now.", "'Sea' sözcüğünü bulur; yerden ayrılan araç uçaktır."),
    ("We're lying on the sand, and children are playing in the water.", "Denizle ilgili bir yeri seçer; kumda yatılan yer plajdır.")],
  "Yerin adını yazmadan sezdirmek için yalnız o yere özgü ipuçları seçilir.", "Liman (port) ve suyun üstünde uçan kuşlar vapuru gösterir.", "Vapuru sezdiren satır B'dir.", zorluk="orta"),
17: X("Özür ve telafi önerisine, özrü kabul eden bir yanıt yazılır.", "Ece kalem kutusunu kırdığı için özür diliyor, yenisini almayı öneriyor.", "'Don't worry…' özrü kabul eder, öneriye de yanıt verir.",
  **sec("D", "Don't worry, it was old. You don't need to buy a new one.", [("Don't worry, I'll buy you a new pencil case tomorrow.", "Özrü kabul eder, kutuyu kıranın Ece olduğunu karıştırır."), ("I'm sorry, I broke it yesterday. Please don't be angry.", "Özür dilemesi gereken kişiyi yanlış belirler."), ("Thank you, it's a lovely present. I'll use it every day.", "'New one' ifadesini verilmiş bir hediye sanır.")])),
18: X("İlk mesaj, ardından gelen yanıtın sorusu olmalıdır.", "Kerem'in yanıtı: 'Nothing special. Why?' Bu yanıt bir plan sorusuna verilir.", "İlk mesaj 'What are you doing this weekend?' olmalıdır.",
  **sec("B", "Hi Kerem! What are you doing this weekend?", [("Hi Kerem! Do you like science museums?", "Müze konusunu bulur; yanıt 'Yes, I do' gibi olurdu."), ("Hi Kerem! Where did you go last weekend?", "'Nothing special' yanıtına yakın görür; öneri geleceğe yönelik."), ("Hi Kerem! Can you come to the museum?", "Öneriyi ilk satıra taşır; üçüncü mesajda zaten yapılıyor.")])),
19: X("İkinci cümle birincinin nedeniyse iki cümle 'because' ile birleştirilir.", "Neden: soğuk algınlığı. Sonuç: partiye gidememek.", "Doğru birleşim C'dir.",
  **sec("C", "I can't come to the party because I have a cold.", [("I can't come to the party so I have a cold.", "'So' ile neden ve sonucu ters bağlar."), ("I have a cold because I can't come to the party.", "Doğru bağlacı seçer, nedeni sonuç yapar."), ("I can't come to the party but I have a cold.", "İki cümle arasında zıtlık olduğunu sanır.")])),
20: X("Yanlış numara çevirdiğini anlayan kişi özür diler ve durumu söyler.", "Yanıt: 'Sorry, there's no Can here. This is 555 12 34.'", "Emre 'I have the wrong number' demelidir.",
  **sec("A", "Oh, I'm sorry. I have the wrong number.", [("Oh, I'm sorry. You have the wrong number.", "Yanlış numarayı kimin çevirdiğini karıştırır."), ("OK, thank you. I'll wait for him.", "Can'ın birazdan geleceğini sanır; o evde Can yok."), ("OK, thank you. Can I leave a message?", "Kişi yoksa mesaj bırakıldığını bilir; evin yanlış olduğunu atlar.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a boy aged 13 with short black hair and a green striped T-shirt stands in a kitchen, phone at his ear, looks embarrassed and touches the back of his head; a small paper with a phone number area left blank is in his other hand. Right panel: a middle-aged woman with short curly grey hair works in a flower shop, holds the phone between her ear and shoulder and a bunch of roses in her hands. Leave the top third of each panel plain and empty for a speech bubble. No writing and no numbers anywhere."),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write Elif's answer to Can's question. Give her reason.", "Sorry, I can't. I have a piano lesson on Saturday.", 3, (1, "Yalnız reddeden, piyano dersini yazmayan cevap 1 puan alır.")),
  ("Write TWO more lines to finish the conversation (one for Can, one for Elif).", "Can: What about Sunday? / Elif: Sunday is fine. See you then!", 4, (2, "İki satırdan yalnız biri konuşmaya uyan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Find and correct the THREE mistakes.", "hello → Hello / he not → he isn't (he's not) / message. → message?", 3, (2, "Üç hatadan ikisini doğru düzelten cevap 2, birini düzelten cevap 1 puan alır.")),
  ("Rewrite the first line more politely. The caller must also say his or her name.", "Hello, this is Ece. Could I speak to Mr. Er, please?", 3, (1, "Kibar isteği kurup adını söylemeyen ya da yalnız adını ekleyen cevap 1 puan alır.")),
  ("Write A's message for Mr. Er in ONE sentence.", "Please tell him that our lesson is at three o'clock tomorrow. (Anlamlı her mesaj kabul edilir.)", 2, (1, "Anlaşılan ama cümle kurmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the conversation in at least SIX lines. Follow the role card.", "Shop: Good morning, Book World. / Ece: Hello. Do you have the book 'Matilda'? / Shop: Yes, we do. / Ece: How much is it? / Shop: It's 120 liras. / Ece: What time do you close today? / Shop: At 8 p.m. / Ece: Thank you. Bye!", 7, (4, "Karttaki üç sorudan ikisini konuşmada soran cevap 4, birini soran cevap 2 puan alır.")),
  ("The shop hasn't got the book. Write the assistant's answer and offer a solution.", "I'm sorry, we haven't got it now. I can order it for you. / Can you come back on Friday?", 3, (1, "Kitabın olmadığını yazıp çözüm önermeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG7", parts=[
  ("Write FOUR lines. Use the information in the graph.", "Mum: Who did you send the most messages to? / Defne: To Elif. I sent her 30 messages. / Mum: And Ali? / Defne: Only five.", 5, (3, "Dört satır yazıp grafikten sayı kullanmayan ya da iki uygun satır yazan cevap 3 puan alır.")),
  ("Write one more line for Defne. Compare TWO friends with 'more than'.", "I sent more messages to Zeynep than to Can.", 2, (1, "Karşılaştırması doğru ama 'more … than' yapısı eksik olan cevap 1 puan alır.")),
  ("Defne's mother thinks 70 messages a week are too many. Write what Defne can say to her. Give a reason.", "Many of them were about our school project, Mum. / It's only ten messages a day.", 3, (1, "\"No, it isn't\" gibi nedensiz karşı çıkan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write the conversation in at least FOUR lines. Include a problem and a solution.", "Emre: Hi Zeynep! Are you coming to the library? / Zeynep: Sorry? I can't hear you! It's very windy here. / Emre: OK, I'll send you a message. / Zeynep: Great, thanks! Bye!", 6, (3, "Rüzgâr sorununu yazıp çözüm üretmeyen ya da sorunu belirtmeden plan yapan cevap 3 puan alır.")),
  ("Explain why your solution works better than shouting on the phone.", "Because Zeynep can read a message in the wind, but she can't hear him.", 2, (1, "\"It is better\" yazıp rüzgârla bağ kurmayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[3].update(kok="Ali's birthday party is on Friday, and he wants to invite Zeynep. He calls her from the living room.\n\n**Which conversation is the best for the situation in the pictures?**")

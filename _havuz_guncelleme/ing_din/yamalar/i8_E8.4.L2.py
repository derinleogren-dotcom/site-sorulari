# İngilizce 8 · E8.4.L2
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Arama amacı, selamdan hemen sonra gelen cümlede bulunur.", "Elif: 'There's a new film… Would you like to see it with me on Saturday?'", "Elif Can'ı cumartesi sinemaya davet etmek için arıyor.",
  **sec("C", "To invite him to the cinema on Saturday", [("To ask him about the end of a film", "'Film' sözcüğünü bulur, 'Would you like…?' kalıbının davet olduğunu atlar."), ("To say sorry for missing the film", "Davet cümlesini özürle karıştırır; geçmiş bir buluşma yok."), ("To learn when the cinema closes", "Can'ın 'What time…?' sorusunu Elif'in arama nedeni sanır.")])),
2: X("Plan konuşma sırasında değişirse son kabul edilen saat geçerlidir.", "Üç seansı Can'ın gitar dersiyle çakışıyor; beş seansı için 'Perfect!' diyor.", "Film saati beştir; bunu A saati gösterir.",
  dict(B="İlk duyduğu saati seçer; Can o saatte gelemiyor.", C="Akrep ile yelkovanı karıştırıp dörtteki saati beş diye okur.", D="'Later show' ifadesini iki olarak düşünür; konuşmada iki geçmiyor.")),
3: X("Telefonu açan kişi, arayanın hitabından ve çağırdığı kişiden anlaşılır.", "Kerem 'Mrs. Aksoy' diye sesleniyor; kadın 'I'll call him' diyerek Yusuf'u çağırıyor.", "Telefonu Yusuf'un annesi açmıştır.",
  dict(A="Aranan kişiyi, telefonu açan kişi sanır; Yusuf çağrılıyor.", B="Kadını Kerem'in annesi sanır; oysa Kerem arkadaşının evini arıyor.", C="'Mrs.' hitabını öğretmenle ilişkilendirir; arama akşam eve yapılıyor.")),
4: X("Randevu, önerinin kabul edildiği güne ve saate göre belirlenir.", "Perşembe doktor yok; görevli 'Friday morning' öneriyor, Ali 'that's fine' diyor.", "Ali doktoru cuma sabahı görecek.",
  dict(A="Ali'nin ilk istediği günü seçer; doktor o gün yok.", C="Perşembenin yalnız sabahının dolu olduğunu düşünür.", D="Günü doğru bulur, 'morning' sözcüğünü kaçırır.")),
5: X("Konuşmadaki karşılaştırma, grafikteki bir sayıya çevrilir.", "Çarşamba (Ali) 40 dakika; Defne ile konuşma bunun yarısı: 40 ÷ 2 = 20 dakika.", "20 dakikalık gün salıdır.",
  dict(B="'Half as long' ifadesini tersine çevirip en uzun günü seçer; pazartesi 60 dakikadır.", C="Ali ile konuşulan günü verir; soru Defne'yi soruyor.", D="'Shorter' anlamını bulur, yarısını hesaplamadan 30 dakikayı seçer."),
  kok="Emre's phone records how long he talks each day. At dinner, he tells his mum about last week:\n\"I talked to Ali on Wednesday. I also called Defne on another day. That call was half as long as my call with Ali.\"\n\n**On which day did Emre talk to Defne, according to the graph?**"),
6: X("Her öncül konuşmadaki bir sözle ayrı ayrı sınanır; 'I'm not sure' kesinlik bildirmez.", "'I have a bad cold' → hasta. 'I'm not sure' → belirsiz. 'Call me in the morning' – 'I will' → arayacak.", "I ve III doğru, kesin gideceğini söyleyen II yanlıştır.",
  dict(A="Hastalığı bulur, 'OK, I will' cümlesinin arama sözü olduğunu atlar.", B="'I will' ifadesini geziye katılma sözü sanır.", D="'I'm not sure' ifadesinin belirsizlik bildirdiğini gözden kaçırır.")),
7: X("'I'll' ile kurulan söz, konuşmadan sonra ne olacağını gösterir.", "Zeynep kitabını okulda unutmuş; Defne 'I'll bring it to your house tomorrow' diyor.", "Defne yarın kendi fen kitabını Zeynep'e götürecek.",
  dict(A="'Borrow' (ödünç almak) fiilini 'buy' ile karıştırır.", C="Kitabın Zeynep'e ait olduğunu sanır; Defne kendi kitabını götürüyor.", D="Yardımın yeniden telefonla yapılacağını düşünür; söz verilen iş kitaptır.")),
8: X("Telefon görüşmesi açılış → arama amacı → ayrıntı → veda sırasını izler.", "II telefonu açar, III kendini tanıtıp davet eder, IV saati sorar, I saati söyleyip bitirir.", "Doğru sıra II – III – IV – I'dir.",
  dict(A="Arayanın önce konuştuğunu sanır; telefonu açan 'Hello' der.", B="'What time?' sorusunu davetten önceye koyar.", C="'At four' yanıtını, saat sorulmadan önce verir.")),
9: N("KG8", "metro çıkışında buluşma", "mekân resmi seçme işi beş birimde tekrar ediyor",
  "Kerem and Ali are talking on the phone before they go to the city centre:\nKerem: Let's meet at Exit 3, next to the bank.\nAli: They're repairing the road there, so it's closed today. I'll have my bike with me. I need an exit with a lift.\nKerem: OK, I'll check the station plan and wait for you there.\n\n**Where will they meet?**",
  "A", "At Exit 1, next to the museum", [
    ("At Exit 2, next to the hospital", "Kapalı çıkışı eler, 2. çıkışta asansör olmadığını görmez."),
    ("At Exit 3, next to the bank", "İlk öneriyi son karar sanır; yolun kapalı olduğunu atlar."),
    ("At Exit 4, next to the park", "Bisiklet deyince parkı düşünür, asansör koşulunu denetlemez.")],
  "Buluşma yeri, konuşmadaki iki koşulu birden sağlamalıdır: açık olmalı, asansörü olmalı.", "Asansörlü çıkışlar 1 ve 3; 3. çıkış bugün kapalı.", "Geriye 1. çıkış, müzenin yanı kalır.",
  uyaran="tablo", gorsel_islev="Çıkışların yeri ve asansör bilgisi yalnız istasyon planındadır.",
  g=lambda y: K8.tablo(y, "City Centre Station · Exits", ["Exit", "Next to", "Lift"], [["1", "the museum", "OK"], ["2", "the hospital", "X"], ["3", "the bank", "OK"], ["4", "the park", "X"]], ilk_gen=0.18, renk="mavi", H=780)),
10: X("Neden, babanın sözünde ve duvardaki saatte birlikte verilir.", "'It's 11 p.m.! Can is sleeping. Call him tomorrow.'", "Saat çok geç ve Can uyuduğu için Emre yarın arayacak.",
  **sec("B", "It is very late, and Can is sleeping.", [("Can is out, and he will be late.", "'Late' sözcüğünü duyup Can'ın eve geç geleceğini sanır."), ("Can's father wants to use the phone.", "Telefonu babanın açmasından bu nedeni çıkarır; söylenen bu değil."), ("Can has an exam early tomorrow.", "'Tomorrow' sözcüğünü sınavla tamamlar; sınavdan söz edilmiyor.")]),
  kok="Late at night, Emre calls Can's house, and Can's father answers. The two pictures show the call.\n\n**Why will Emre call Can again tomorrow?**",
  istem="Two panels side by side with a thin vertical line between them, a phone call at night. Left panel: a boy aged 13 in pyjamas sits at a desk with a lamp on, dark sky and a moon in the window, mobile phone at his ear. Right panel: a sleepy father in a dressing gown stands in a dim living room with a mobile phone at his ear and points with his thumb to a half-open bedroom door where a boy sleeps in bed; a round wall clock without numerals shows eleven o'clock. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
11: X("Özet, konuşan kişileri, yapılacak işi ve zamanı birlikte ve doğru vermelidir.", "Nine pastayı yapıyor; Elif yardım öneriyor; pazar günü birlikte süsleyecekler.", "Konuşmanın özeti C'dir.",
  **sec("C", "Elif and her grandma plan to decorate a birthday cake together on Sunday.", [("Elif is baking a birthday cake for her grandma, and she needs some help on Sunday.", "Pastayı yapan ile doğum günü olan kişiyi karıştırır."), ("Elif's grandma invites her to a birthday party at her house early on Sunday.", "'Come early on Sunday' sözünü parti daveti sanır."), ("Elif buys a birthday cake with her grandma, and they will eat it on Sunday.", "'Bake' fiilini 'buy' ile karıştırır, süsleme planını atlar.")])),
12: N("KG8", "kayıp eşya bürosu", "piknik listesi tablosu üç birimde tekrar ediyor",
  "Emre left his bag on a bus. He phones the bus company:\nOfficer: Lost and Found, good morning. What does your bag look like?\nEmre: It's blue, and it isn't very big. There's a book in it.\nOfficer: I've got two blue bags with books here.\nEmre: Mine has a water bottle in the side pocket.\n\n**Which bag is Emre's?**",
  "A", "Bag 1", [("Bag 2", "Rengi ve kitabı denetler, büyüklüğü ve şişeyi atlar."), ("Bag 3", "Boyutu ve şişeyi bulur, çantanın yeşil olduğunu görmez."), ("Bag 4", "Mavi ve küçük olanı seçer, içinde kitap olmadığına bakmaz.")],
  "Konuşmada verilen bütün özellikler aynı çantada bulunmalıdır.", "Mavi, küçük, içinde kitap, yanında su şişesi.", "Dört özelliği birden taşıyan 1 numaralı çantadır.",
  uyaran="tablo", gorsel_islev="Bulunan çantaların özellikleri yalnız listededir.",
  g=lambda y: K8.tablo(y, "Lost and Found · Bags on Monday", ["Bag", "Colour", "Size", "In the bag", "Side pocket"], [["1", "blue", "small", "a book", "a water bottle"], ["2", "blue", "big", "a book", "an umbrella"], ["3", "green", "small", "a book", "a water bottle"], ["4", "blue", "small", "a T-shirt", "a water bottle"]], ilk_gen=0.1, renk="mor", H=800, boy=36)),
13: N("KG15", "veteriner kliniği", "doğum günü hediyesi; öteki üç şık metinde hiç geçmiyordu",
  "Emre's cat had an operation this morning. In the afternoon, the clinic leaves a voice message, and his phone shows it as text.\n\n**What should Emre do today?**",
  "D", "Go to the clinic between four and six", [
    ("Call the clinic after six o'clock", "Kapanış saatini arama saati sanır; ondan sonra kimse yok."),
    ("Wait for the vet at home until four", "Veterinerin eve geleceğini düşünür; kediyi almaya gidilmeli."),
    ("Take some food to the clinic at noon", "Mama bilgisini götürülecek eşya sanır; istenen yalnız kutudur.")],
  "Yapılacak iş, mesajdaki istek ile iki saat bilgisinin birleştirilmesiyle bulunur.", "Kedi dörtten sonra alınabilir; klinik altıda kapanıyor.", "Emre dört ile altı arasında kliniğe gitmelidir.",
  uyaran="belge", gorsel_islev="Saatler ve istenenler yalnız mesajdadır.",
  g=lambda y: K8.telefon(y, "Paws Vet Clinic", [("sol", "Voice message · 0:24", "14:05"), ("sol", "Hello, Emre. This is Dr. Tan. Your cat is fine now. You can take her home after four o'clock, but we close at six. Please bring her box. Don't give her any food before the evening.", "14:05")])),
14: X("'I'm afraid' burada korku değil, kötü haberi kibarca verme kalıbıdır.", "'She's not in. She's at a meeting.'", "Ms. Yılmaz şu anda ofiste ulaşılabilir değildir.",
  **sec("B", "Ms. Yılmaz isn't in the office now.", [("Ms. Yılmaz is afraid of the meeting.", "'I'm afraid' kalıbını sözcük sözcük çevirir."), ("Ms. Yılmaz will answer in a minute.", "Sekreterin hatta beklettiğini sanır; 'Hold on' denmiyor."), ("Ms. Yılmaz doesn't work there now.", "'Not in' ifadesini işten ayrılmış olmak diye yorumlar.")])),
15: N("KG17", "telefonda modem tarifi", "resim sırasını okuma işi SP1 ve W1'de de var",
  "There is no Internet at home, so Defne phones her dad at work:\nDefne: Dad, the modem isn't working. Shall I press the red button?\nDad: Yes, but take out the cable before you press it. Then wait for a minute and put the cable back. When you see a green light, send me a message.\n\n**What should Defne do first?**",
  "D", "Take out the cable", [("Press the red button", "'Yes' yanıtını duyar, 'before you press it' bölümünü atlar."), ("Wait for a minute", "Beklemenin kablo çıkarılıp düğmeye basıldıktan sonra geldiğini kaçırır."), ("Send a message to her dad", "'When you see a green light' koşulunun en sonda olduğunu görmez.")],
  "'Before' sözcüğü, söyleniş sırasını değil yapılış sırasını belirler.", "'Take out the cable before you press it' → önce kablo, sonra düğme.", "Defne önce kabloyu çıkarmalıdır."),
16: X("Not, konuşmada söylenen her bilgiyle satır satır karşılaştırılır.", "Antrenör: pazar 10.00, mavi forma. Not: Saturday, 10 a.m., blue shirt.", "Yanlış yazılan bilgi maçın günüdür.",
  dict(B="'10 a.m.' iki yerde de aynıdır; günle saati birlikte yanlış sanır.", C="Formanın rengini denetlemeden seçer; iki yerde de mavidir.", D="Notu yazan kardeşle arayan antrenörü karıştırır.")),
17: X("Duygu, kişinin anlattığı olaydan ve ünlem ifadelerinden çıkarılır.", "Ece sınavı geçmiş, sınıfın en yüksek notunu almış; 'Guess what!' diyerek başlıyor.", "Ece mutlu ve gururludur.",
  dict(A="Okuldan yeni çıkan kişinin yorgun olacağını varsayar; söylediklerine bakmaz.", B="Ünlemli cümleleri kızgınlık belirtisi sanır.", D="'Exam' sözcüğünü kaygıyla ilişkilendirir; sınav bitmiş ve iyi geçmiş.")),
18: X("Reddedilen öneri elenir, sonra yapılan öneri dikkate alınır.", "Otobüs 'always full' diye reddediliyor; 'My dad can drive us' deniyor.", "Stada arabayla gidecekler; bunu B gösterir.",
  dict(A="İlk duyduğu aracı seçer; Emre 'No' diyerek otobüsü reddediyor.", C="Otobüs olmayınca kendilerinin gideceğini düşünür, 'drive us' ifadesini atlar.", D="Kalabalık bir araç aradığı için okul servisini seçer.")),
19: X("Neden, 'but' sözcüğünden sonra verilen açıklamadadır.", "'My cousins are visiting us… my mum wants me to stay at home.'", "Akrabaları geldiği için evde kalması gerekiyor.",
  dict(A="'Stay at home' ifadesini Elif'in kendi isteği sanır; 'I really want to' bölümünü atlar.", B="'From Ankara' bilgisini duyup yolculuğu Elif'in yaptığını düşünür.", D="Annenin isteğini hastalığa bağlar; konuşmada hastalık geçmiyor.")),
20: X("Konuşmadaki 'half of the class' ifadesi grafikte bir dilime karşılık gelir.", "Aslan (hayvanat bahçesi) %50, ağaç (park) %30, teleskop (bilim merkezi) %20.", "Sınıfın yarısının seçtiği yer hayvanat bahçesidir.",
  **sec("D", "The zoo", [("The science centre", "Konuşmada adı geçen tek yeri seçer; orayı çok az kişi istemiş."), ("The park", "'Half' ile yüzde 30'luk dilimi eşler."), ("The park or the science centre", "İki küçük dilimi toplayıp yarısı bulur; soru aynı yeri seçenleri soruyor.")])),
}
O = {
1: dict(karar="onar", kurgu="KG15", parts=[
  ("Write why Ali is calling Defne.", "He wants to invite her to the museum.", 2, (1, "\"Museum\" yazıp davet ettiğini belirtmeyen cevap 1 puan alır.")),
  ("Explain why they change the day of the plan.", "Because Defne is visiting her aunt on Sunday.", 2, (1, "\"Defne is busy\" yazıp nedenini belirtmeyen cevap 1 puan alır.")),
  ("Defne writes the new plan in her calendar. Write her note with the day, the place and the time.", "Saturday, 10 a.m., meet Ali at the bus stop (museum).", 3, (2, "Üç bilgiden ikisini doğru yazan cevap 2 puan alır."))]),
2: dict(karar="onar", kurgu="KG4", parts=[
  ("Find the TWO mistakes in the note. Write them.", "The time (3 p.m.) and the football.", 2, (1, "Hatalardan yalnız birini bulan cevap 1 puan alır.")),
  ("Rewrite the two wrong lines correctly.", "Lesson: tomorrow at 2 p.m. / Bring: guitar and notebook.", 4, (2, "İki satırdan yalnız birini doğru yazan cevap 2 puan alır.")),
  ("Kerem uses the wrong note tomorrow. Explain ONE problem that he will have.", "He will be an hour late for the lesson. / He won't have his guitar, so he can't play.", 2, (1, "\"It will be bad\" gibi nottaki hataya bağlanmayan sonuç yazan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG4", parts=[
  ("Write how many hours Elif studies. Show how you found it.", "Elif studies 4 hours. Can studies 6 hours, and 6 − 2 = 4.", 3, (1, "Yalnız sayıyı yazıp nasıl bulduğunu göstermeyen cevap 1 puan alır.")),
  ("Write which bar is WRONG according to Zeynep.", "Defne's bar is wrong.", 1, None),
  ("Explain how you know, and correct the bar.", "Zeynep says Emre and Defne study the same. Emre studies 3 hours, so Defne's bar should be 3.", 3, (2, "Doğru değeri (3) yazıp Emre ile eşitliği açıklamayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Complete the booking form: Name / Number of people / Day / Time.", "Kaya / 4 / Saturday / 7 p.m.", 4, (2, "Dört bilgiden iki ya da üçünü doğru yazan cevap 2 puan alır.")),
  ("Copy the sentence that the receptionist uses to refuse politely.", "\"I'm afraid we're full on Friday.\"", 1, None),
  ("Mrs. Kaya's friend can't come on Saturday. Write what Mrs. Kaya says when she calls the restaurant again. Write TWO sentences.", "Hello, this is Mrs. Kaya. I booked a table for four on Saturday, but now we are three people.", 4, (2, "Kendini tanıtıp değişikliği açıkça söylemeyen cevap 2 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write the phone conversation in at least FOUR lines.", "Father: Hello? / Emre: Hello, this is Emre. Can I speak to Can, please? / Father: Sorry, he's at the swimming pool. Can I take a message? / Emre: Yes, please tell him to call me back. Thank you. Bye!", 6, (3, "Kendini tanıtma, kişiyi isteme, yokluğunu bildirme ve kapanıştan ikisini doğru yazan cevap 3 puan alır.")),
  ("Write what Can will probably do when he gets home. Use your conversation in your reason.", "He will call Emre back because Emre left a message for him.", 2, (1, "Can'ın ne yapacağını yazıp konuşmaya dayandırmayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[1].update(kok="On Thursday afternoon, Elif calls Can from home. The two pictures show the beginning of their phone call.\n\n**Why is Elif calling Can?**")

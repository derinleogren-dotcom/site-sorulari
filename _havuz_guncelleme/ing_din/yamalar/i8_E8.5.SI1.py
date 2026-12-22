# İngilizce 8 · E8.5.SI1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("'How often' sıklık sorar; yanıt, Can'ın şaşkınlığına da uymalıdır.", "Can: 'Wow, that's a lot!'", "Sık ve uzun kullanımı anlatan yanıt A'dır.",
  **sec("A", "Every day, for about four hours.", [("Only at weekends, for ten minutes.", "Sıklık bildirir ama 'that's a lot' tepkisine uymaz."), ("On my phone, in my bedroom.", "Neyle ve nerede bağlandığını söyler, sıklığı söylemez."), ("I went online yesterday at five.", "Alışkanlık yerine geçmişte bir kez yaptığı işi anlatır.")])),
2: X("Eksik soru, gelen yanıtın verdiği bilgiden bulunur.", "'I usually watch cooking videos. I love making cakes!'", "Yanıt, çevrim içiyken yapılan işi anlatır; soru D'dir.",
  **sec("D", "What do you usually do online?", [("How often do you go online?", "'Usually' sözcüğünü görüp sıklık sorulduğunu sanır."), ("How long do you stay online?", "Süre sorar; yanıtta saat ya da dakika yok."), ("What do you usually cook at home?", "'Cooking' ve 'cakes' sözcüklerine takılır, videoları atlar.")])),
3: X("'How long' süre sorar; süre bildirmeyen yanıt uygun değildir.", "'About two hours', 'thirty minutes', 'five hours' süre bildirir.", "'I use it for my homework' amaç bildirir, bu yüzden uygun değildir.",
  dict(A="'About' sözcüğünün yaklaşık süre bildirdiğini fark etmez.", B="'Not long' ifadesini olumsuz yanıt sanıp uygun bulmaz.", D="'Too long!' ünlemini soruyla ilgisiz bir yorum sanır.")),
4: X("Grafikteki en yüksek sütun, en çok zaman harcanan günü gösterir.", "Pazartesi 1, çarşamba 2, cuma 3, cumartesi 4 saat.", "Kerem en çok cumartesi günü çevrim içidir.",
  **sec("B", "On Saturdays. I spend about four hours online.", [("On Mondays. I spend about four hours online.", "Saati doğru okur, sütunları sağdan sola sayar."), ("On Saturdays. I spend about three hours online.", "Günü doğru bulur, bir önceki sütunun saatini okur."), ("On Fridays. I spend about four hours online.", "Okul haftasının son gününü seçer; cuma 3 saattir.")])),
5: N("KG8", "tabletin günlük raporu", "tik/çarpı tablosu ünitede beş kez vardı",
  "At dinner, Elif's mother asks her about her day. Elif looks at the report on her tablet and answers.\nMother: You had your tablet in your hand after school. What did you do on it?\n\n**What does Elif say, according to the report?**",
  "D", "I mostly had lessons. I played games for only ten minutes.", [("I mostly played games, but I had a short lesson too.", "Süreleri ters satırlardan okur; oyun 10 dakikadır."), ("I mostly wrote messages because I didn't have any lessons.", "Mesaj süresini en uzun sanır, ders satırını atlar."), ("I had lessons for ten minutes, and then I wrote messages.", "10 dakikayı oyun yerine derslere yazar.")],
  "'Mostly' en uzun süreli iş için kullanılır.", "Video lessons 80, messages 25, games 10 dakika.", "Elif en çok ders izledi, yalnız on dakika oyun oynadı.",
  uyaran="tablo", gorsel_islev="Hangi iş için ne kadar süre harcandığı yalnız rapordadır.",
  g=lambda y: K8.tablo(y, "Elif's tablet · Today", ["", "Time"], [["Video lessons", "80 minutes"], ["Messages", "25 minutes"], ["Games", "10 minutes"]], ilk_gen=0.5, renk="mavi", H=680)),
6: N("KG7", "süre anketi hazırlama", "'favori rengin ne' maddesi okunmadan eleniyordu",
  "Zeynep wants to learn about the TIME that her classmates spend online. She writes four questions for her survey:\nI. How long do you stay online on school days?\nII. What time do you usually turn off your phone at night?\nIII. Which websites do you visit most often?\nIV. How many hours are you online at weekends?\n\n**Which questions help Zeynep?**",
  "A", "I, II and IV", [("I, III and IV", "'Most often' ifadesini zaman bilgisi sanır, telefonun kapatıldığı saati atlar."), ("II and III", "'What time' sorusunu bulur, süre soran iki soruyu atlar."), ("I, II, III and IV", "Dört soru da internetle ilgili olduğu için hepsini uygun sayar.")],
  "Anket sorusu, öğrenilmek istenen bilgiyi (zaman) vermelidir.", "I ve IV süre, II saat sorar; III hangi sitelere girildiğini sorar.", "Zeynep'e I, II ve IV yardım eder."),
7: X("Soru alışverişle ilgilidir; karttaki 'online shopping' satırı okunur.", "Online shopping: never.", "Ali internetten hiç alışveriş yapmaz.",
  **sec("C", "No, I never shop online.", [("Yes, I shop online every day.", "Günde iki saat bilgisini alışveriş sıklığı sanır."), ("Yes, about two hours a day.", "'Hours online a day' satırını alışveriş süresi sanır."), ("No, I only play online games.", "Alışverişi doğru okur, kartta olmayan bir etkinlik ekler.")])),
8: N("KG3", "çiftçinin internet kullanımı", "üç dilimli pasta; SI2, R1 ve W1'de aynı kurgu",
  "A journalist writes about farmers who use the Internet. She shows Mr. Demir his own notes and asks:\nJournalist: Why do you go online before breakfast?\n\n**What does Mr. Demir answer, according to his notes?**",
  "B", "To see the weather. Then I can plan my work.", [("To see the milk prices. Then I can sell my milk.", "Öğle saatinde yaptığı işi sabaha taşır."), ("To call my son. He gets up early in Canada.", "Akşam yaptığı görüntülü aramayı sabah sanır."), ("To read the news. I have breakfast at half past five.", "Saati kahvaltı saati sanır; notlarda haber okumak yok.")],
  "'Before breakfast' notlarda sabah 5.30 satırına karşılık gelir.", "5.30: check the weather, plan the day.", "Mr. Demir hava durumuna bakıp işini planlıyor.",
  uyaran="belge", gorsel_islev="Hangi saatte ne yaptığı yalnız çiftçinin notlarındadır.",
  g=lambda y: K8.sayfa(y, "Me and the Internet", "5.30  check the weather, plan the day\n6.30  breakfast with my family\n12.00  look at the milk prices\n21.00  video call with my son in Canada", tur="gunluk")),
9: X("Sıklık zarfı, özne ile asıl fiil arasına gelir.", "I + usually + go online + after school.", "Doğru sözcük sırası A'dadır.",
  dict(B="Zarfı fiilden sonra koyar; bu sıra yalnız 'be' fiiliyle kullanılır.", C="'Go online' kalıbını bölüp 'online' sözcüğünü fiilden önce yazar.", D="'Online' sözcüğünü zarf gibi öznenin yanına koyar.")),
10: X("Yanıt, Emre hakkında verilen bilgiyle çelişmemelidir.", "'Emre doesn't have any social media accounts.'", "Sosyal medya kullanmadığını nedeniyle söyleyen yanıt D'dir.",
  **sec("D", "Not really. I think it wastes my time.", [("Yes, but I only have one account.", "'Not any' bilgisini 'az' diye yorumlar."), ("Sometimes. I comment on my friends' posts.", "Yorum yazmak için hesap gerektiğini düşünmez."), ("Not today. I posted a photo yesterday.", "Olumsuz başlar ama dün paylaşım yaptığını söyleyip bilgiyle çelişir.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a girl aged 13 with long red hair and a green jacket walks in an autumn park and speaks on her phone. Right panel: a boy aged 13 with short black hair and a grey hoodie sits on his bedroom floor next to an unfinished model aeroplane and holds a phone to his ear, shrugging in a friendly way. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
11: X("Görüş 'I think' ile, gerekçe 'because' ile verilir; ikisi birlikte aranır.", "'Yes, I think so, because I sometimes forget to do my homework.'", "Hem görüş hem gerekçe yalnız B'dedir.",
  **sec("B", "Yes, I think so, because I sometimes forget to do my homework.", [("Yes, I think so, and my parents and my teachers think so too.", "Görüşü bulur; başkalarının aynı düşünmesini gerekçe sanır."), ("I go online because I have to do research for my homework.", "'Because' sözcüğünü görür; çok zaman harcayıp harcamadığını söylemiyor."), ("I spend two hours online every day, and three at weekends.", "Süre bilgisini görüş sanır; değerlendirme ve neden yok.")])),
12: X("Karşılaştırma için iki sütun birbirine oranlanır.", "Elif 4, Can 2 saat; 4 = 2 × 2.", "Elif, Can'ın iki katı zaman harcıyor.",
  **sec("C", "Elif does. She spends twice as much time online as me.", [("I do. I spend twice as much time online as Elif.", "İki kat ilişkisini bulur, kişileri yer değiştirir."), ("We both do. We spend the same time online every day.", "Farklı yükseklikteki iki sütunu eşit sanır."), ("Elif does. She spends one hour more online than me.", "Farkı (4 − 2) yanlış hesaplar.")])),
13: N("KG6", "sınıf röportajının soruları", "karışık satır sıralama ünitede dört kez vardı",
  "Mert interviews a new student for the class magazine, but he forgets to write his questions:\n(1) ______\n\"Twice a day. Before school and after dinner.\"\n(2) ______\n\"My old laptop. The screen of my phone is broken.\"\n\n**Which questions did Mert ask?**",
  "D", "(1) How often do you go online?  (2) What do you use to go online?", [("(1) How long do you stay online?  (2) What do you use to go online?", "'Twice a day' ifadesini süre sanır."), ("(1) How often do you go online?  (2) Where do you usually go online?", "Birinciyi bulur, 'laptop' yanıtını yer bilgisi sanır."), ("(1) When did you go online?  (2) What happened to your phone?", "Alışkanlığı geçmiş olay sanır, yanıttaki ek bilgiye soru yazar.")],
  "Her soru, altındaki yanıtın verdiği bilgi türüne göre bulunur.", "'Twice a day' sıklık; 'my old laptop' kullanılan araç.", "Sorular 'How often' ve 'What do you use' ile başlar."),
14: X("Sıklık, 'only', 'once' gibi ifadelerden anlaşılır.", "'I only check my e-mails on Sundays, once a week.'", "Dede interneti haftada bir kullanıyor.",
  **sec("B", "Once a week", [("Once a day", "'Once' sözcüğünü bulur, 'a week' ifadesini atlar."), ("Twice a week", "'E-mails' çoğulunu birden çok kullanım sanır."), ("Never", "'I don't use the Internet much' cümlesini hiç kullanmıyor diye anlar.")]),
  istem="An elderly man aged about 75 with a white beard, a flat cap and a green cardigan sits in an armchair next to a small table with an old desktop computer, talking and raising one finger; a teenage student with a notebook listens to him from a stool. Cosy village house interior with a wood stove. Leave the upper third of the picture plain and empty for a speech bubble. No writing anywhere."),
15: N("KG2", "yaz ve güz alışkanlıkları", "fotoğraf makinesi simgesinden 'watch videos' çıkarmak belirsizdi",
  "Yusuf wrote down his daily time online in June and in October. His friend looks at the table and asks:\nFriend: Have your habits changed?\n\n**What does Yusuf answer, according to the table?**",
  "A", "Yes. I play less, and I watch more English videos now.", [("Yes. I play more, and I watch fewer English videos now.", "Haziran ile ekim sütunlarını yer değiştirir."), ("Yes. I play less, and I write fewer messages now.", "Oyundaki azalmayı bulur, aynı kalan mesajları da azaldı sanır."), ("No. I spend the same time on the same things now.", "Yalnız değişmeyen son satıra bakar.")],
  "Değişim, her satırdaki iki değer karşılaştırılarak söylenir.", "Oyun 120 → 30, İngilizce video 10 → 60, mesaj 40 → 40.", "Oyun azalmış, İngilizce videolar artmış.",
  uyaran="tablo", gorsel_islev="İki ayın süreleri yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Yusuf's time online (minutes a day)", ["", "June", "October"], [["Games", "120", "30"], ["English videos", "10", "60"], ["Messages", "40", "40"]], ilk_gen=0.4, renk="turuncu", H=680)),
16: N("KG2", "sabah telefon alışkanlığı", "gitar–top–çorba–aslan resimleri dört birimde aynı",
  "Mert talks about one of his habits:\nMert: I check my phone as soon as I open my eyes. I do it even before I say \"Good morning\" to my family.\n\n**Which friend has the SAME habit?**",
  "C", "Ece: Me too! My phone is the first thing I touch in the morning.", [("Can: Really? My phone stays in the kitchen until breakfast.", "Sabah ve telefon sözcüklerini görür; Can telefona hemen bakmıyor."), ("Ali: I see. I check my phone before I go to sleep.", "Aynı eylemi bulur, zamanın gece olduğunu atlar."), ("Naz: Me too! I say \"Good morning\" to my family first.", "'Me too' ifadesine güvenir; Naz önce ailesiyle konuşuyor.")],
  "Aynı alışkanlık, hem eylemin hem zamanın aynı olması demektir.", "Mert: uyanır uyanmaz telefon. Ece: sabah ilk dokunduğu şey telefon.", "Mert ile aynı alışkanlığı olan Ece'dir."),
17: X("Alışkanlık sorusuna sıklık, süre ve etkinlik bilgisiyle yanıt verilir.", "'Every evening for an hour … mostly do research for my homework.'", "Üç bilgiyi de veren yanıt A'dır.",
  **sec("A", "I go online every evening for an hour. I mostly do research for my homework.", [("I went online last night for an hour. I found a photo for my homework.", "Alışkanlık yerine dün akşamki tek olayı anlatır."), ("I have a fast computer in my room. My father bought it for my homework.", "Bilgisayarını tanıtır, internette ne yaptığını söylemez."), ("I think students should go online for an hour. It is good for homework.", "Kendi alışkanlığını değil genel bir öneriyi söyler.")])),
18: X("'When' zaman sorar; yanıt, Ali'nin övdüğü bir alışkanlık olmalıdır.", "Ali: 'When do you usually go online?' … 'That's a good habit!'", "Önce ödevini bitirdiğini söyleyen yanıt D'dir.",
  **sec("D", "After I finish my homework.", [("Before I do my homework.", "Zaman bildirir ama 'good habit' tepkisine uymaz."), ("Because I like watching videos.", "'When' sorusuna 'why' yanıtı verir."), ("On my tablet in the living room.", "Zaman yerine araç ve yer söyler.")])),
19: X("Geniş zamanda asıl fiil varken 'am' kullanılmaz; zarf fiilden önce gelir.", "'I am never go' yapısında iki fiil var.", "Doğru cümle: I never go online before breakfast.",
  **sec("C", "I never go online before breakfast.", [("I never going online before breakfast.", "'Am'i atar ama fiile gereksiz '-ing' ekler."), ("I don't never go online before breakfast.", "'Never' zaten olumsuzken ikinci bir olumsuzluk ekler."), ("I go never online before breakfast.", "'Am'i atar, zarfı fiilden sonraya koyar.")])),
20: X("Süre, başlangıç ve bitiş saatinin farkıdır; 'how long' süre sorar.", "15.00'te başladı, 18.00'de bıraktı; 6 − 3 = 3.", "Can üç saat çevrim içiydi.",
  **sec("B", "For three hours, Mum. Sorry!", [("For six hours, Mum. Sorry!", "Bitiş saatini süre sanır."), ("At three o'clock, Mum. Sorry!", "Başlangıç saatini söyler; soru süreyi soruyor."), ("Until six o'clock, Mum. Sorry!", "Ne zaman bitirdiğini söyler, toplam süreyi vermez.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a mother aged about 40 with a blue headscarf stands in a kitchen, stirring a pot with one hand and holding a phone with the other. Right panel: a boy aged 13 with curly brown hair and a yellow T-shirt sits at a desk with a closed laptop, holding a phone and scratching his head with an embarrassed smile. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
}
O = {
1: dict(karar="onar", kurgu="KG8", parts=[
  ("Answer the interviewer as Defne: \"How often do you go online, and how long do you stay?\"", "I go online every day, and I stay for about three hours.", 3, (1, "Sıklık ve süreden yalnız birini yazan cevap 1 puan alır.")),
  ("Answer the interviewer as Defne: \"What do you usually do online?\"", "I usually make video calls.", 2, (1, "\"Video calls\" yazıp tam cümle kurmayan cevap 1 puan alır.")),
  ("The interviewer writes: \"Defne never shops online.\" Correct the sentence.", "Defne sometimes shops online.", 2, (1, "Yanlışın 'never' olduğunu gösterip doğru cümleyi yazmayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write how often you go online. Use a frequency adverb.", "I usually go online after school.", 2, (1, "Zarfı kullanıp yanlış yere koyan cevap 1 puan alır.")),
  ("Write TWO activities that you mostly do online.", "I mostly watch videos and chat with my friends.", 2, (1, "Yalnız bir etkinlik yazan cevap 1 puan alır.")),
  ("Decide if you spend too much time online. Give a reason.", "No, I don't, because I only go online for an hour.", 3, (1, "\"Yes\" ya da \"No\" yazıp gerekçe vermeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG2", parts=[
  ("Imagine you are Emre. Write THREE sentences about your Internet habits. Use the graph.", "I spend one hour online on Mondays. On Wednesdays I spend two hours. At weekends I spend five hours online.", 3, (1, "Grafiğe uyan yalnız bir cümle yazan cevap 1 puan alır; iki cümle 2 puandır.")),
  ("Compare Emre's time online on weekdays and at weekends in ONE sentence.", "He spends more time online at weekends than on weekdays.", 2, (1, "Yalnız bir dönemi yazıp karşılaştırma yapmayan cevap 1 puan alır.")),
  ("Write a question to learn WHY Emre's weekend is different, and write his possible answer.", "Why do you spend more time online at weekends? — I play games with my cousins.", 3, (1, "Yalnız soruyu ya da yalnız yanıtı yazan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG6", parts=[
  ("Write Elif's answers to Kerem's THREE questions.", "Every evening. / About two hours. / I mostly read e-books and do research for school.", 3, (1, "Soru sözcüğüne uyan yalnız bir yanıt yazan cevap 1 puan alır; iki yanıt 2 puandır.")),
  ("Write ONE more question that Kerem can ask about Elif's Internet habits. Write Elif's answer too.", "Do you play online games? — No, I never play them.", 3, (1, "Yalnız soru yazıp Elif'in yanıtını eklemeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG9", parts=[
  ("Write THREE questions to ask Grandpa about his Internet habits. Start each question with a different question word.", "How often do you go online? / What do you do online? / Who do you send e-mails to?", 3, (1, "Yalnız bir uygun soru yazan cevap 1 puan alır; iki soru 2 puandır.")),
  ("Write Grandpa's possible answers to TWO of your questions.", "I go online once a week. / I check my e-mails.", 4, (2, "Yalnız bir soruya uygun yanıt yazan cevap 2 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[6].update(kok=T[6]["kok"].replace("II. What time do you usually turn off your phone at night?", "II. What time do you go online and what time do you stop in the evening?"),
  veri="I ve IV süreyi doğrudan sorar; II başlangıç ve bitiş saatini sorar, süre bunlardan bulunur; III hangi sitelere girildiğini sorar.",
  celdiriciler={"B": "'Most often' ifadesini zaman bilgisi sanır, başlama ve bitiş saatinin süreyi verdiğini atlar.", "C": "'What time' sorusunu bulur, süre soran iki soruyu atlar.", "D": "Dört soru da internetle ilgili olduğu için hepsini uygun sayar."})

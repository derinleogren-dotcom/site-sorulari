# İngilizce 8 · E8.5.L1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Ana konu, konuşmadaki bütün örneklerin ortak noktasıdır.", "Bilgi arıyor, makale okuyor, projeleri için bilim videosu izliyor; hepsi ödev için.", "Elif interneti okul işlerinde nasıl kullandığını anlatıyor.",
  **sec("D", "How she uses the Internet for her schoolwork", [("Which science videos she likes the most", "Tek bir örneği (videoları) ana konu yapar."), ("Why she reads articles every day", "'Every day' ve 'articles' sözcüklerini birleştirip ayrıntıya takılır."), ("How she makes videos for her projects", "'Watch videos' ifadesini video çekmek sanır.")]),
  istem="A girl aged 13 with short light brown hair and a yellow jumper sits at a desk in her bedroom in the evening and speaks into a small table microphone, recording a podcast. On the desk: an open laptop turned away from the viewer, three science books, and a small model of a volcano. Warm desk lamp light. Leave the upper third of the picture plain and empty for a speech bubble. No writing on the books, the laptop or the walls."),
2: N("KG15", "ikinci el satış", "nesne resimlerinden konu seçme işi beş birimde tekrar ediyor",
  "Mrs. Aydın speaks in a podcast series about life online:\n\"I had a bike and two pairs of skis that nobody used. I took some photos, wrote a few sentences and put them on a website. In two days, people came to my house and bought all of them!\"\n\n**In which episode of the series does Mrs. Aydın speak?**",
  "A", "Episode 1", [("Episode 2", "'Bike' ve 'skis' sözcüklerini duyup spor alışverişini seçer; o satıcıdır."), ("Episode 3", "'I took some photos' ayrıntısını konuşmanın konusu sanır."), ("Episode 4", "Eve gelen kişileri yeni arkadaş diye yorumlar.")],
  "Konuşmanın ana fikri ile bölüm açıklaması aynı işi anlatmalıdır.", "Kullanmadığı eşyaların fotoğrafını koyup iki günde satıyor.", "Bu konu 1. bölümün açıklamasıdır.",
  uyaran="belge", gorsel_islev="Bölümlerin konusu yalnız dizi sayfasındadır.",
  g=lambda y: K8.ekran(y, "LIFE ONLINE · Podcast episodes", [["Episode 1", "Sell the things that you don't need"], ["Episode 2", "Buy sports clothes at good prices"], ["Episode 3", "Take better photos with your phone"], ["Episode 4", "Meet new friends in your city"]], tur="tahta", H=760)),
3: X("Ana mesaj, konuşmacının verdiği öğütte ve sorduğu soruda aranır.", "Kırıcı yorumlar üzüyor; 'Would I say this to their face?' diye düşünmek öneriliyor.", "Mesaj, internette başkalarına nazik olmaktır.",
  **sec("C", "We should be kind to others on the Internet.", [("We should ask before we post a classmate's photo.", "'Photos' sözcüğüne takılır; sorun fotoğraf değil yorumlardır."), ("We should make more jokes with our classmates.", "Öğrencilerin mazeretini rehber öğretmenin görüşü sanır."), ("We should talk face to face, not on the Internet.", "'To their face' ifadesini yüz yüze görüşme önerisi diye anlar.")])),
4: X("Konuşmanın konusu, iki kişinin de üzerinde durduğu sorundur.", "Defne: 'Were you playing games all night?' Ali: 'I played until midnight. I know it's too much.'", "Konu, Ali'nin çevrim içi oyunlara çok zaman ayırmasıdır.",
  **sec("B", "Ali spends too much time on online games.", [("Ali asks Defne to help him with his homework.", "'Homework' sözcüğünü duyup yardım isteği olduğunu sanır."), ("Defne wants to play an online game with Ali.", "Defne'nin sorusunu oyun daveti diye anlar."), ("Ali can't sleep because of his homework.", "'Midnight' ile ödevi yanlış ilişkilendirir; o saatte oyun oynamış.")])),
5: X("Haberin konusu, sorulan anket sorusundan ve sonuçların ortak alanından anlaşılır.", "'We asked teenagers what they do online.' Sonuçlar: video, oyun, sohbet, haber.", "Haber, gençlerin internette ne yaptığını anlatıyor.",
  **sec("A", "What teenagers do on the Internet", [("How long teenagers watch videos", "En yüksek sütunu ana konu yapar; yüzdeyi süre sanır."), ("Why teenagers don't read the news", "Son ayrıntıyı konu sanır; nedenden söz edilmiyor."), ("Which videos teenagers like the most", "'Most' ve 'videos' sözcüklerini birleştirir; video türü geçmiyor.")])),
6: X("Konuşulan konular, öğütlerin her biri başlıklarla eşlenerek bulunur.", "'Never share your password' → I. 'Don't write your home address' → II. Oyun satın almadan söz edilmiyor.", "Öğretmen I ve II'den söz ediyor.",
  dict(A="Şifre öğüdünü bulur, adres ve telefon bilgisini ayrı konu saymaz.", B="Kişisel bilgiyi bulur, internet deyince oyunun da geçtiğini varsayar.", C="Yalnız ilk iki maddeyi doğrular, III'ü metinle karşılaştırmadan ekler.")),
7: X("Ana konu, verilen örneklerin hepsini kapsayan ifadedir.", "Okul günleri bir saat bilgisayar; yemekte telefon yok: ikisi de aile kuralı.", "Kerem ailesinin internet kurallarını anlatıyor.",
  **sec("B", "His family's rules about using the Internet", [("His family's dinner time on school days", "'Dinner' ve 'school days' ayrıntılarını birleştirip konu yapar."), ("His plans for buying a home computer", "Resimdeki bilgisayara bakar, söylenenleri değerlendirmez."), ("His problems with his family's computer", "Süre sınırını bir arıza gibi yorumlar.")])),
8: X("Yazışmanın konusu, mesajlardaki yönergeden ve sonuçtan anlaşılır.", "'Press the green camera button' yönergesi, 'I can see you now!' sonucu.", "Zeynep büyükannesine görüntülü aramayı öğretiyor.",
  **sec("C", "Zeynep is teaching her grandma to make video calls.", [("Zeynep is choosing a new camera for her grandma.", "'Camera button' ifadesini fotoğraf makinesi sanır."), ("Zeynep is telling her grandma about a green phone.", "'Green' sıfatını düğme yerine telefona bağlar."), ("Zeynep is asking her grandma to visit her every day.", "'See each other every day' ifadesini ziyaret diye anlar.")])),
9: X("Konuşmacının tutumu, seçtiği sıfatlardan ve verdiği örneklerden çıkarılır.", "'Amazing', dil öğrenme, arkadaşlarla konuşma, 'can't imagine my life without it'.", "Mr. Kaya interneti çok yararlı buluyor.",
  **sec("A", "He thinks it is very useful.", [("He thinks it is hard to use.", "'New languages' ifadesinden zorluk çıkarır; olumsuz söz yok."), ("He thinks it takes too much time.", "'In seconds' ifadesini uzun süre sanır; hızlı olduğunu söylüyor."), ("He thinks he can live without it.", "'Can't imagine … without it' ifadesindeki olumsuzluğu atlar.")])),
10: X("Ana mesaj, kişinin yaşadığı olaydan çıkan derstir.", "70 yaşında; geçen yıl öğrenmiş; şimdi her gün haber okuyup e-posta gönderiyor.", "Mesaj: yeni bir şey öğrenmek için hiçbir zaman geç değildir.",
  **sec("B", "It is never too late to learn something new.", [("It is better to read the news on paper.", "'News' sözcüğünü alır; dede haberi internetten okuyor."), ("It is difficult to teach old people new things.", "Öğretme olayını bulur, sonucun başarılı olduğunu atlar."), ("It is important to write to your grandson.", "'E-mails' ile 'grandson' sözcüklerini yanlış birleştirir.")]),
  istem="An elderly man aged about 70 with a grey moustache, glasses and a knitted waistcoat sits at a kitchen table in front of a laptop turned slightly away from the viewer and smiles proudly; his teenage grandson, aged 14 with dark hair, stands behind his chair and gives a thumbs up. A glass of tea and a folded newspaper without readable text on the table. Leave the upper third of the picture plain and empty for a speech bubble. No writing anywhere."),
11: X("Duyurunun amacı, okurdan ne yapmasının beklendiğidir.", "Gün, saat, yer; 'Learn how to stay safe online!'; 'Everyone is welcome!'", "Duyuru insanları güvenli internet etkinliğine davet ediyor.",
  **sec("D", "To invite people to an event about safe Internet use", [("To warn people about a dangerous website", "'Safer' sözcüğünü belirli bir tehlike uyarısı sanır."), ("To tell people the new opening hours of the library", "Saat ve kütüphane bilgisini çalışma saati diye okur."), ("To find teachers for a computer course at the library", "'Learn how to' ifadesini öğretmen arama ilanı sanır.")])),
12: N("KG6", "sokak röportajı", "üç kişilik tik/çarpı tablosu beş birimde tekrar ediyor",
  "A radio reporter asks three teenagers the same question. We hear only their answers:\nCan: \"To repair my bike. There was a very good video about it.\"\nElif: \"To say 'hello' in five languages.\"\nEmre: \"To cook lentil soup. My grandma was surprised!\"\n\n**Which question did the reporter ask?**",
  "C", "What have you learned to do on the Internet?", [
    ("What kind of videos do you watch on the Internet?", "Yalnız Can'ın yanıtındaki 'video' sözcüğüne dayanır."),
    ("What do you teach other people on the Internet?", "Becerileri bulur, gençlerin öğreten değil öğrenen olduğunu atlar."),
    ("Who helps you when you use the Internet?", "'Grandma' sözcüğünü yardım eden kişi sanır.")],
  "Duyulmayan soru, bütün yanıtların ortak noktasından geriye gidilerek bulunur.", "Üç yanıt da 'to + fiil' ile yeni kazanılan bir beceriyi söylüyor.", "Soru, internette ne yapmayı öğrendikleridir."),
13: X("Başlık, sorun ile öneriyi birleştiren ana fikri taşır.", "Sabah yorgunluğu → yatakta telefon → ekran ışığı uykuyu bozuyor → telefonu odadan çıkar.", "En uygun başlık 'Screens and Sleep'tir.",
  **sec("B", "Screens and Sleep", [("Phones in the Morning", "İlk cümledeki 'morning' sözcüğüne takılır; sorun geceyle ilgilidir."), ("Light in Your Room", "'Light' ayrıntısını odanın ışığı sanır."), ("Experts on the Phone", "'Experts' ve 'phone' sözcüklerini ilişkisiz birleştirir.")])),
14: N("KG2", "e-kitap üzerine iki görüş", "tablet resmi seçme; metin okununca hazır",
  "Two students talk in a school podcast about reading:\nDefne: \"E-books are cheap, and I can carry a hundred stories in my bag. But after an hour, my eyes hurt.\"\nMert: \"I love the smell of paper books. I use my tablet only on holidays, because the screen makes my eyes tired.\"\n\n**What do Defne and Mert agree on?**",
  "D", "Reading on a screen isn't good for their eyes.", [
    ("E-books are cheaper than the books in shops.", "Yalnız Defne'nin söylediği bir yararı ortak görüş sanır."),
    ("Paper books are nicer because of their smell.", "Yalnız Mert'in söylediği nedeni ikisine birden yükler."),
    ("Tablets are useful only when they are on holiday.", "Mert'in alışkanlığını Defne için de geçerli sayar.")],
  "Ortak görüş, iki konuşmada da geçen düşüncedir.", "Defne: 'my eyes hurt'; Mert: 'the screen makes my eyes tired'.", "İkisi de ekranın gözlerini yorduğunu söylüyor."),
15: X("Ana bulgu, en çok verilen yanıttır; konuşma ile grafik aynı sonucu gösterir.", "Ödev %50 ('Half of them'), sohbet %30, oyun %20.", "En yaygın neden ödevdir.",
  **sec("A", "Homework is the most common reason for using the Internet.", [("Chatting is the most common reason for using the Internet.", "Ortadaki dilimi en büyük sanır; sohbet %30'dur."), ("Games are as common as homework for using the Internet.", "Oyun ile sohbeti toplayıp yalnız oyuna yazar."), ("Homework is the least common reason for using the Internet.", "'Half' ifadesinin en büyük pay olduğunu görmez.")])),
16: X("Konu, soruya verilen yanıtta açıklanır.", "Can: 'I'm taking an online English course. My teacher lives in London!'", "Can'ın çevrim içi İngilizce kursundan söz ediyorlar.",
  **sec("C", "An online English course that Can is taking", [("A trip to London that Can is planning", "'London' sözcüğünü gezi planı sanır; orada yaşayan öğretmendir."), ("A new English teacher at Can's school", "'Teacher' sözcüğünü bulur, dersin çevrim içi olduğunu atlar."), ("A computer that Can bought from London", "'Computer' ve 'London' sözcüklerini yanlış birleştirir.")])),
17: X("Özet, konuşmanın bütün öğütlerini abartmadan verir.", "Yazanı kontrol et, başka sitelerde ara, emin değilsen paylaşma.", "Bu öğütleri 'check before we believe or share' ifadesi toplar.",
  **sec("B", "We should check information online before we believe or share it.", [("We should stop reading news online because it isn't true.", "'Not everything is true' cümlesini 'hiçbiri doğru değil' diye abartır."), ("We should share the news when many websites write about it.", "Karşılaştırma öğüdünü bulur, yazanı ve doğruluğu denetlemeyi atlar."), ("We should write our own news on more than one website.", "'Who wrote it' ve 'other websites' ifadelerini haber yazmak sanır.")])),
18: N("KG7", "uygulamanın kullanıcı sayısı", "aslan–top–pizza–gitar resimleri dört birimde aynı",
  "In a podcast, the owner of an app tells its story:\n\"In January, only a few people used our app. In March, a famous singer talked about it, and by May we had thousands of new users. But they got bored quickly. In September, we were almost back at the beginning.\"\n\n**Which app does the speaker talk about?**",
  "A", "StudyGo", [("ChatBox", "Yalnız yükselişi izler, mayıstan sonraki düşüşü atlar."), ("PhotoFun", "Yalnız sondaki düşük sayıya bakar; bu uygulama ocakta yüksekti."), ("RunMate", "'Back at the beginning' ifadesini hiç değişmemek diye anlar.")],
  "Anlatılan öykü grafikte önce yükselen, sonra başladığı yere inen çizgiye karşılık gelir.", "Ocakta az, mayısta en yüksek, eylülde yeniden az.", "Bu biçim yalnız StudyGo çizgisindedir.",
  uyaran="grafik", gorsel_islev="Uygulamaların aylara göre kullanıcı sayısı yalnız çizgi grafiğindedir.",
  g=lambda y: F.cizgi(y, "Users of four apps (thousands)", ["Jan", "Mar", "May", "Jul", "Sep"], [("StudyGo", [3, 21, 55, 27, 9]), ("ChatBox", [16, 14, 20, 39, 58]), ("PhotoFun", [60, 52, 30, 17, 2]), ("RunMate", [45, 44, 45, 45, 44])], ymax=60, adim=10)),
19: X("Amaç, dinleyenlerden istenen davranışta görülür.", "Okuldan gelmeyen e-postalar şifre istiyor; 'Please don't answer them, and tell your teacher.'", "Müdür öğrencileri tehlikeli e-postalara karşı uyarıyor.",
  **sec("D", "To warn students about dangerous e-mails", [("To ask students for their school passwords", "Şifre isteyenin müdür olduğunu sanır; isteyen sahte e-postalardır."), ("To remind students to answer school e-mails", "'Don't answer' ifadesindeki olumsuzluğu atlar."), ("To tell students about a new e-mail address", "'Not from our school' bilgisini adres değişikliği sanır.")])),
20: X("Ana konu, sayılan bütün belirtilerin ortak nedenidir.", "Altı saat ekran → baş ağrısı, göz ağrısı, uykusuzluk; 'I need to take more breaks!'", "Ece fazla ekran süresinin yol açtığı sorunları anlatıyor.",
  **sec("C", "The problems that too much screen time causes", [("The reasons why she likes the computer lab", "Altı saat kalmasını sevgi belirtisi sanır."), ("The breaks between the lessons at her school", "'Breaks' sözcüğünü ders arası diye anlar."), ("The doctor that she visited for her headaches", "'Headaches' sözcüğünden doktora gittiğini varsayar.")])),
}
O = {
1: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the main idea of Yusuf's talk in ONE sentence.", "Yusuf uses the Internet to learn how to play the guitar.", 3, (1, "\"He plays five songs\" gibi yalnız bir ayrıntı yazan cevap 1 puan alır.")),
  ("Write TWO details that support the main idea.", "He watches free guitar lessons online. / He practises for an hour every day. / He can play five songs.", 2, (1, "Yalnız bir ayrıntı yazan cevap 1 puan alır.")),
  ("Choose another skill that people can learn online. Explain ONE advantage of learning it online.", "Cooking: you can stop the video and watch a step again.", 3, (1, "Beceriyi yazıp çevrim içi öğrenmenin yararını açıklamayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write what the programme is mainly about.", "Families who turn off their screens and spend time together in the evening.", 3, (1, "\"Families\" ya da \"games\" gibi eksik bir konu yazan cevap 1 puan alır.")),
  ("Write TWO things that families do on these evenings.", "They cook together. / They play board games. / They go for a walk.", 2, (1, "Yalnız bir etkinlik yazan cevap 1 puan alır.")),
  ("Explain why parents like these evenings.", "Because they talk to their children more.", 2, (1, "\"It is good\" yazıp konuşma nedenini belirtmeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write the main finding of the report in ONE sentence.", "Most students spend 3 hours online on Saturdays.", 3, (1, "Süreyi yazıp 'most students' bilgisini vermeyen cevap 1 puan alır.")),
  ("Calculate how many students spend 5 hours or more online on Saturdays.", "6 + 2 = 8 students.", 2, (1, "Yalnız bir sütunu (6 ya da 2) okuyan cevap 1 puan alır.")),
  ("Write ONE question that the class can add to the survey to learn more. Explain why it is useful.", "What do you do online on Saturdays? It shows if students study or play games.", 3, (1, "Uygun bir soru yazıp neden yararlı olduğunu açıklamayan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Write what the conversation is mainly about.", "Ali got a message from a stranger who asked for his home address.", 3, (1, "\"A message\" yazıp yabancıyı ya da adres isteğini belirtmeyen cevap 1 puan alır.")),
  ("Explain why Defne's advice is good.", "Strangers online can be dangerous, and his parents can help him.", 3, (1, "Öneriyi yineleyip nedenini yazmayan cevap 1 puan alır.")),
  ("Write ONE more thing that Ali can do to stay safe online.", "He can block the stranger. / He can make his account private.", 2, (1, "\"Be careful\" gibi genel kalan cevap 1 puan alır."))]),
5: dict(karar="yenile", kurgu="KG2", baglam_alani="radyoya katılan iki dinleyici", neden="sepet–kamera–kitap resimleri L2 ve SI2'de de aynı", gorsel=None, uyaran="metin",
  kok="A radio programme asks, \"Should schools use tablets and not paper books?\" Two people call the programme:\nCaller 1: \"Yes, they should. My daughter's school bag is too heavy, and her back hurts. A tablet weighs only half a kilo.\"\nCaller 2: \"I don't think so. My son has a tablet at school, but he plays games on it in lessons. He learned more from his books.\"",
  parts=[
  ("Write the main idea of each caller in ONE sentence.", "Caller 1: Tablets are better because school bags are too heavy with books. Caller 2: Books are better because students play games on tablets.", 4, (2, "İki dinleyiciden yalnız birinin görüşünü ve nedenini yazan cevap 2 puan alır.")),
  ("A school says, \"Our tablets open only school programs.\" Decide which caller's problem this solves. Explain your answer.", "Caller 2's problem, because his son can't play games on this tablet.", 3, (1, "\"Caller 2\" yazıp nedenini açıklamayan cevap 1 puan alır.")),
  ("Write your own opinion about the question with ONE reason.", "I think schools should use both because we can read on paper and watch videos on a tablet.", 2, (1, "Yalnız \"tablets\" ya da \"books\" yazıp nedenini söylemeyen cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
def _cizgiler(yol):   # dört uygulama: değer etiketi yok, okuma ızgaradan (etiketler eksene biniyordu)
    s, Y = [], F.Yazi(); W, H = 1600, 900; x0, x1, y0, y1 = 170, 1210, 160, 780
    F.baslik_bandi(s, Y, 50, 20, W - 100, 76, "Users of four apps (thousands)", F.P["yesil"], boy=36); s.append(F.rect(30, 110, W - 60, H - 130, "#FFFFFF", rx=16, sw=2))
    for v in range(0, 61, 10):
        b = y1 - (y1 - y0) * v / 60; s.append(F.line(x0, b, x1, b, sw=1.5, color=F.P["acik_gri"])); Y(70, b - 20, 80, 40, str(v), boy=30, hiza="sag", dikey="orta")
    s += [F.line(x0, y0, x0, y1, sw=3), F.line(x0, y1, x1, y1, sw=3)]
    X = [x0 + 60 + i * 230 for i in range(5)]
    for a, t in zip(X, ["Jan", "Mar", "May", "Jul", "Sep"]): Y(a - 80, y1 + 14, 160, 50, t, boy=32, kalin=True, hiza="orta")
    for ad, ds, rk, kes in [("StudyGo", [3, 21, 55, 27, 6], "#2F6DB5", ""), ("ChatBox", [16, 14, 20, 39, 58], "#E07B1F", "26 12"), ("PhotoFun", [60, 52, 30, 17, 10], "#3E8E41", "6 12"), ("RunMate", [45, 44, 45, 45, 44], "#7A4FB0", "30 10 6 10")]:
        p = [(a, y1 - (y1 - y0) * d / 60) for a, d in zip(X, ds)]
        s.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="7" stroke-dasharray="%s"/>' % (" ".join(f"{a},{b:.1f}" for a, b in p), rk, kes or "none")); s += [F.circle(a, b, 11, rk, sw=2.5) for a, b in p]
        Y(p[-1][0] + 60, p[-1][1] - 25, 250, 50, ad, boy=34, kalin=True, dikey="orta", renk=F._rgb(rk))
    return F.ciz(yol, H, s, Y)
T[4].update(kok="On Thursday after school, Defne phones Ali because he didn't do his homework again, and they talk about it in the pictures.\n\n**What is the phone conversation mainly about?**")
T[5].update(kok="A radio reporter shares the results of a survey with the graph on the station's website:\n\"We asked teenagers what they do online. Videos are the most popular answer. Games and chatting come next, and only a few teenagers use the Internet for reading news.\"\n\n**What is the report mainly about?**",
  celdiriciler={"B": "En yüksek sütunu ana konu yapar; yüzdeyi süre sanır.", "C": "Son ayrıntıyı konu sanır; nedenden söz edilmiyor.", "D": "'Videos' ve 'most popular' sözlerini birleştirir; video türü geçmiyor."}, uyaran="grafik", gorsel_islev="Etkinliklerin oranı yalnız grafiktedir.",
  g=lambda y: K8.cubuk(y, "What do teenagers do online? (%)", ["watch videos", "play games", "chat", "read news"], [45, 25, 20, 10], 50, 10, y_adi="Teenagers (%)", H=850))
T[12].update(**sec("C", "What did you learn to do on the Internet?", [
    ("What kind of videos do you watch online?", "Yalnız Can'ın yanıtındaki 'video' sözcüğüne dayanır."),
    ("What did you teach other people online?", "Becerileri bulur, gençlerin öğreten değil öğrenen olduğunu atlar."),
    ("Who helped you when you were online?", "'Grandma' sözcüğünü yardım eden kişi sanır.")]))
T[16].update(kok="While Zeynep is walking in the park, she calls Can, who is in his room at home. They talk about his evenings.\n\n**What are Zeynep and Can mainly talking about?**")
T[18].update(g=_cizgiler)
T[20].update(kok="On project day, Ece works in the school computer lab for six hours. Then she comes back to the classroom and talks to her friend Yusuf.\n\n**Which topic does Ece mainly talk about to Yusuf?**", uyaran="resim", gorsel_islev="Ece'nin sözleri yalnız konuşma balonundadır.",
  g=lambda y: K8.sahne(y, "ap_sinif", kisiler=[("ece", "on_uzgun", 0.25, 0.97, 0.55), ("yusuf", "on_duz", 0.75, 0.97, 0.55)], balonlar=[(0.04, 0.04, 0.92, 0.22, 0.27, 0.42, "Ece: After six hours in front of the screen, I get headaches, my eyes hurt and I can't sleep well. I need to take more breaks!")]))

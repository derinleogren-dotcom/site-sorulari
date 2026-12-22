# İngilizce 8 · E8.4.SI1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Aranan kişi yoksa telefonu açan bunu kibarca söyler ve mesaj almayı önerir.", "Kerem Elif'i istiyor; Elif büyükannesinde.", "Annenin yanıtı 'Sorry, she's not at home. Can I take a message?' olmalıdır.",
  **sec("D", "Sorry, she's not at home. Can I take a message?", [("Speaking. What can I do for you, Kerem?", "'Speaking' sözünü aranan kişinin kendisi söyler; açan annedir."), ("Hold on, please. I'll get her for you.", "Elif'in evde olduğunu varsayar; durum cümlesini atlar."), ("Sorry, you have the wrong number.", "Aranan kişinin orada olmamasını yanlış numara sanır.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a boy aged 13 with very short brown hair and a blue T-shirt stands on a balcony with flower pots and holds a mobile phone to his ear, a basketball under his other arm. Right panel: a woman aged about 40 with tied brown hair and a kitchen apron holds a mobile phone to her ear next to a small hall table; on the table there are a pen and a blank notepad; an empty girl's coat hanger on the wall. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
2: X("Eksik soru, kendisinden sonra gelen yanıta uymalıdır.", "Yanıt: 'Sure, go ahead. I'm writing it down.' Sekreter not almaya hazır.", "Defne mesaj bırakıp bırakamayacağını sormuştur.",
  **sec("B", "Can I leave a message for him, please?", [("Can I speak to him for a minute, please?", "Mr. Ak'ın toplantıda olduğunu ve sekreterin yazdığını atlar."), ("Can I take a message for him, please?", "'Take' ile 'leave' fiillerini karıştırır; mesajı alan sekreterdir."), ("Can you tell me his number, please?", "'Writing it down' ifadesini numara yazmak sanır; yazan sekreterdir.")])),
3: X("Yanıttaki bilgi türü, sorunun ne sorduğunu gösterir.", "Yanıt 'At 9 a.m. on weekdays' bir saat bildiriyor.", "Emre açılış saatini sormuştur.",
  **sec("C", "What time do you open?", [("How long is a lesson?", "Süre ile saati karıştırır; yanıt 'one hour' gibi olurdu."), ("Which days are you closed?", "'On weekdays' bölümüne bakar, 'at 9 a.m.' bilgisini atlar."), ("How much is a ticket?", "Yanıttaki 9 sayısını fiyat sanır.")])),
4: X("'Could you speak up?' isteğine sesi yükseltip duyulup duyulmadığını sorarak karşılık verilir.", "Ali otobüsün yanında; Zeynep onu duyamıyor.", "Uygun yanıt 'Is this better? Can you hear me now?' sözüdür.",
  dict(B="'Could you…?' kalıbını yardım teklifi sanıp geri çevirir.", C="Zeynep'in çağrılması gerektiğini düşünür; konuşan zaten odur.", D="Duyulmama sorununu yanlış numara sorunu sanır."),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a girl aged 13 with a dark ponytail and a light blue jumper sits at her desk, holds a mobile phone to one ear and covers the other ear with her hand, straining to hear. Right panel: a boy aged 13 with brown hair and an orange T-shirt stands at a crowded city bus stop next to a big blue bus and a street musician with a drum, phone at his ear. Leave the top third of each panel plain and empty for a speech bubble. No writing on the bus or anywhere else."),
5: X("Soru çarşambayı sorar; grafikte o günün sütunu okunur.", "Mon 30, Tue 15, Wed 45, Thu 60 dakika.", "Çarşamba 45 dakika konuşmuştur.",
  **sec("D", "I talked for about forty-five minutes.", [("I talked for about fifteen minutes.", "Bir önceki günün, salının sütununu okur."), ("I talked for about half an hour.", "Pazartesi sütununu okur; 'half an hour' 30 dakikadır."), ("I talked for about an hour.", "En yüksek sütunu seçer; o gün perşembedir.")])),
6: X("Arayan bilgi ister; telefonu açan ise bekletme ve yönlendirme sözlerini söyler.", "I kapanış saatini, II kitabı, IV fiyatı sorar; III hatta bekletme sözüdür.", "Kerem I, II ve IV'ü sorabilir.",
  dict(A="'Hold on, please' cümlesini kibar olduğu için arayana da uygun görür.", B="Kitap sorusunu bulur, III'ün soru bile olmadığını görmez.", D="Fiyat sorusunu bulur, saat ve kitap sorularını atlar.")),
7: X("İki bilgi soran kişiye iki bilgi içeren yanıt verilir.", "Defne filmin saatini ve bilet fiyatını soruyor.", "Saat ve fiyatı birlikte veren yanıt A'dır.",
  **sec("A", "It starts at 7 p.m., and the tickets are 100 liras.", [("It finishes at 9 p.m., and the tickets are 100 liras.", "Başlama saatini soran 'start' fiilini 'finish' ile karıştırır."), ("It starts at 7 p.m., and it's a very funny film.", "İlk soruyu yanıtlar, fiyat sorusunu atlar."), ("It takes two hours, and the tickets are 100 liras.", "Başlama saati yerine filmin süresini verir.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a girl aged 13 with long red hair and a red jacket sits on a park bench with a mobile phone at her ear and a small open notebook on her knee. Right panel: a young man in a red waistcoat sits behind the glass of a cinema ticket desk, holds a desk telephone and smiles; a popcorn machine behind him. Leave the top third of each panel plain and empty for a speech bubble. No writing, no posters with text, no numbers."),
8: X("Eksik satır, önceki soruya yanıt vermeli ve sonraki yanıta uymalıdır.", "2: 'How can I help you?' 4: 'Sure. What's your address?'", "Garsonun adres istemesi için Can sipariş vermiş olmalıdır.",
  **sec("B", "I'd like to order a large pizza, please.", [("I'd like to book a table for two, please.", "Sipariş ile rezervasyonu karıştırır; masa için adres sorulmaz."), ("I'd like to speak to the manager, please.", "'Sure' yanıtına uyar ama ardından adres sorulmasını açıklamaz."), ("I'd like to know your address, please.", "Adresi soranın garson olduğunu görmez, rolleri değiştirir.")])),
9: X("Soru ile yanıt aynı bilgi türünü taşımalıdır.", "'Who's calling?' bir isim ister; verilen yanıt isim söylemiyor.", "Uyumsuz çift D'dir; doğru yanıt 'It's Ece.' gibi olmalıdır.",
  dict(A="'Yes, please' ile başlayan yanıtın mesaj bıraktığını görmez.", B="'Out' sözcüğünün 'evde değil' anlamına geldiğini bilmez.", C="Soruya soruyla karşılık verilemeyeceğini sanır; konuşan sesini denetliyor.")),
10: N("KG3", "hastalıktan kalkan dede", "ezber 'How are you?' yanıtı",
  "On a Sunday morning, Can calls his grandfather in the village:\nCan: Hi Grandpa! How are you?\nGrandpa: I've been in bed with a cold since Friday, but I feel better today.\nCan: ______\nGrandpa: Thank you, dear. Your aunt is here, so I've got everything.\n\n**Which sentence completes the phone call?**",
  "A", "I'm glad to hear that. Do you need any help?", [
    ("Congratulations! You must be very proud.", "'Better' sözcüğünü başarı sanır; kutlanacak bir olay yok."),
    ("I'm sorry to hear that. Can I speak to my aunt?", "Hastalığa üzülür; dedenin teşekkürü ve yanıtı bu soruya uymaz."),
    ("That's a pity. Are you coming to us on Friday?", "'Friday' sözcüğünü gelecek bir plan sanır.")],
  "Yanıt, hem önceki habere hem de kendisinden sonra gelen cümleye uymalıdır.", "Haber: iyileşiyor. Sonraki cümle: 'I've got everything' → yardım sorulmuş.", "Sevindiğini söyleyip yardım öneren cümle A'dır."),
11: X("Karşılaşılacak yanıt, aranan saat ile çalışma saatleri karşılaştırılarak kestirilir.", "Pazartesi 10.00'da arıyor; dükkân her gün 11.00–23.00 açık.", "Dükkân henüz açılmamıştır; saat 11'de aramaları istenir.",
  dict(A="Siparişin verildiğini varsayar; Kerem daha yeni arıyor.", B="Kapalı olduğunu bulur, 'Open every day' bilgisini atlar.", D="Sabah olduğu için açık sanır; açılış saatini okumaz.")),
12: N("KG8", "dişçi randevusu ve ajanda", "parti/piknik getirme tablosu üç birimde tekrar ediyor",
  "The dentist's secretary calls Elif: \"The dentist is free on Tuesday, Wednesday and Thursday at four. Can you come on Tuesday?\" Elif looks at her planner.\n\n**What is the best answer for Elif?**",
  "B", "I'm afraid I can't on Tuesday. Is Wednesday OK?", [
    ("Yes, that's fine. I'll be there on Tuesday.", "Önerilen günü kabul eder, salı günkü gitar dersini görmez."),
    ("I'm afraid I can't on Tuesday. Is Thursday OK?", "Salıyı eler, perşembe günkü maçı gözden kaçırır."),
    ("I'm afraid I can't on Wednesday. Is Tuesday OK?", "Ajandadaki boş gün ile dolu günü ters okur.")],
  "Uygun yanıt, iki takvimde de boş olan günü önermelidir.", "Saat 4: salı gitar dersi, çarşamba boş, perşembe voleybol maçı.", "Elif salıyı reddedip çarşambayı önermelidir.",
  uyaran="tablo", gorsel_islev="Elif'in hangi gün boş olduğu yalnız ajandadadır.",
  g=lambda y: K8.tablo(y, "Elif's planner", ["Day", "3 p.m.", "4 p.m.", "5 p.m."], [["Tuesday", "—", "guitar lesson", "—"], ["Wednesday", "maths course", "—", "—"], ["Thursday", "—", "volleyball match", "volleyball match"]], ilk_gen=0.24, renk="yesil", H=720)),
13: N("KG4", "telefon numarası doğrulama", "karışık satır sıralama işi L2 ve W1'de de var",
  "Mrs. Ay calls a clinic and leaves her phone number:\nMrs. Ay: My number is 0555 041 72 36.\nSecretary: Let me repeat it. 0555 041 72 63. Is that right?\n\n**What should Mrs. Ay say?**",
  "C", "No, sorry. The last two numbers are three six.", [
    ("Yes, that's right. Thank you for your help.", "İki numarayı basamak basamak karşılaştırmaz, sondaki değişikliği kaçırır."),
    ("No, sorry. The last two numbers are six three.", "Hatayı bulur ama sekreterin yanlış yazdığı sayıyı yineler."),
    ("No, sorry. It starts with zero five four five.", "Yanlış olmayan baştaki rakamları düzeltmeye kalkar.")],
  "Tekrarlanan bilgi, asıl bilgiyle parça parça karşılaştırılır.", "Doğrusu …72 36; sekreter …72 63 diyor.", "Son iki rakam 'three six' olarak düzeltilmelidir."),
14: X("Yanıttaki zaman kipi ve bilgi, sorunun ne olduğunu gösterir.", "Yanıt: 'Not much. I'm studying for the maths exam.' (şu an yapılan iş).", "Soru 'What are you doing?' olmalıdır.",
  **sec("D", "Hi Defne! What are you doing?", [("Hi Defne! Where are you going?", "Şimdiki zamanı bulur, yanıtın yer bildirmediğini atlar."), ("Hi Defne! What do you study?", "'Studying' sözcüğüne bakar; soru genel, yanıt şu anla ilgilidir."), ("Hi Defne! How was the exam?", "'Exam' sözcüğüne takılır; sınav daha yapılmamış.")])),
15: X("'Most students' en büyük dilime karşılık gelir.", "Arkadaş %50, ödev %30, aile %20.", "Öğrencilerin çoğu arkadaşlarıyla konuşmak için arıyor.",
  **sec("B", "Most of them call to chat with their friends.", [("Most of them call to ask about homework.", "İkinci büyük dilimi (%30) en büyük sanır."), ("Most of them call to talk to their families.", "En küçük dilimin (%20) simgesini yanlış okur."), ("Half of them call to ask about homework.", "'Yarısı' bilgisini bulur, yanlış nedene bağlar.")])),
16: X("'Do you have…?' sorusuna kütüphane adına 'we' ile yanıt verilir.", "Zeynep bir kitap soruyor; görevli hem yanıtlıyor hem ödünç süresini söylüyor.", "Uygun yanıt 'Yes, we do. You can borrow it for two weeks.' cümlesidir.",
  **sec("A", "Yes, we do. You can borrow it for two weeks.", [("Yes, she does. You can call her in two weeks.", "'The Little Prince' adını bir kişi sanır."), ("Yes, we are. You can come before 6 p.m.", "Soruyu 'Are you open?' diye duyar; yardımcı fiile bakmaz."), ("Yes, I did. I read it two weeks ago.", "Soruyu görevlinin kitabı okuyup okumadığı sanır.")])),
17: N("KG3", "meşgul müdür", "kibar istek seçme işi W1'de aynen var",
  "Ece calls Mr. Ateş's office about a school project:\nEce: Hello. Could I speak to Mr. Ateş, please?\nSecretary: He's on another line at the moment.\nEce has plenty of time, and she doesn't want to call again.\n\n**What should Ece say?**",
  "D", "That's OK. Can I hold for a few minutes?", [
    ("That's OK. Can I call him back tomorrow?", "Kibar yanıtı bulur, Ece'nin yeniden aramak istemediğini atlar."),
    ("I'm sorry. I've got the wrong number.", "'Another line' ifadesini yanlış hatta düştüğü anlamında okur."),
    ("I'm sorry. When will he be in the office?", "Başka hatta konuşan müdürün ofis dışında olduğunu sanır.")],
  "'On another line' kişinin o anda başka bir telefonla konuştuğunu bildirir.", "Müdür ofiste ama meşgul; Ece beklemek istiyor, yeniden aramak istemiyor.", "Ece hatta bekleyip bekleyemeyeceğini sormalıdır.", zorluk="orta"),
18: N("KG6", "tek taraflı duyulan konuşma", "dört mekân resminden yer seçme işi üniteye yayılmış",
  "Can hears only his mother's side of a phone call:\n\"Hello. It's the washing machine again. … Yes, it makes a terrible noise, and it doesn't take any water. … No, you repaired it last month. … Tomorrow after five is fine. … Thank you.\"\n\n**Who is Can's mother talking to?**",
  "C", "a repair service", [("a cleaning company", "'Washing' sözcüğünden temizlik şirketini çıkarır."), ("a noisy neighbour", "'Terrible noise' ifadesini komşu şikâyeti sanır; ses makineden geliyor."), ("an electronics shop", "Yeni makine alınacağını düşünür; 'you repaired it' ipucunu atlar.")],
  "Duyulmayan kişinin kim olduğu, duyulan yanıtlardaki ipuçlarından geriye gidilerek bulunur.", "'It's the washing machine again', 'you repaired it last month', gelme saati.", "Karşıdaki kişi onarım servisidir."),
19: X("Kibar ret üç parçadan oluşur: isteklilik, gerekçe, yeni öneri.", "Kerem'in yarın piyano dersi var; Yusuf yarın için çağırıyor.", "Üç parçayı da taşıyan yanıt A'dır.",
  **sec("A", "I'd love to, but I have a piano lesson tomorrow. How about Sunday?", [("I'd love to. I have a piano lesson, but I can come tomorrow at ten.", "Dersin yarın olduğunu ve planla çakıştığını hesaba katmaz."), ("I'm sorry, but I don't like computer games. How about Sunday?", "Reddetme kalıbını bulur, gerçek gerekçe yerine başka bir neden yazar."), ("I'm sorry, but you have a piano lesson tomorrow. How about Sunday?", "Dersi olan kişinin Yusuf olduğunu söyler, kişileri karıştırır.")])),
20: X("Karşıdaki kapatmak istediğinde anlayışla karşılanıp veda edilir.", "Emre: 'I have to go now. My mum is calling me.'", "Can'ın yanıtı 'OK. Talk to you later. Bye!' olmalıdır.",
  **sec("B", "OK. Talk to you later. Bye!", [("OK. Hold on. I'll get her for you.", "'My mum is calling' ifadesini annenin telefonda olduğu diye anlar."), ("Sorry, she isn't here. Bye!", "Emre'nin annesini aradığını sanır."), ("Hi! Thanks for calling me back.", "'Calling' sözcüğüne bakıp görüşmenin başladığını düşünür.")])),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("Write what Ali's father says in the empty box.", "Sorry, he's at the swimming pool. Can I take a message?", 3, (1, "Yalnız Ali'nin nerede olduğunu yazıp yardım önermeyen cevap 1 puan alır.")),
  ("Write Defne's answer. She wants Ali to call her back.", "Yes, please. Can you tell him to call me back?", 3, (1, "\"Call me\" gibi isteği anlaşılan ama rica cümlesi kurmayan cevap 1 puan alır.")),
  ("Ali comes home and calls Defne. Write his first TWO sentences on the phone.", "Hi Defne, it's Ali. My dad told me that you called.", 3, (1, "Kendini tanıtıp neden aradığını söylemeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG9", parts=[
  ("Write TWO questions about information that is NOT in the notice.", "How long is each lesson? / Who is the teacher? / How many weeks does the course last? / Is there an age limit?", 4, (2, "Duyuruda bulunmayan bilgiyi soran yalnız bir soru yazan cevap 2 puan alır; duyuruda yazan bilgi (fiyat, gün) sorulursa puan verilmez.")),
  ("Your friend asks, \"Can I come on Friday?\" Answer your friend. Use the information in the notice.", "No, you can't. The lessons are on Mondays and Wednesdays at 10 a.m.", 3, (1, "\"No\" yazıp ders günlerini belirtmeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Answer your friend's question with a number: \"Which kind of film is the most popular?\"", "Comedy is the most popular. Twelve students like it.", 2, (1, "Film türünü yazıp öğrenci sayısını yazmayan cevap 1 puan alır.")),
  ("Your friend asks, \"Shall we watch a drama or an animal film with your class?\" Answer and give a reason from the graph.", "Let's watch an animal film because eight students like animal films, but only six students like dramas.", 4, (2, "Doğru türü seçip grafikten sayı ya da karşılaştırma vermeyen cevap 2 puan alır.")),
  ("Ask your friend ONE question about his class survey.", "Which kind of film is the most popular in your class?", 2, (1, "Ne sorduğu anlaşılan ama soru düzeni hatalı olan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Write the phone conversation in at least SIX lines. Use all the information.", "R: Good evening, Lezzet Restaurant. / You: Hello, I'd like to book a table for five on Saturday at 8 p.m. / R: I'm afraid we're full at 8. Is 9 OK? / You: Yes, that's fine. / R: What's your name, please? / You: It's Kaya. Thank you!", 7, (4, "Gün, kişi sayısı, dolu saat ve yeni saat bilgilerinden birini ya da ikisini eksik bırakan cevap 4 puan alır.")),
  ("Your little brother must go to bed at nine. Write another answer to the restaurant's offer. Give the reason.", "I'm afraid nine is too late for us because my little brother goes to bed at nine. Do you have a table at seven?", 3, (1, "Öneriyi reddedip gerekçe yazmayan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write what Kerem says to Elif. Give a reason and offer another time.", "Sorry Elif, I'm in the library, so I can't talk now. Can I call you back at five?", 4, (2, "Gerekçe ile yeni zaman önerisinden yalnız birini yazan cevap 2 puan alır.")),
  ("Write Elif's answer.", "Sure, no problem. Talk to you later.", 2, (1, "\"OK\" gibi tek sözcükle yetinen cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
def _konusan(ad, poz="on_duz", ikon=None):   # telefon görüşmesi paneli: göğüsten yukarı kişi, köşede telefon simgesi
    kd = poz == "yan_telefon"
    return lambda x, y, w, h: (F.K.kisi(ad, poz, x + w / 2, y + h * (1.85 if kd else 2.25), h * (1.75 if kd else 2.15), ayna=False)
        + ("" if kd else F.nesne_ikon("akilli_telefon", x + 75, y + 75, 80, "#FFFFFF")) + (F.K.ikon(ikon)(x + w - 110, y + h - 90, 140) if ikon else ""))
T[2].update(gorsel_islev="Sekreterin yanıtı yalnız görüşmenin ikinci resmindedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [_konusan("defne", "yan_telefon"), _konusan("ogrt_k")], sutun=2, alt_yazilar=["Defne: ______________________", "Secretary: Sure, go ahead. I'm writing it down."], H=470, boy=38))
T[14].update(veri="Yanıt: 'I'm studying for the maths exam.' (şu an yapılan iş).", gorsel_islev="Defne'nin yanıtı yalnız görüşmenin ikinci resmindedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [_konusan("ali", "yan_telefon"), _konusan("defne", "yan_telefon", "kitap_yigini")], sutun=2, alt_yazilar=["Ali: ______________________", "Defne: I'm studying for the maths exam."], H=470, boy=38))
T[15].update(kok="Emre's class made a pie chart of why they make phone calls. His teacher calls him and asks: \"Why do most students in your class make phone calls?\"\n\n**Which answer is correct according to the chart?**",
  veri="Arkadaş %55, ödev %30, aile %15; yarıdan çoğu arkadaşıyla konuşuyor.", celdiriciler={"A": "İkinci büyük dilimi (%30) en büyük sanır.", "C": "En küçük dilimin (%15) rengini yanlış okur.", "D": "Yarıya yakın dilimi bulur, onu ödev rengiyle eşler."},
  gorsel_islev="Arama nedenlerinin oranı yalnız daire grafiğindedir.", uyaran="grafik",
  g=lambda y: K8.pasta(y, "Why do we make phone calls? · Emre's class", ["to chat with friends", "to ask about homework", "to talk to family"], [55, 30, 15]))
T[16].update(gorsel_islev="Zeynep'in sorusu yalnız görüşmenin ilk resmindedir.", uyaran="resim",
  g=lambda y: F.paneller(y, [_konusan("zeynep", "yan_telefon"), _konusan("ogrt_k", ikon="kitap_yigini")], sutun=2, alt_yazilar=["Zeynep: Hello. Do you have the book 'The Little Prince'?", "Librarian: ______________________"], H=470, boy=38))
T[19].update(kok="Kerem has a piano lesson at ten tomorrow morning, but Yusuf calls him with an invitation: \"Can you come to my house at ten tomorrow morning? We can play computer games.\"\n\n**Which is the best answer for Kerem?**",
  veri="Kerem'in yarın saat onda piyano dersi var; Yusuf da yarın saat on için çağırıyor.",
  **sec("A", "I'd love to, but I have a piano lesson then. How about Sunday afternoon?", [("I'd love to. I have a piano lesson then, but I can come at ten.", "Dersin de saat onda olduğunu ve iki işin çakıştığını hesaba katmaz."), ("I'm sorry, but I don't like computer games. How about Sunday afternoon?", "Reddetme kalıbını bulur, gerçek gerekçe yerine başka bir neden yazar."), ("I'm sorry, but you have a piano lesson then. How about Sunday afternoon?", "Dersi olan kişinin Yusuf olduğunu söyler, kişileri karıştırır.")]))

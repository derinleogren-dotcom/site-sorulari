# İngilizce 8 · E8.4.R1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Neden, Elif'in ilk yanıtında açıkça verilir.", "'I'm in the library. I can't talk here. Everyone must be quiet.'", "Elif kütüphanede sessiz olması gerektiği için konuşamıyor.",
  **sec("B", "She is in the library, and people must be quiet there.", [("She is busy with the project, and she can't stop now.", "'Project' sözcüğünü nedene bağlar; projeden söz eden Can'dır."), ("She is in a lesson, and it will finish after five.", "'After 5' bilgisinden Elif'in derste olduğunu çıkarır."), ("She is at a noisy place, and she can't hear Can.", "Sorunun gürültü olduğunu sanır; mesajda tersine sessizlik isteniyor.")])),
2: X("Ana fikir, metnin yalnız bir cümlesini değil bütününü kapsar.", "1876'daki ilk arama → büyük ve ağır telefonlar → bugünkü cep telefonları.", "Metin telefonun zamanla nasıl değiştiğini anlatır.",
  **sec("A", "How telephones have changed over time", [("Why the first telephones were heavy", "Yalnız ortadaki ayrıntıyı ana fikir yapar; nedeni de anlatılmıyor."), ("How Bell and Watson became friends", "Metinde geçen iki kişiye takılır, konunun telefon olduğunu atlar."), ("What rich people bought in the past", "'Only rich people had them' ayrıntısını metnin konusu sanır.")])),
3: X("Olumsuz soruda ilandaki her satır bir seçenekle eşlenir; eşleşmeyen aranır.", "İlan: 6 inç ekran, iki gün giden pil, kamera, fiyat ve arama numarası.", "Telefonun rengi ilanda yoktur.",
  dict(A="'ONLY 1,999 TL' satırını fiyat bilgisi olarak görmez.", B="'Battery lasts 2 days' cümlesindeki 'lasts' fiilini bilmez.", C="'6-inch' ifadesinin ekran boyutu olduğunu anlamaz.")),
4: X("Bilinmeyen sözcük, yanındaki açıklama cümlesiyle çözülür.", "'Everybody was calling at the same time' → hat başkaları tarafından kullanılıyor.", "'Engaged' burada 'busy' (meşgul) demektir.",
  **sec("C", "busy", [("broken", "Ulaşılamayan hattı bozuk sanır; herkes arayabiliyor."), ("closed", "Muayenehanenin kapalı olduğunu düşünür; sözcük hattı anlatıyor."), ("silent", "Telefonun açılmamasını sesin kapalı olmasına bağlar.")])),
5: X("Metindeki sıralama sözleri sütunların yüksekliğine çevrilir.", "Most → mesaj 50; the second most popular → arama 35; only a few → e-posta.", "Telefon aramaları 35'lik sütundur.",
  dict(A="'Phone calls'u en az kullanılan yol sanır.", B="Sıralamaya sondan başlar ve üçüncü sütunu seçer.", D="'Most popular' sözünü görür, önündeki 'second' sözcüğünü atlar.")),
6: X("Her öncül, afişteki ilgili öğütle ayrı ayrı sınanır.", "'Say your name first' → I. 'Don't call late at night' → II'ye ters. 'Never talk loudly on a bus' → III.", "I ve III doğru, II yanlıştır.",
  dict(A="I'i bulur, otobüsün toplu taşıma olduğunu düşünmeyip III'ü eler.", B="'Midnight' ile 'late at night' ifadelerini aynı görmez, I'i de atlar.", C="II'deki 'It's OK' ifadesini okumadan üçünü de doğru sayar.")),
7: X("Planın son hâli, iki tarafın da kabul ettiği gün, saat ve yerdir.", "Cumartesi Defne'nin dans dersi var → 'Sunday at 2 p.m.?' → 'Great! In front of the cinema.'", "Pazar saat 14.00'te sinemanın önünde buluşacaklar.",
  **sec("B", "On Sunday at 2 p.m. in front of the cinema", [("On Saturday at 2 p.m. in front of the cinema", "İlk önerilen günü alır, Defne'nin reddettiğini atlar."), ("On Sunday at 2 p.m. at the dance school", "Dans dersini buluşma yeri sanır."), ("On Saturday at 2 p.m. at the dance school", "Reddedilen günü ve nedenini planın kendisi gibi okur.")])),
8: X("Sesli mesajda istenen iş, son cümledeki emir kipinde bulunur.", "'The doctor can't see you on Tuesday morning. Please call us back to choose a new time.'", "Ece arayıp yeni bir saat seçmelidir.",
  **sec("C", "Call the office and choose a new time", [("Go to the office on Tuesday morning", "Eski randevuyu geçerli sanır, 'can't see you' bölümünü atlar."), ("Wait for the doctor's second message", "Arama işini doktorun yapacağını düşünür; 'call us back' Ece'ye söyleniyor."), ("Send the office a message about the time", "Yapılacak işi bulur, istenen yolun aramak olduğunu kaçırır.")])),
9: X("Zamir, kendisinden önce söz edilen ve cümleye anlamca uyan adın yerini tutar.", "Dedenin her gün kullandığı ve sevdiği şey, yazının konusu olan eski telefondur.", "'It' burada 'the old phone' yerine kullanılır.",
  **sec("D", "the old phone", [("the round dial", "Zamire en yakın adı seçer; dede yalnız çevirme kadranını kullanmaz."), ("the house", "'At home' ifadesine bakar; metin evi anlatmıyor."), ("the blog", "Metnin yazıldığı yeri zamirin karşılığı sanır.")])),
10: X("Metindeki her izin, tablodaki bir işaretle eşlenir.", "Telefon ✓, televizyon ✗, bilgisayar ✗.", "Bu üç işaret birlikte yalnız Can'ın satırındadır.",
  **sec("A", "Can's", [("Elif's", "Telefon iznine bakar, televizyon sütunundaki tiki görmez."), ("Emre's", "Televizyonun yasak olduğunu bulur, telefon sütununu atlar."), ("Defne's", "İlk iki sütunu denetler, bilgisayar sütununa bakmaz.")]),
  kok="Four friends made a table of what their parents let them use on school days (✓ = allowed, ✗ = not allowed). One of them writes:\n\"On school days, my parents let me use my phone, but I can't watch TV or play computer games.\"\n\n**Whose row in the table matches the text?**",
  uyaran="tablo", gorsel_islev="Kimin neyi kullanabildiği yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "On school days, I can use…", ["Name", "my phone", "the TV", "the computer"], [["Can", "OK", "X", "X"], ["Elif", "OK", "OK", "X"], ["Emre", "X", "X", "OK"], ["Defne", "OK", "X", "OK"]], ilk_gen=0.2, renk="turuncu", H=820)),
11: X("Çıkarım, metindeki ipuçlarının birleştirilmesiyle yapılır; metinde aynen yazmaz.", "Yusuf köydeydi; Kerem 'no phone signal there?' diye soruyor.", "Yusuf büyük olasılıkla sinyal olmadığı için yanıt veremedi.",
  **sec("C", "Yusuf probably couldn't answer because there was no signal.", [("Yusuf probably didn't answer because he was angry with Kerem.", "Yanıtsız kalan aramaları kızgınlığa bağlar; mektupta kızgınlık belirtisi yok."), ("Kerem probably went to the village to see Yusuf's family.", "'You were at your grandmother's village' cümlesindeki kişiyi karıştırır."), ("Yusuf's mum probably didn't know where Yusuf was.", "'Your mum said…' cümlesini atlar; yeri anneden öğreniyor.")])),
12: X("Sorun, gönderilen ilk mesaj ile yanıtın uyuşmamasından anlaşılır.", "Mesaj 'Mum,' diye başlıyor; yanıt: 'This is Ali, not your mum!'", "Zeynep mesajı yanlış kişiye göndermiştir.",
  **sec("B", "Zeynep sent the message to the wrong person.", [("Zeynep's mum didn't answer Zeynep's message.", "Yanıtı annenin vermediğini görür; mesajın ona hiç gitmediğini atlar."), ("Ali forgot to buy some bread on his way home.", "Ekmek isteğinin Ali'ye yazıldığını sanır."), ("Ali used his mum's phone to write to Zeynep.", "'Not your mum' ifadesini telefonun sahibiyle ilgili sanır.")])),
13: N("KG17", "asansördeki acil telefon", "boş resim paneli; cevap sıralamadan hazır okunuyordu",
  "Can is alone in a lift, and it stops between two floors. He reads the notice next to the emergency phone. He presses the yellow button quickly and takes his finger off, but nobody answers.\n\n**Why doesn't anybody answer Can?**",
  "D", "He didn't press the button long enough.", [
    ("He didn't say the number of the lift.", "İkinci adımı ilk adımın koşulu sanır; numara biri yanıt verince söylenir."),
    ("He didn't wait for the engineer.", "Üçüncü adımı neden olarak seçer; daha kimse aranmadı."),
    ("He didn't try to open the door.", "Kapıyı açmanın gerekli olduğunu düşünür; duyuru bunu yasaklıyor.")],
  "Sonucun nedeni, talimattaki hangi adımın eksik yapıldığına bakılarak bulunur.", "Duyuru: 'Press the yellow button for five seconds.' Can hemen bırakıyor.", "Düğmeye beş saniye basmadığı için arama başlamamıştır.",
  uyaran="belge", gorsel_islev="Düğmeye ne kadar basılacağı yalnız duyuruda yazar.",
  g=lambda y: K8.afis(y, "LIFT 3 · EMERGENCY PHONE", [(None, "1. Press the yellow button for five seconds."), (None, "2. When somebody answers, say the number of the lift."), (None, "3. Wait for the engineer.")], renk="kirmizi", alt="Never try to open the door.", kenar="kagit", H=760)),
14: X("Başlık, metnin sorununu ve önerisini birlikte karşılamalıdır.", "Günde beş saatten çok kullanım → göz ve uykuya zarar → yatmadan önce kapatma önerisi.", "En uygun başlık 'Too Much Phone Time'dır.",
  **sec("B", "Too Much Phone Time", [("How to Sleep Better at Night", "Yalnız uyku ayrıntısını alır; metin genel olarak telefonu anlatır."), ("Five Good Phones for Teens", "'Five' ve 'phones' sözcüklerini bulur, anlamlarına bakmaz."), ("Doctors on the Phone", "Metinde geçen doktorların telefonda konuştuğunu sanır.")])),
15: X("Metindeki 'most of the money' ifadesi grafikteki en büyük dilimi gösterir.", "İnternet %60, aramalar %25, mesajlar %15.", "Mobil internetin payı %60'tır.",
  **sec("A", "60%", [("25%", "Telefon simgesine bakıp internetin orada olduğunu sanır; o dilim aramalardır."), ("15%", "'Don't send many' ifadesini internetle eşler; o dilim mesajlardır."), ("40%", "Aramalar ile mesajları toplar: 25 + 15.")])),
16: N("KG8", "farklı ülkelerdeki arkadaşlar", "gürültülü yerde duyamama L1 ve SI1'de de var",
  "Emre in İstanbul wants to talk to one of his friends in other countries. It is 1 p.m. in İstanbul now. He looks at the time in each city and at his friends' notes.\n\n**Which friend can Emre call now?**",
  "C", "Kenji", [("Lucas", "Saati 11.00 okur ama 'after 3 p.m.' koşulunu denetlemez."), ("Mia", "Sabah beş ile akşam saatlerini karıştırır."), ("Priya", "15.30'u akşam altıdan sonraki bir saat sanır.")],
  "Aranacak kişinin kendi şehrindeki saat, notundaki zaman aralığına uymalıdır.", "Tokyo 7 p.m.; Kenji'nin aralığı 6–9 p.m. Ötekilerin şehrindeki saat kendi aralıklarının dışında.", "Emre şimdi yalnız Kenji'yi arayabilir.",
  uyaran="tablo", gorsel_islev="Şehir saatleri ve arkadaşların notları yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "It is 1 p.m. in İstanbul", ["Friend", "City", "Time there", "\"Please call me…\""], [["Lucas", "Berlin", "11 a.m.", "after 3 p.m."], ["Mia", "New York", "5 a.m.", "from 5 to 8 p.m."], ["Kenji", "Tokyo", "7 p.m.", "from 6 to 9 p.m."], ["Priya", "Delhi", "3.30 p.m.", "after 6 p.m."]], ilk_gen=0.16, renk="mor", H=800)),
17: X("Doğru cümle, metindeki bir bilgiyi başka sözcüklerle söyler.", "'Some people forget to talk to the people around them because they look at their phones.'", "Bazı kişiler telefonları yüzünden başkalarıyla konuşmuyor.",
  **sec("D", "Some people don't talk to others because of their phones.", [("Most people use their phones only to listen to music.", "Müzik örneğini telefonun tek kullanımı gibi genelleştirir."), ("Some people can't find their way because of their phones.", "'Find your way with maps' yararını sorun olarak okur."), ("Most people talk to their friends more with smartphones.", "Telefonun iletişimi artırdığını varsayar; dergi tersini söylüyor.")])),
18: N("KG7", "sözlük maddesi", "dört nesne resminden bilmece çözme; her sınıfta aynı",
  "Defne sees the phrase \"cut off\" in a story and finds it in a dictionary for students.\n\n**Which situation is an example of \"cut off\"?**",
  "C", "Ali and Ece were talking when the line suddenly went dead.", [
    ("Ali said goodbye to Ece because his lesson was starting.", "Görüşmenin bittiğini görür; Ali'nin kendi isteğiyle kapattığını atlar."),
    ("Ali didn't hear his phone because it was in his school bag.", "Ulaşamama durumuyla karıştırır; ortada başlamış bir görüşme yok."),
    ("Ali called Ece, but somebody else answered the phone.", "Başka bir telefon sorununu, yanlış numarayı seçer.")],
  "Sözlük tanımındaki bütün koşullar örnek durumda bulunmalıdır.", "Tanım: konuşma sürerken, kimse kapatmadan hattın kesilmesi.", "'The line suddenly went dead' bu tanıma uyar.",
  uyaran="belge", gorsel_islev="İfadenin tanımı yalnız sözlük sayfasındadır.",
  g=lambda y: K8.sayfa(y, "cut off  (phrasal verb)", "If you are cut off on the phone, the call stops while you are still speaking. Nobody ends the call.\nExample: We were cut off, so I had to call her again.", tur="mektup")),
19: X("Metnin amacı, okurdan ne beklendiğine bakılarak bulunur.", "'Turn off', 'put them in your bags' ve kuralı bozana ne olacağı yazıyor.", "Amaç, sınav sırasındaki telefon kurallarını bildirmektir.",
  **sec("A", "To tell students the phone rules for the exam", [("To tell students the time and place of the exam", "'Exam' sözcüğünü görüp sınav duyurusu sanır; saat ve yer yok."), ("To tell students how to leave the exam room", "Kuralı bozanın çıkacağı cümleyi metnin amacı yapar."), ("To tell students which bags they can bring", "'Bags' ayrıntısına takılır; çantalar telefonu koymak içindir.")])),
20: X("Notta birden çok iş ve saat vardır; her saat kendi işiyle eşlenir.", "Şimdi 16.30. 'Tom called. Call him back before 5 p.m.'; çorba hazır; anne yedide evde.", "Yarım saat içinde yapılması gereken iş Tom'u aramaktır.",
  **sec("B", "Call Tom back", [("Cook some soup", "Çorbanın buzdolabında hazır olduğunu atlar."), ("Call his mother", "'I'll be home at 7' cümlesinden arama isteği çıkarır."), ("Go to Tom's house", "'Call him' ifadesini yanına uğramak diye anlar.")]),
  kok="When Kerem comes home from school at 4.30 p.m., he finds a note from his mother on the kitchen table.\n\n**What should Kerem do in the next thirty minutes?**"),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Explain why Kerem didn't answer Ali's call. Write TWO pieces of information.", "He was at the cinema, and his phone was on silent.", 3, (2, "İki bilgiden yalnız birini yazan cevap 2 puan alır.")),
  ("Write what Ali wants Kerem to do.", "He wants Kerem to bring his football to school tomorrow.", 2, (1, "Topu yazıp nereye ya da ne zaman getirileceğini yazmayan cevap 1 puan alır.")),
  ("Write ONE more place where people should put their phones on silent. Give a reason.", "In a library, because people are reading and need silence.", 3, (1, "Uygun bir yer yazıp neden belirtmeyen cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG3", parts=[
  ("Write TWO things that people used in a phone box to pay for a call.", "Coins and a phone card.", 2, (1, "İki şeyden yalnız birini yazan cevap 1 puan alır.")),
  ("Explain why there are not many phone boxes today.", "Because almost everyone has a mobile phone.", 2, (1, "\"They are old\" yazıp cep telefonuyla bağ kurmayan cevap 1 puan alır.")),
  ("Suggest ONE new use for an old phone box in your town. Explain your idea in one sentence.", "We can use it as a phone charging point because people often need to charge their phones. (Metindeki kütüphane dışında her gerekçeli öneri kabul edilir.)", 3, (1, "Öneri yazıp gerekçe vermeyen cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG4", parts=[
  ("Write which bar is WRONG and its correct value.", "The '2 hours' bar is wrong. It should be 8.", 3, (1, "Yanlış sütunu bulup doğru değeri yazmayan cevap 1 puan alır.")),
  ("Calculate how many students there are in the class.", "10 + 8 + 5 + 2 = 25 students.", 2, (1, "Toplama işlemini kurup sonucu yanlış bulan ya da grafikteki 6 ile 23 bulan cevap 1 puan alır.")),
  ("Ali says, \"Most students in 8/A use their phones for more than two hours.\" Decide if he is right. Use numbers in your answer.", "He isn't right. Only 7 students (5 + 2) use their phones for more than two hours; 18 students use them for one or two hours.", 3, (1, "\"He isn't right\" yazıp sayı kullanmayan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG15", parts=[
  ("Write TWO rules from the notice in your own words. Use 'must' or 'can't'.", "You must turn off your phone in lessons. / You can't take photos in class.", 4, (2, "İki kuraldan yalnız birini doğru yazan ya da duyuruyu aynen kopyalayan cevap 2 puan alır.")),
  ("At break, Can uses his phone in the corridor. Decide if he follows the rules. Explain your answer.", "He doesn't follow the rules. Students can use their phones in the garden at break, not in the corridor.", 3, (1, "\"No\" yazıp bahçe koşulunu belirtmeyen cevap 1 puan alır.")),
  ("Write what happens to Can's phone.", "The teacher keeps it until the end of the day.", 2, (1, "\"The teacher takes it\" yazıp ne zamana kadar olduğunu yazmayan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", parts=[
  ("Write who called and why.", "Ms. Tan from the library called because Zeynep's book is ready.", 3, (2, "Arayanı ya da nedeni eksik bırakan cevap 2 puan alır.")),
  ("Write a short text message from Zeynep to Ms. Tan. Thank her and say when you will come.", "Hello Ms. Tan. Thank you for your message. I'll come to the library on Friday after school. Zeynep", 4, (2, "Teşekkür ile geliş zamanından yalnız birini yazan cevap 2 puan alır."))]),
}

# İngilizce 8 · E8.5.SP1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Eksik yanıt, Can'ın son sözüyle uyumlu olmalıdır.", "'Oh, good luck with your exam!'", "Sınavını bahane göstererek reddeden yanıt D'dir.",
  **sec("D", "Sorry, I can't. I have an exam tomorrow.", [("Sorry, I can't. My computer is broken.", "Doğru biçimde reddeder ama 'exam' sözünü açıklamaz."), ("Sure! My exam was very easy yesterday.", "'Exam' sözcüğünü bulur, sınavın geçmişte kaldığını söyler."), ("Sure! I can play after my homework.", "Teklifi kabul eder; Can'ın sınav dileğiyle uyuşmaz.")])),
2: X("Yanıt, Defne'nin durumuna (boş ve film seviyor) uymalıdır.", "'Defne is free on Sunday, and she loves films.'", "Teklifi kabul eden yanıt B'dir.",
  **sec("B", "Sure, I'd love to! What time?", [("I'd love to, but I'm busy then.", "'I'd love to' ifadesini görüp cümlenin sonundaki reddi atlar."), ("Thanks, but I don't like films.", "Defne'nin film sevdiği bilgisini atlar."), ("Sure, I went there on Sunday.", "Kabul sözcüğüyle başlar ama geçmiş bir olay anlatır.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a boy aged 13 with wavy dark hair and a mustard jacket stands on a street in front of a small cinema building without any readable signs and speaks on his phone. Right panel: a girl aged 13 with shoulder-length brown hair and a striped jumper waters plants on a balcony and holds a phone to her ear, smiling. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
3: X("Bahane, bir şeyi neden yapamadığını açıklayan cümledir.", "'I can't come because I have to look after my little sister.'", "Nedeniyle birlikte gelemeyeceğini bildiren cümle C'dir.",
  **sec("C", "I can't come because I have to look after my little sister.", [("I can come, but I have to be at home before eight o'clock.", "'But' ve 'have to' görüp ret sanır; konuşan geliyor."), ("I'm coming because my little sister wants to meet you.", "'Because' ile gelen her cümleyi bahane sanır."), ("I can't wait for the party! My sister is coming, too.", "'Can't' sözcüğüne takılır; 'can't wait' heyecan bildirir.")])),
4: X("Emre'nin sözünün amacı, hemen kalkmamasının nedenini vermesinden anlaşılır.", "'Just a minute, Mum! I'm sending my homework to my teacher.'", "Bilgisayar başında biraz daha kalmak için bahane söylüyor.",
  **sec("A", "He is making an excuse to stay at the computer a little longer.", [("He is refusing dinner because he isn't hungry at the moment.", "Ertelemeyi ret sanır; aç olmadığını söylemiyor."), ("He is offering to help his mother in the kitchen in a minute.", "'Just a minute' ifadesini yardım sözü sanır."), ("He is asking his mother to help him with his homework.", "'Homework' sözcüğünü görüp yardım istediğini düşünür.")]),
  istem="A family living room in the evening: a mother aged about 40 with short dark hair and an apron stands at the kitchen door on the left holding a serving spoon; a boy aged 13 with straight black hair and a maroon sweatshirt sits at a small desk on the right in front of a laptop turned away from the viewer, raising one finger towards her. A set dinner table with a steaming pot in the middle background. Leave the upper third of the picture plain and empty for two speech bubbles. No writing anywhere."),
5: X("Yanıt, grafikteki boş saatlere uymalıdır.", "Pazartesi 0, çarşamba 1, cuma 3, cumartesi 5 boş saat.", "Pazartesiyi reddedip cumartesiyi öneren yanıt B'dir.",
  **sec("B", "Sorry, I'm busy on Monday, but I'm free on Saturday.", [("Sure, I'm free on Monday, but I'm busy on Saturday.", "Grafikteki saatleri meşgul saatler sanır."), ("Sorry, I'm busy on Monday and on Saturday this week.", "Pazartesiyi doğru okur, cumartesinin 5 boş saatini görmez."), ("Sorry, I'm busy on Monday, but I'm free all Wednesday.", "Pazartesiyi doğru okur; çarşamba yalnız bir saat boştur.")])),
6: X("Kibar ret, 'sorry' ya da 'I'd love to, but' gibi yumuşatıcı ifadeler içerir.", "I ve III kibar ret; II kaba ret; IV kabul.", "Kibar ret kalıpları I ve III'tür.",
  dict(A="I'i bulur, 'No way!' ifadesinin kaba olduğunu bilmez.", B="Kaba bir ret ile bir kabul ifadesini birlikte seçer.", C="III'ü bulur, 'That sounds great!' ifadesinin kabul olduğunu atlar.")),
7: X("Eksik yanıt, Kerem'in 'OK, maybe next time' sözüne götürmelidir.", "'Shall I help you with your project?' … 'OK, maybe next time.'", "Yardımı kibarca reddeden yanıt A'dır.",
  **sec("A", "Thanks, but I can do it myself.", [("Yes, please! Come after school.", "Yardımı kabul eder; 'maybe next time' sözüyle uyuşmaz."), ("Sorry, I can't help you today.", "Yardım teklif edenin Kerem olduğunu karıştırır."), ("Thanks! It was a great project.", "Teşekkür eder ama teklifi kabul ya da reddetmez.")])),
8: X("İyi bir ret yanıtı teşekkür, neden ve iyi dilek içerir; bilgiyle de çelişmez.", "Parti cumartesi 19.00; Elif o hafta sonu İzmir'de büyükannesinde.", "Bu öğeleri taşıyan yanıt C'dir.",
  **sec("C", "Thank you for inviting me, but I'm visiting my grandma that weekend. Have fun!", [("Thank you for inviting me. I'm visiting my grandma, so I'll be there at seven.", "Ziyareti yazar ama partiye geleceğini söyleyip kendiyle çelişir."), ("I can't come to your party. I'm visiting my grandma, and it's more important.", "Nedeni doğrudur ama teşekkür etmez, kırıcı bir karşılaştırma yapar."), ("Thank you for inviting me, but my grandma can't come to your party. Have fun!", "Kendi durumunu değil büyükannesinin gelemeyeceğini yazar.")])),
9: X("'Count me in' ifadesi 'ben de varım' anlamında kabul bildirir.", "'That's a great idea. Count me in!'", "Teklifi kabul eden cümle D'dir.",
  **sec("D", "That's a great idea. Count me in!", [("That's a great idea, but I can't.", "Övgüyü görür, 'but I can't' ile gelen reddi atlar."), ("Sounds great! Maybe another time.", "'Sounds great' ifadesine takılır; ikinci cümle reddediyor."), ("I'd love to, but I'm away then.", "'I'd love to' kalıbını tek başına kabul sanır.")])),
10: X("Yapılan iş, 'No, thanks' ve ardından gelen nedenden anlaşılır.", "'No, thanks. I've just had dinner. I'm full.'", "Elif aç olmadığı için teklifi reddediyor.",
  **sec("B", "She refuses the offer because she isn't hungry.", [("She accepts the offer because she likes pizza.", "'Thanks' sözcüğünü kabul işareti sanır."), ("She refuses the offer because she doesn't like pizza.", "Reddi bulur; nedeni pizzayı sevmemek değil tok olmaktır."), ("She accepts the offer but asks for a small pizza.", "'I'm full' ifadesini az yemek istemek diye anlar.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a boy aged 13 with short brown hair and a teal T-shirt sits on kitchen stairs with an open plain pizza menu card without text on his knees and speaks on his phone. Right panel: a girl aged 13 with a blonde-brown bun and a grey cardigan sits at a table with an empty soup bowl and an empty plate, one hand on her stomach, holding a phone and smiling. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
11: X("Kaba yanıt, kişiyi ya da teklifini küçümser.", "'Chess is boring. Leave me alone!'", "Yusuf'u kıran yanıt A'dır.",
  **sec("A", "Chess is boring. Leave me alone!", [("Thanks, but I'm not good at chess.", "'Not good' ifadesini kabalık sanır; kendisinden söz ediyor."), ("I'm afraid I'm too busy this term.", "Her reddi kaba sayar; 'I'm afraid' kibar bir girişdir."), ("I'd love to, but I can't play it.", "Olumsuz cümleyi kaba sanır; teşekkür tonu vardır.")])),
12: N("KG5", "tamirci bekleme", "üç kişilik tik/çarpı tablosu ünitede tekrar ediyor",
  "Defne phones Elif. Elif looks at the note on the fridge before she answers.\nDefne: Can you come to the park on Saturday at four o'clock?\n\n**What does Elif answer, according to the note?**",
  "C", "Sorry, I can't. I have to wait for the repairman at home.", [("Sorry, I can't. I have a swimming lesson at that time.", "Yüzme dersinin saatine (11.00) bakmaz."), ("Sorry, I can't. I'm having dinner at my aunt's then.", "Dörtten sonraki ilk plan sanır; akşam yemeği 19.00'da."), ("Sure, I'd love to. I'm free after my swimming lesson.", "Yüzmeden sonraki satırı okumadan boş olduğunu sanır.")],
  "Teklif edilen saatte notta hangi işin olduğu bulunur.", "3.30 p.m. – 5 p.m.: evde tamirciyi bekleyecek; saat dört bu aralıkta.", "Elif bu nedenle parka gelemez.",
  uyaran="belge", gorsel_islev="Elif'in cumartesi planı yalnız buzdolabındaki nottadır.",
  g=lambda y: K8.sayfa(y, "Elif's Saturday", "9 a.m.  market with Mum\n11 a.m.  swimming lesson\n3.30 – 5 p.m.  wait for the repairman (washing machine!)\n7 p.m.  dinner at Aunt Sema's", tur="not")),
13: N("KG4", "çelişen bahane", "karışık satır sıralama ünitede dört kez vardı",
  "On Saturday at 5 p.m., Defne asks Ece to help her with the decorations for the school party. Ece says, \"Sorry, I can't. I'm ill in bed today.\" In the evening, Defne sees this post.\n\n**Why does Defne think that Ece's excuse wasn't true?**",
  "B", "Because Ece was skating that afternoon.", [("Because Ece was ill the day before.", "Hastalığı düne taşır; gönderide hastalıktan söz edilmiyor."), ("Because Ece didn't write any comments.", "Yorumlardaki kişilere bakar, gönderinin kendisini değerlendirmez."), ("Because Ece went to the school party.", "Partiyi ve buz pistini aynı etkinlik sanır.")],
  "Bahane, söylenen durumla çelişen bir bilgi bulunursa inandırıcı olmaz.", "Bahane: 'ill in bed today'; gönderi: bugün 4–6 arası buz pistinde.", "Ece o saatte buz pateni yapıyordu.",
  uyaran="belge", gorsel_islev="Ece'nin o gün ne yaptığı yalnız gönderidedir.",
  g=lambda y: K8.sosyal(y, "Ece", "ece", "What a day! We were at the ice rink from 4 to 6 p.m. I only fell twice!", yorumlar=[("Naz", "You were great on the ice!"), ("Mert", "Let's go again next Saturday.")], zaman="Saturday, 7.30 p.m.")),
14: X("Can satrancı seviyor ve katılmak istiyor; yanıt bunu göstermelidir.", "'Would you like to join our online chess club? We play every Friday at 6 p.m.'", "Kabul edip nasıl kaydolacağını soran yanıt D'dir.",
  **sec("D", "Yes, I'd like to join. How can I sign up?", [("Yes, I like chess. Do you play it, too?", "Satrancı sevdiğini söyler ama davete karşılık vermez."), ("Thanks, but I play football on Fridays.", "Katılmak istediği bilgisiyle çelişen bir ret yazar."), ("I'd like to join. Which day do you meet?", "Kabul eder ama mesajda yazan günü yeniden sorar.")])),
15: X("Grafik yorumunda 'most' en büyük dilim için kullanılır.", "Bahane %60, 'No, thanks.' %30, yanıt vermemek %10.", "Öğrencilerin çoğu bahane söylüyor.",
  **sec("C", "Most students make an excuse.", [("Most students say 'No, thanks.'", "İkinci büyük dilimi çoğunluk sanır."), ("Half of the students don't answer.", "En küçük dilimi (%10) yarım diye okur."), ("Few students make an excuse.", "'Few' ile 'most' sözcüklerini karıştırır.")])),
16: N("KG2", "üstü kapalı ret", "top–gitar–kitap–diş resimleri; yanıt metinde söyleniyordu",
  "Ece invites Yusuf to her house:\nEce: Do you want to come to my house on Sunday?\nYusuf: Oh, thanks, Ece. But we play the final on Sunday, and I'm the only goalkeeper in the team.\n\n**What does Yusuf mean?**",
  "A", "He can't come because he has a match.", [("He can come after he watches a match.", "'Final' sözcüğünü bulur, Yusuf'un oynadığını atlar."), ("He wants Ece to play in his team.", "'The only goalkeeper' ifadesini oyuncu aramak diye anlar."), ("He can't come because he is hurt.", "Reddi sezer, kaleciliği bir sakatlıkla ilişkilendirir.")],
  "Kişi 'no' demeden de reddedebilir; verdiği nedenin sonucu düşünülür.", "Pazar günü final var; takımda başka kaleci yok.", "Yusuf maç yüzünden gelemeyeceğini söylüyor."),
17: X("İyi yanıt, geç yatamamasının nedenini kibarca söyler.", "Yarın okul gezisi için erken kalkacak; Ali gece yarısına kadar oyun öneriyor.", "Bu nedeni veren ret B'dir.",
  **sec("B", "Sorry, I can't stay up late. I have to get up early for the school trip.", [("Sorry, I can't stay up late. I got up very early for the school trip today.", "Geziyi geçmiş sanır; gezi yarındır."), ("OK, I can stay up late. I don't have to get up early for the school trip.", "'Have to' ile 'don't have to' ifadelerini karıştırır."), ("Sorry, I can't go on the school trip. I have to play video games tonight.", "Reddedilmesi gereken teklif ile geziyi yer değiştirir.")])),
18: X("Teşekkür ve övgü, burada teklifin kabul edildiğini gösterir.", "'Shall I drive you to school?' – 'That's very kind of you, Grandpa! Thank you.'", "Emre dedesinin teklifini kabul ediyor.",
  **sec("C", "He accepts his grandfather's offer.", [("He refuses his grandfather's offer.", "'Thank you' sözcüğünü 'No, thank you' gibi anlar."), ("He makes an offer to his grandfather.", "Teklif eden kişi ile yanıtlayanı karıştırır."), ("He makes an excuse to stay at home.", "Yağmuru okula gitmeme bahanesi sanır.")])),
19: X("Bahanede sonuçtan sonra gelen neden 'because' ile bağlanır.", "Sonuç: can't come; neden: a bad cold.", "Doğru cümle D'dir.",
  dict(A="'So' ile neden yerine sonuç bağlandığını bilmez.", B="Bağlacı doğru seçer, 'can' ile cümleyi anlamsız kılar.", C="'But' ile zıtlık kurar; oysa iki bölüm neden-sonuçtur.")),
20: N("KG9", "besin alerjisi", "1, 7 ve 20 aynı üç satırlı sohbet kalıbıydı",
  "Zeynep is allergic to milk. She is in a café with her aunt, and the waiter asks her:\nWaiter: Would you like some of our rice pudding?\n\n**What should Zeynep say, according to the menu?**",
  "A", "No, thank you. I can't have milk.", [("No, thank you. I can't have nuts.", "Reddi bulur, alerjiyi başka tatlıdaki malzemeyle karıştırır."), ("Yes, please. It's only fruit and sugar.", "Meyve salatasının satırını okur."), ("Yes, please. There's no milk in it.", "Sütlacın içindekilere bakmadan kabul eder.")],
  "Teklife verilecek yanıt, menüdeki malzeme ile alerji karşılaştırılarak bulunur.", "Rice pudding: rice, milk, sugar; Zeynep'in süte alerjisi var.", "Zeynep nedenini söyleyerek kibarca reddetmelidir.",
  uyaran="belge", gorsel_islev="Tatlıların içindekiler yalnız menüdedir.",
  g=lambda y: K8.tablo(y, "DESSERTS", ["", "What's in it?"], [["Rice pudding", "rice, milk, sugar"], ["Walnut cookies", "flour, walnuts, oil"], ["Fruit salad", "fruit, sugar"]], ilk_gen=0.4, renk="kirmizi", H=680)),
}
O = {
1: dict(karar="onar", kurgu="KG9", parts=[
  ("Write a polite reply that refuses the invitation with an excuse.", "Thank you for the invitation, but I can't come. I have a piano concert that day.", 3, (1, "Yalnız \"I can't come\" yazıp teşekkür ve bahane eklemeyen cevap 1 puan alır.")),
  ("Suggest another day and an activity to do with Kerem.", "Shall we go to the cinema next Sunday?", 2, (1, "Yalnız günü ya da yalnız etkinliği yazan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a reply for each offer.", "1. Yes, please! I love cake. / 2. No, thanks. It isn't heavy. / 3. Sorry, I can't. I get scared easily.", 3, (1, "Yalnız bir teklife uygun yanıt yazan cevap 1 puan alır; iki yanıt 2 puandır.")),
  ("Someone answers offer 2 with only \"No.\" Explain why this isn't polite, and write a better answer.", "It is too short and has no \"thank you\". A better answer: No, thanks. I can carry it.", 3, (1, "Daha kibar bir yanıt yazıp sorunun ne olduğunu açıklamayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG5", parts=[
  ("Elif: \"Can you come to the cinema on Tuesday?\" Write Can's answer. Use the information in the graph.", "Sorry, I can't. I'm busy for six hours on Tuesday.", 3, (1, "Reddedip grafikten neden vermeyen cevap 1 puan alır.")),
  ("Choose the best day for Can and write his suggestion to Elif. Explain the choice.", "How about Thursday? I'm not busy at all that day.", 3, (1, "Günü doğru yazıp öneri cümlesi ya da neden eklemeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG6", parts=[
  ("Yusuf refuses the first offer with an excuse. Write his first line.", "Sorry, I can't. I have to help my dad in the shop.", 2, (1, "Reddedip bahane yazmayan cevap 1 puan alır.")),
  ("Yusuf accepts the second offer. Write his second line. Ask a question about the plan, too.", "Sounds great! Where shall we meet?", 3, (1, "Kabul edip plan hakkında soru sormayan cevap 1 puan alır.")),
  ("Write TWO phrases that Defne uses to make an offer.", "Do you want to…? / What about…?", 2, (1, "Yalnız bir kalıp yazan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a short conversation (FOUR lines). Ali makes an excuse first, and then he accepts.", "Mum: Ali, can you help me in the kitchen? / Ali: Just a minute, Mum. I'm finishing my homework. / Mum: OK, but dinner is almost ready. / Ali: All right, I'm coming!", 4, (2, "Bahaneyi yazıp konuşmayı kabulle bitirmeyen cevap 2 puan alır.")),
  ("Ali says, \"I can't. I'm playing a game.\" Explain why his mother doesn't like this excuse, and write a better one.", "A game isn't important. Better: I'm on a video call with my teacher.", 3, (1, "Yalnız yeni bir bahane yazıp ilkinin sorununu açıklamayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
import kart8 as _k8
def _portre(ad, cx, cy, d, zemin=None):   # kart8.avatar çocukların başını gözden kesiyordu
    if ad is None or ad.startswith("ikon:"): return _eski(ad, cx, cy, d, zemin)
    F_ = F; c = f"por_{ad}_{int(cx)}_{int(cy)}"
    return (F_.circle(cx, cy, d / 2, zemin or F_.P["acik_sari"], sw=2.5) + f'<clipPath id="{c}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{d / 2 - 2:.1f}"/></clipPath><g clip-path="url(#{c})">'
            + F_.K.kisi(ad, "on_duz", cx, cy + d * 1.62, d * 2.02) + "</g>" + F_.circle(cx, cy, d / 2, "none", sw=2.5))
_eski = getattr(_k8.avatar, "asil", _k8.avatar); _portre.asil = _eski; _k8.avatar = _portre
T[14].update(uyaran="belge", gorsel_islev="Davetin günü ve saati yalnız ekrandaki iletidedir.",
  g=lambda y: K8.ekran(y, "New message", ["Hi Can!", "Would you like to join our online chess club?", "We play every Friday at 6 p.m."], tur="tv", H=680, ikon_ad="satranc"))

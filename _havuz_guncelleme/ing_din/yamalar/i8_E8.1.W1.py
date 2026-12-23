# İngilizce 8 · E8.1.W1 · partiye katılamama: özür ve gerekçe mektubu
BT = [1, 5, 13]
BO = []
T = {
2: dict(karar="onar", istem="Four equal panels in a 2 by 2 grid with thin borders. Top left: a 13-year-old boy with his mother, father and suitcases at an airport window, a plane outside. Top right: a 13-year-old girl sits next to a hospital bed and holds her grandmother's hand. Bottom left: a girl studies at a desk at night with four thick books and a lamp. Bottom right: a boy in a football kit stands in line with his team on a pitch, a trophy on a small table. Leave an empty white strip under each panel. No wedding, no bride, no party objects.",
  **sec("C", "My cousin is getting married on that day, so I'm going to the wedding.", [
    ("I'm flying to another city with my family at the weekend.", "I. resimdeki aile ile uçağı tatil dışı bir sahne sanır."),
    ("My grandma is ill, so I'm visiting her in hospital.", "II. resimde yatan kişinin büyükanne olduğunu görmez."),
    ("I have an important exam on Monday, so I must study.", "III. resimdeki kitapları sınav hazırlığıyla eşleyemez.")])),
4: dict(karar="onar", **sec("D", "Can is writing from Ankara to Elif.", [
    ("Elif is writing from İzmir to Can.", "'From' ve 'To' sözcüklerini ters okur, alıcıyı gönderen sanır."),
    ("Can lives on Lale Street in Ankara.", "Alıcının sokağını gönderenin adresi sanır; Can Gül Sokak'ta oturuyor."),
    ("The letter is going to Gül Street.", "Mektubun çıktığı adresi varacağı adres sanır.")])),
6: dict(karar="onar", celdiriciler={"A": "Kuzeninin düğününü yazmasının bir gerekçe olduğunu görmez.", "B": "'I hope you enjoy the party' sözünü başka gün önerisi sanır, teşekkürü atlar.", "D": "Mektuplarda başka gün önerisi hep bulunur diye düşünür; e-postada yok."}),
7: dict(karar="onar", celdiriciler={"A": "Salı satırındaki gitar dersini cumartesiye taşır.", "C": "Pazar günkü maçı parti günündeki plan sanır.", "D": "Sabahki uçuştan sonra Trabzon'da olacağını düşünmez, öğleden sonrayı boş sayar."}),
9: dict(karar="onar", celdiriciler={"B": "'I'm so sorry' sözünü özür saymaz, mesajda özür yok sanır.", "C": "Ateş ve doktor bilgisinin gerekçe olduğunu fark etmez.", "D": "'At school on Monday' ifadesini hediye zamanı olarak okumaz."}),
11: dict(karar="onar", **sec("D", "Letter B gives a reason, but letter A doesn't.", [
    ("Both letters give a reason for not coming.", "B mektubundaki taşınma gerekçesini iki mektupta da var sanır."),
    ("Letter A has a good wish, but letter B doesn't.", "'I hope you have a great party' cümlesinin B'de olduğunu görmez."),
    ("Letter A accepts the invitation of Ece.", "'Thanks for the invitation' sözünü kabul sanır; ardından ret geliyor.")])),
14: dict(karar="onar", celdiriciler={"A": "İşaretli kutuları eksik sanır; selam ve imza yazılmış.", "B": "Gerekçenin ve imzanın yanındaki işaretleri görmez.", "C": "Listenin ilk satırına bakıp ötekileri incelemez; selam zaten işaretli."},
  ilke="Listede işaretlenen bölümler yazılmış, boş kalan bölümler eksiktir.", veri="İşaretli: selam, gerekçe, imza. Boş: özür, iyi dilek ya da hediye.", sonuc="Emre mektuba bir özür ve bir iyi dilek eklemelidir."),
16: dict(karar="onar", celdiriciler={"B": "Gerekçeyi özür cümlesinden önceye koyar; neyin gerekçesi olduğu belli olmaz.", "C": "Mektuba selamlama yerine özürle başlar.", "D": "İyi dileği gerekçeden önceye alıp özür ile gerekçeyi ayırır."}),
19: dict(karar="onar", zorluk="orta", **sec("C", "Dear Ali, thanks for the invitation. I'm sorry I can't come. I have a tournament that day. Have a great time! Kerem", [
    ("Dear Ali, thanks for the invitation. I can't come to your party. I have a tournament that day. See you at school! Kerem", "Teşekkür ve gerekçeyi yeterli sayar, özrün ve iyi dileğin eksik olduğunu görmez."),
    ("Dear Ali, thanks for the invitation. I'd love to come. My tournament finishes early that day. See you there! Kerem", "Kibar dile bakar, mektubun daveti kabul ettiğini fark etmez."),
    ("Dear Ali, I'm sorry I can't come. Birthday parties are not my favourite thing, you know. Have a great time! Kerem", "Özür ve dileği bulur, gerekçenin gerçek olmadığını ve kırıcı olduğunu atlar.")]),
  ilke="Eksiksiz bir özür mektubu teşekkür, özür, gerçek gerekçe ve iyi dilek taşır.", veri="Gerekçe basketbol turnuvasıdır; C'de dört öğe de var.", sonuc="En uygun mektup C'dir."),
20: dict(karar="onar", **sec("B", "I'm really sorry, and I hope you have fun!", [
    ("You know, I don't really like football anyway.", "Dürüst olmayı kibarlık sanır; cümle davet edeni kırar."),
    ("Can you change the day of the party for me?", "Rica kalıbını kibar bulur, isteğin mektubu daha kibar yapmadığını görmez."),
    ("Next time, tell me about your party earlier.", "Öneri verdiğini sanır; cümle suçu davet edene atar.")]),
  ilke="Kibar bir ret mektubunda özür ve iyi dilek bulunur.", veri="Ali'nin mektubunda selam, ret ve gerekçe var; özür ve iyi dilek yok.", sonuc="İki eksiği birden tamamlayan cümle B'dir."),
3: dict(karar="yenile", kurgu="KG15", baglam_alani="öğretmenin emeklilik yemeği", neden="8, 15 ve 17 ile aynı doğum günü ve uygunsuz cümle işi",
  kok="Mr. Kaya is retiring, and he has invited his old students to a dinner. Selin is writing a letter to him, but the first sentence is missing.\n\n**Which sentence completes Selin's letter?**",
  **sec("A", "I'm very sorry, but I can't attend because I have a high fever.", [
    ("I'm very sorry, but I can't attend because my train is on Friday.", "Özür ve gerekçe arar, sonraki 'doctor' cümlesiyle bağını kurmaz."),
    ("Thank you for the invitation. I will be there, but a little late.", "Teşekkürü görür, evden çıkamayan birinin gelemeyeceğini atlar."),
    ("Hey, what's up? No dinner for me tonight because I feel terrible.", "Gerekçe uygundur ama öğretmene yazılan mektupta sokak dili kullanır.")]),
  ilke="Eksik cümle hem sonraki cümleyle anlamca bağlanmalı hem alıcıya uygun dilde olmalıdır.",
  veri="Sonraki cümle: doktor cumaya kadar dışarı çıkmamasını söylüyor → hastalık. Alıcı öğretmen → resmî dil.", sonuc="Hastalık gerekçesini saygılı dille veren cümle A'dır.",
  uyaran="belge", gorsel_islev="Gerekçeyi belirleyen sonraki cümle yalnız mektuptadır.",
  g=lambda y: K8.sayfa(y, "Dear Mr. Kaya,", "______________________________________________ The doctor says that I mustn't go out before Friday. I will never forget your music lessons. I hope you enjoy your evening with your old students.", tur="mektup", imza="Best wishes, Selin Acar")),
8: dict(karar="yenile", kurgu="KG8", baglam_alani="kostüm partisi, saat çakışması", neden="'sorry' sözcüğünü bulmak yetiyordu; resim süstü",
  kok="Four friends got this invitation from Zeynep, and none of them is going to the party. Each friend gave Zeynep a reason. But Zeynep thinks, \"Only one of these reasons is a real problem for the time of my party.\"\n\n**Which reason is Zeynep thinking about?**",
  **sec("D", "I'm taking the six o'clock train to Sivas on that day.", [
    ("I have a piano lesson on that day before lunch.", "Günün aynı olmasına bakar, dersin partiden saatler önce bittiğini atlar."),
    ("I'm visiting my aunt on Sunday evening with my mum.", "Akşam saatini görür, günün pazar olduğunu kaçırır."),
    ("My swimming course finishes at four o'clock that day.", "Kursun partiden bir saat önce bittiğini hesaplamaz.")]),
  ilke="Bir gerekçenin geçerli olması için plan ile partinin günü ve saati çakışmalıdır.",
  veri="Parti cumartesi 17.00–20.00. Piyano sabah, teyze pazar, kurs 16.00'da bitiyor, tren cumartesi 18.00.", sonuc="Partiyle çakışan tek plan altı trenidir.",
  uyaran="belge", gorsel_islev="Partinin günü ve saati yalnız davetiyededir.",
  g=lambda y: K8.davetiye(y, "COSTUME PARTY", ["Saturday, 5–8 p.m.", "at Zeynep's house", "Come as your favourite film star!"], ikon_ad="balonlar", renk="mor", H=760)),
10: dict(karar="yenile", kurgu="KG2", baglam_alani="partiden sonra yazılan mektup", neden="13 ile aynı aile tatili gerekçesi",
  kok="Ece's farewell party was on Friday, 8 May. Mert wasn't there, and he wrote her this letter later. The first sentence is missing.\n\n**Which sentence completes Mert's letter?**",
  **sec("C", "I'm sorry I couldn't come to your party. I was ill in bed.", [
    ("I'm sorry I can't come to your party. I will be ill in bed.", "Mektubun partiden sonra yazıldığını gösteren tarihi atlar."),
    ("I'm sorry I won't come to your party. I have to stay in bed.", "Partiyi hâlâ gelecek bir olay sanır; oysa üç gün geçmiştir."),
    ("I'm sorry you couldn't come to my party. You were ill in bed.", "Zamanı doğru seçer, davet eden ile gelemeyen kişiyi karıştırır.")]),
  ilke="Özür cümlesinin zamanı, mektubun yazıldığı tarihle parti tarihi karşılaştırılarak seçilir.",
  veri="Parti 8 Mayıs, mektup 11 Mayıs; Naz partiyi anlatmış. Olay geçmişte kaldı.", sonuc="'Couldn't come' ve 'was ill' geçmişteki durumu doğru anlatır.",
  uyaran="belge", gorsel_islev="Mektubun tarihi yalnız görseldedir.",
  g=lambda y: K8.sayfa(y, "Dear Ece,", "______________________________________________ Naz told me about the music and the games. Can I see the photos? I hope you will be happy in your new city, and I'll miss you a lot.", tarih="Monday, 11 May", tur="mektup", imza="Love, Mert")),
12: dict(karar="yenile", kurgu="KG6", baglam_alani="buz pateni partisi, yanıttan davete", neden="'hospital' sözcüğünden resmi seçmek tek adımdı", secenek_sutun=None,
  kok="Yusuf got an invitation from Zeynep, and he answered her with this letter.\n\n**Which invitation did Yusuf get?**",
  **sec("B", "Ice-skating party – Sunday, 11 a.m.", [
    ("Ice-skating party – Sunday, 4 p.m.", "Günü ve etkinliği bulur; öğleden sonra dönmüş olacağı için gelebileceğini görmez."),
    ("Swimming party – Sunday, 11 a.m.", "Gün ve saati bulur, 'the ice is good' ipucunu kaçırır."),
    ("Ice-skating party – Saturday, 11 a.m.", "Etkinliği ve saati bulur, mektuptaki pazar gününe bakmaz.")]),
  ilke="Yanıt mektubundaki gün, saat ve etkinlik ipuçları birleştirilerek davet bulunur.",
  veri="'on Sunday', 'can't be back before noon', 'I hope the ice is good'.", sonuc="Pazar öğleden önceki buz pateni partisi: B.",
  uyaran="belge", gorsel_islev="Davete götüren ipuçları yalnız mektuptadır.",
  g=lambda y: F.belge(y, "Dear Zeynep,", "Thank you for inviting me to your party. I'm really sorry, but I can't come on Sunday. We have a family breakfast in the village that day, and we can't be back before noon. I hope the ice is good and nobody falls!\nLove, Yusuf", boy=38, renk="#6BAA5A")),
15: dict(karar="yenile", kurgu="KG13", baglam_alani="çiçekçi kartı, sözcük sınırı", neden="3 ve 8 ile aynı doğum günü özrü",
  kok="Can can't go to Naz's party, so he sends her flowers with a small card. The flower shop has a rule for the cards, and Can also wants to write an apology, a reason and a good wish.\n\n**Which text should Can write on the card?**",
  **sec("C", "Sorry, I can't come. I have a match. Enjoy your party!", [
    ("Sorry, I can't come to your party. Enjoy it with everyone!", "Özür ve iyi dileği bulur, gerekçenin yazılmadığını görmez."),
    ("I can't come because I have a match. Enjoy your party!", "Gerekçe ve dileği bulur, özür sözcüğünün olmadığını atlar."),
    ("I'm sorry I can't come to your party because I have a match on Sunday. Enjoy it!", "Üç öğeyi de bulur ama 12 sözcük sınırını aşar.")]),
  ilke="Metin iki koşula uymalıdır: en çok 12 sözcük; özür, gerekçe ve iyi dilek birlikte.",
  veri="C 11 sözcüktür ve üç öğeyi taşır. D 17 sözcüktür.", sonuc="Koşulların hepsini sağlayan metin C'dir.",
  uyaran="belge", gorsel_islev="Sözcük sınırı yalnız çiçekçinin levhasındadır.",
  g=lambda y: K8.afis(y, "ROSE FLOWER SHOP", [("mektup", "We put a free card in your flowers."), ("kalem", "Write 12 words or less, please."), (None, "You don't have to write names on the card.")], renk="turuncu", H=680)),
17: dict(karar="yenile", kurgu="KG4", baglam_alani="bahçe partisi, yanlış anlam veren cümle", neden="bariz kaba cümleyi bulmak düşünme istemiyordu", zorluk="orta",
  kok="Kerem can't go to his neighbour's garden party, and he writes this letter. His sister reads it and says, \"One of your sentences gives the opposite message. Mrs. Şahin will wait for you!\"\n\n**Which sentence should Kerem change?**",
  **sec("B", "sentence 2", [
    ("sentence 1", "Davete teşekkür etmeyi kabul sanır; teşekkür ret mektubunda da bulunur."),
    ("sentence 3", "Mezuniyetin aynı gün olması gerekçedir; ters bir anlam taşımaz."),
    ("sentence 4", "İyi dileği katılacağım anlamında yorumlar.")]),
  ilke="'I can't come' ret bildirir; 'I can't wait to come' ise çok istemek demektir.",
  veri="2. cümle: 'I can't wait to come to your party.' = gelmek için sabırsızlanıyorum.", sonuc="Yanlış anlam veren cümle 2. cümledir; 'I can't come to your party.' olmalıdır.",
  uyaran="belge", gorsel_islev="Hatalı cümle yalnız mektupta görülür.",
  g=lambda y: K8.sayfa(y, "Dear Mrs. Şahin,", "(1) Thank you for inviting me to your garden party. (2) I'm sorry, but I can't wait to come to your party. (3) My brother's graduation is on the same day. (4) I hope you and your guests have a lovely afternoon.", tur="mektup", imza="Kerem")),
18: dict(karar="yenile", kurgu="KG14", baglam_alani="iyi gerekçenin ölçütleri", neden="boşluğa bağlaç yazmak ezberdi; düşünme işi yoktu", zorluk="zor",
  kok="Ms. Aydın gives her students three rules for a good reason in an apology letter. Four students write their reasons for not going to a party at 3 p.m. on Saturday.\n\n**Which reason follows all of the rules?**",
  **sec("D", "I'm playing in the chess final on Saturday at 3 p.m.", [
    ("I have something important to do on Saturday at 3 p.m.", "Zamanı görür, ne yapacağını söylemediğini fark etmez."),
    ("I'm playing in the final of a big chess tournament.", "Gerekçeyi güçlü bulur, ne zaman olduğunun yazmadığını atlar."),
    ("I'm going to tidy my room on Saturday at 3 p.m.", "İş ve zamanı görür, bu işin başka güne bırakılabileceğini düşünmez.")]),
  ilke="Her gerekçe üç kurala göre ayrı ayrı sınanır.",
  veri="A: ne yapacağı belirsiz. B: zaman yok. C: oda başka gün toplanabilir. D: iş, zaman var; final başka güne alınamaz.", sonuc="Üç kurala da uyan gerekçe D'dir.",
  uyaran="şema", gorsel_islev="İyi gerekçenin kuralları yalnız kutulardadır.",
  g=lambda y: K8.akis(y, ["Say what you are going to do.", "Say when you are going to do it.", "Choose something that you can't do on another day."], baslik="Rules for a good reason", renk="turuncu")),
}
O = {
1: dict(karar="onar", kurgu="KG7", parts=[
  ("You can't go to the party. Write a letter (4–6 sentences) to Zeynep. Thank her, apologize, give a reason, add a good wish and sign your letter.", "Dear Zeynep, Thank you for inviting me to your pool party. I'm really sorry, but I can't come because I'm going to my cousin's wedding on Saturday. I hope you have a great time! Love, …", 8, (4, "Teşekkür 1, özür 2, gerekçe 2, iyi dilek 1, selam ve imza 1, anlaşılır dil 1 puandır. Gerekçesi olmayan mektup en çok 4 puan alır.")),
  ("Ali writes only this reason to Zeynep: \"I don't like your parties.\" Explain why this isn't a good reason for the letter.", "It isn't polite, and Zeynep will feel sad. / He should write a real plan for that day.", 3, (1, "Yalnız \"It's bad\" yazıp nedenini açıklamayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG7", parts=[
  ("Write Can's reason for card I. Use \"because\".", "I can't come because I'm flying to another city with my family.", 2, (1, "Uçağı anlatıp \"because\" kullanmayan cevap 1 puan alır.")),
  ("Write Emre's reason for card III. Use \"have to\".", "I can't come. I have to study for my exam.", 2, (1, "Ders çalışmayı yazıp \"have to\" yapısını kurmayan cevap 1 puan alır.")),
  ("Choose card II or card IV. Write that friend's note to Defne in 2–3 sentences. Apologize, give the reason and add a good wish.", "Dear Defne, I'm sorry I can't come to your party. I'm going to the dentist that afternoon. Have fun! Elif", 4, (2, "Karttaki gerekçeyi yazıp özür ya da iyi dileği eksik bırakan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG4", parts=[
  ("Write TWO things that are missing in Can's message.", "An apology and a reason. (Selam, teşekkür ve iyi dilek de kabul edilir.)", 2, (1, "Eksiklerden yalnız birini yazan cevap 1 puan alır.")),
  ("Explain how Elif may feel when she reads Can's message. Give a reason.", "She may feel sad because he doesn't thank her or explain why he can't come.", 3, (1, "Yalnız duyguyu (\"sad\") yazan cevap 1 puan alır.")),
  ("Rewrite the message. Make it polite and complete.", "Hi Elif! Thanks for the invitation. I'm sorry, but I can't come on Sunday because I have a piano exam. Have a great party! Can", 4, (2, "Özür ile gerekçeden yalnız birini ekleyen cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Write the numbers in the correct order.", "2 – 3 – 5 – 1 – 4", 2, (1, "Selam ve imzanın yerini doğru yazıp ortadaki iki cümlenin sırasını karıştıran cevap 1 puan alır.")),
  ("Add ONE sentence to make the letter better. Write the number of the sentence that it should follow.", "\"Thank you for inviting me.\" It follows (2). / \"I'll give you your present at school.\" It follows (1).", 3, (2, "Uygun bir cümle yazıp yerini belirtmeyen cevap 2 puan alır.")),
  ("Ece's family changes the moving day to Sunday, but the party is on Saturday. Rewrite the sentence that Ece must change.", "I'd love to come to your party.", 2, (1, "Değişecek cümlenin (3) olduğunu yazıp yeni cümleyi kuramayan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG15", kok="Elif invites Can to a tea party on Saturday afternoon. Can's notes for next week are on his desk.", parts=[
  ("Write Can's reply to Elif in 3–4 sentences. Use the information in his notes.", "Hi Elif, thanks for inviting me. I'm sorry, but I can't come on Saturday because I'm going on a trip to Bursa with my family. Have fun! Can", 5, (3, "Özür ve ret doğru, gerekçesi nottaki cumartesi planına uymayan cevap 3 puan alır.")),
  ("Elif can have the party on another day. Suggest a day for Can and explain your choice with his notes.", "How about Wednesday? I'm free then. / Friday is good because I have no plans.", 3, (1, "Yalnız boş bir gün yazıp açıklama yapmayan cevap 1 puan alır."))]),
}

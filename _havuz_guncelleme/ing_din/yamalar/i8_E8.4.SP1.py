# İngilizce 8 · E8.4.SP1
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Konuşma anında verilen karar 'I'll + fiil' ile söylenir ve sorunu çözmelidir.", "Defne'nin matematik kitabı okulda; ödev var. Ali'nin kitabı yanında.", "Ali kendi kitabını götürmeye o anda karar verir: 'I'll bring mine…'",
  **sec("A", "Don't worry. I'll bring mine to your house.", [("Don't worry. I'll borrow yours this evening.", "Kitabı olmayan kişinin Defne olduğunu karıştırır."), ("That's OK. I'll return your book tomorrow.", "Kitabı Ali'nin aldığını sanır; kitap okulda kalmış."), ("Never mind. I'll forget my book tomorrow.", "'I'll' yapısını görür, cümlenin sorunu çözmediğine bakmaz.")]),
  istem=None),
2: X("Söylenen soruna o anda bulunan çözüm 'will' ile anlatılır.", "Hava soğuk, pencere açık; Kerem durumu fark edip hemen harekete geçiyor.", "Doğru yanıt 'I'll close it.' ile biter.",
  **sec("C", "Oh, the window is open. I'll close it.", [("Really? I closed the window last night.", "Pencereyle ilgili olanı seçer; geçmişte yapılmış bir işi anlatır."), ("I know. I'm going to buy a heater next month.", "Soğuğa uygun ama önceden yapılmış bir planı karar sanır."), ("Yes, it was colder in here last winter.", "Yalnız konuya uyar; ortada bir karar yoktur.")])),
3: N("KG15", "fırında alışveriş notu", "dört mekân resminden yer seçme işi üniteye yayılmış",
  "Elif is at the bakery with her mother's note.\nBaker: I'm sorry, we've just sold the last brown bread. We've got white bread, simits and cakes.\nElif: ______\n\n**What does Elif decide to say after reading the note again?**",
  "B", "Then I'll take four simits, please.", [
    ("Then I'll take a white bread, please.", "Ekmek yerine başka ekmek alınacağını düşünür; not bunu istemiyor."),
    ("Then I'll take two simits, please.", "Simidi doğru bulur, dört kişilik sayıyı okumaz."),
    ("Then I'll take a small cake, please.", "Fırıncının saydığı son ürünü seçer, nota bakmaz.")],
  "Anlık karar, yeni duruma (ekmek yok) ve nottaki koşula birlikte uymalıdır.", "Not: kepekli ekmek yoksa beyaz ekmek değil, dört simit.", "Elif dört simit almaya karar verir.",
  uyaran="belge", gorsel_islev="Ekmek yoksa ne alınacağı yalnız annenin notundadır.",
  g=lambda y: K8.sayfa(y, "Elif,", "Please buy one brown bread.\nIf they haven't got any, don't buy white bread. Dad can't eat it. Buy one simit for each of us.\nWe are four people at breakfast. Love, Mum", tur="not")),
4: X("Anlık karar 'will' ile, önceden yapılmış plan 'be going to' ile söylenir.", "Telefon konuşma sırasında çalıyor ve kişi o anda açmaya karar veriyor.", "Anlık karar bildiren cümle D'dir.",
  dict(A="Gelecekle ilgili olduğu için seçer; biletler alınmış, plan önceden yapılmış.", B="Telefon konusuna bakar; 'always' alışkanlık bildirir.", C="'Two minutes ago' ifadesinin geçmişi anlattığını atlar.")),
5: X("Karar, eldeki para ile grafikteki fiyatlar karşılaştırılarak verilir.", "Elif'in 100 lirası var. Sinema 150, müze 120, hayvanat bahçesi 80, konser 200 TL.", "100 lirayla gidilebilecek tek yer hayvanat bahçesidir.",
  dict(A="Sinemayı en ucuz seçenek sanır; 150 lira parasını aşar.", C="En yüksek sütunu en iyi seçenek diye okur; 200 liradır.", D="120'yi 100'e yakın görüp yeterli sayar.")),
6: X("Konuşma anında ortaya çıkan duruma verilen karar, önceden yapılan plandan ayrılır.", "I: ağır çantaları görünce yardım. III: garsonun sorusuna verilen yanıt. II: biletler alınmış. IV: gelecek planı.", "Anlık kararlar I ve III'tür.",
  dict(A="I'i bulur, 'last month' alınan biletlerin planı gösterdiğini atlar.", B="'Going to' geçen cümleleri anlık karar sanır.", D="III'ü bulur, kız kardeşin okul planını da anlık karar sayar.")),
7: X("Acil durumda verilen karar hem 'will' ile kurulmalı hem de zamanında yetişmeyi sağlamalıdır.", "Film 7'de, saat 6.30; Can hâlâ odasında.", "Can hızlı bir araçla gitmeye karar verir: 'I'll take a taxi.'",
  **sec("A", "Oh no! I'll take a taxi.", [("Oh no! I'll walk for an hour.", "Karar yapısını bulur; bir saat yürürse filme yetişemeyeceğini hesaplamaz."), ("Sorry! I'll wait for you there.", "Sinemada bekleyenin Zeynep olduğunu karıştırır."), ("Great! I'll start the film at 7.", "Filmin başlama saatini Can'ın yapacağı iş sanır.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call in the evening. Left panel: a girl aged 13 with a dark ponytail and a light blue coat waits in front of a cinema entrance with bright lights, phone at her ear, two paper tickets in her other hand, people going in behind her. Right panel: a boy aged 13 with curly black hair in his bedroom, phone at his ear, one arm in his jacket and one shoe on, looking shocked; a round wall clock without numerals shows half past six. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
8: X("Karar üç bilgiye uymalıdır: para, menüdeki fiyat ve kişinin sevmediği yiyecek.", "Defne'nin 70 lirası var, çorba sevmiyor. Çorba 50, pizza 120, salata 60 TL.", "Alabileceği ve isteyeceği tek yemek salatadır.",
  **sec("D", "I'll have the salad, please.", [("I'll have the pizza, please.", "Fiyatına bakmadan seçer; 120 lira parasını aşar."), ("I'll have the soup, please.", "En ucuz yemeği seçer, çorba sevmediğini atlar."), ("I'll have a soup and a salad, please.", "Tek tek uygun görünen fiyatları toplamaz: 50 + 60 = 110.")])),
9: N("KG6", "geri arama kararı", "yardım teklifi olayı T1, T12 ve T17'de de var",
  "Yusuf calls the school office to speak to Mr. Er. After the secretary's answer, Yusuf says, \"OK, thank you. I'll call back in fifteen minutes then.\"\n\n**What did the secretary say just before Yusuf's decision?**",
  "C", "He's in a meeting now, but it finishes in ten minutes.", [
    ("He's free now, so I'll put you through to his room.", "Müdür uygunsa Yusuf'un yeniden araması gerekmez; bunu görmez."),
    ("He's at another school today, but he'll be here tomorrow.", "'Call back' ipucunu bulur, on beş dakikanın yarına uymadığını atlar."),
    ("He's on holiday now, but you can leave him a message.", "Yokluk bilgisini yeterli sayar; süre ipucunu denetlemez.")],
  "Anlık kararın nedeni, karardaki süreden geriye gidilerek bulunur.", "On beş dakika sonra arayacak → öğretmen kısa süre sonra uygun olacak.", "Toplantının on dakikada biteceği söylenmiştir.", zorluk="orta"),
10: X("Karar, dedenin sorununa Emre'nin verdiği 'I'll' cümlesindedir.", "'Don't worry, Grandpa. I'll come and fix it tomorrow.'", "Emre yarın dedesine gidip bilgisayarı onarmaya karar verir.",
  **sec("A", "To go to his grandfather's house and fix the computer", [("To take the computer to a repair shop in the city", "'Fix' fiilini tamirciyle ilişkilendirir; onaracak kişi Emre'dir."), ("To tell his grandfather how to fix the computer", "Yardımın telefonda yapılacağını sanır, 'I'll come' bölümünü atlar."), ("To buy a new computer for his grandfather", "Çalışmayan bilgisayarın yenisinin alınacağını varsayar.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: an old man with a grey moustache, a flat cap and glasses sits at a table in a village house, phone at his ear, and points at an old desktop computer with a completely black screen. Right panel: a boy aged 13 with short black hair and a green striped T-shirt in his bedroom, phone at his ear, already putting a small screwdriver set into his backpack and smiling. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
11: X("Yeni durum eski planı değiştirir; karar duyurudaki açık seçeneğe uymalıdır.", "Havuz bugün kapalı, yarın 9'da açılacak; plaj açık.", "Elif arkadaşlarıyla plaja gitmeye karar verir.",
  **sec("B", "Then we'll go to the beach and swim in the sea.", [("Great! We'll swim in the pool until 9 o'clock.", "Yarınki açılış saatini bugünkü kapanış saati sanır."), ("OK. We'll wait here. The pool opens in an hour.", "'Open again tomorrow' ifadesini bugün için okur."), ("Oh no! The beach is closed. We'll go home then.", "Kapalı olan yerin plaj değil havuz olduğunu karıştırır.")])),
12: N("KG8", "takside unutulan çanta", "'bilgisayarım bozuk' olayı T10 ve T16'da da var",
  "Ece is in front of the city hospital. She calls the taxi station because her bag is still in the taxi:\nDriver: Yes, miss, I've got your bag here. I'm waiting at the back door of the hospital, but I have to leave in ten minutes.\n\n**Which is the best decision for Ece to say?**",
  "D", "Thank you! I'm very near. I'll be there in five minutes.", [
    ("Thank you! I'm at home now. I'll be there in an hour.", "Nerede olduğunu ve on dakikalık süreyi hesaba katmaz."),
    ("Thank you! I'll wait for you at the taxi station.", "Buluşma yerini aradığı durak sanır; şoför hastanededir."),
    ("Thank you! I'm going to buy a new bag next week.", "'Going to' ile bir plan söyler; bulunan çantayı almaya karar vermez.")],
  "Uygun karar 'will' ile söylenir ve şoförün verdiği yer ile süreye uyar.", "Ece hastanenin önünde, şoför arka kapıda; on dakika bekleyebilir.", "Beş dakikada orada olacağını söyleyen D uygundur."),
13: N("KG2", "ajanda ve telefon konuşması", "dört yiyecek resminden içecek seçme işi tek adımlıydı",
  "Defne filled in her planner on Friday evening. On Saturday morning, Ali calls her:\nAli: Hi Defne! What are you doing today?\nDefne: I'm going to the dentist, and then I'm going to go shopping with my mum.\nAli: Our team needs one more player at five.\nDefne: Really? I'm free then. I'll play!\nAli: Great! See you later.\n\n**Which activity did Defne decide on during the phone call?**",
  "B", "playing basketball", [("going to the dentist", "Bugünkü ilk işi seçer; ajandada cuma gününden beri yazılı."), ("going shopping", "'Going to' ile söylenen işi anlık karar sanır; ajandada var."), ("having dinner at her aunt's", "Ajandada görür; telefonda konuşulan karar bu değildir.")],
  "Ajandada önceden yazılı işler plandır; konuşma sırasında eklenen iş anlık karardır.", "Ajanda: 10 diş, 2 alışveriş, 8 teyzede yemek. 17.00 boş; 'I'll play!' telefonda söyleniyor.", "Telefonda karar verilen iş saat beşteki maçtır.",
  uyaran="belge", gorsel_islev="Hangi işlerin önceden planlandığı yalnız ajandadadır.",
  g=lambda y: K8.tablo(y, "Defne's planner · Saturday", ["", ""], [["10 a.m.", "dentist"], ["2 p.m.", "shopping with Mum"], ["5 p.m.", ""], ["8 p.m.", "dinner at Aunt Sevgi's"]], ilk_gen=0.3, renk="mor", H=700)),
14: X("Konuşma anında ortaya çıkan iş için 'be going to' değil 'will' kullanılır.", "Kapı o anda çalınıyor; B önceden plan yapmamış.", "Doğru cümle 'I'll open it.' olur.",
  dict(B="Kapının açıldığını varsayar; geçmiş zaman olay bitmişse kullanılır.", C="Geniş zamanın alışkanlık bildirdiğini atlar.", D="'-ing' ile yarının planını kurar; kapı şimdi çalıyor.")),
15: X("Öğretmenin kararı, en çok oy alan yiyeceğe dayanmalıdır.", "Pizza 14, kek 8, sandviç 5 oy.", "Çoğunluk pizza istediği için pizza sipariş edilir.",
  **sec("C", "Most of you want pizza, so we'll order pizza.", [("Most of you want cake, so we'll buy a cake.", "İkinci sıradaki keki çoğunluğun isteği sanır."), ("Most of you want cake, so we'll order pizza.", "Karar cümlesi doğrudur; gerekçenin grafikle çeliştiğini görmez."), ("Most of you want sandwiches, so we'll make them.", "En kısa sütunu en çok istenen yiyecek diye okur.")])),
16: X("Sorunu hemen çözen anlık karar 'I'll + fiil' ile söylenir.", "Proje yarın teslim; Ali fotoğrafları bulamıyor.", "Defne fotoğrafları hemen göndermeye karar verir.",
  **sec("D", "I have them on my computer. I'll send them to you now.", [("I have them on my computer. I'll show them next week.", "Dosyaların yerini bulur, teslimin yarın olduğunu atlar."), ("I don't have them either. I'll take some next summer.", "Yeni fotoğraf çekmenin yaza kalamayacağını düşünmez."), ("I sent them to our teacher. I'm going to be late.", "Sorunun çözüldüğünü söyler gibi görünür; Ali için karar yoktur.")])),
17: X("Hasta arkadaşa, duruma uygun bir iyilik o anda önerilir.", "Zeynep'in başı çok ağrıyor, okula gelemiyor.", "Elif okuldan sonra çorba getirmeye karar verir.",
  **sec("A", "Oh, poor you! I'll bring you some soup after school.", [("Oh, great! I'll see you at school in ten minutes.", "'Can't come' ifadesindeki olumsuzluğu atlar."), ("Oh, poor you! I'm going to have a party tonight.", "Üzüntü bildirir ama ardından önceden yapılmış bir planı söyler."), ("Oh, sorry! I'll play my music louder for you.", "'I'll' yapısını bulur; baş ağrısı olan kişiye uymadığını görmez.")]),
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: a girl aged 13 with dark hair lies in bed under a blanket, one hand on her forehead, phone at her ear; a glass of water and a box of tissues on the bedside table. Right panel: a girl aged 13 with short light brown hair, a red hairband and a yellow jumper stands in a school playground with a backpack, phone at her ear, looking worried; two boys play with a ball behind her. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
18: N("KG8", "eve dönüş aracı seçme", "L2'deki ulaşım resimleriyle aynı görsel",
  "It is 4.50 p.m. Yusuf is at the port, and he promised to be at home before 6 p.m. He looks at the information screen and makes a decision on the phone.\n\n**What does Yusuf say to his mother?**",
  "C", "I'll take the tram, Mum.", [
    ("I'll take the ferry, Mum.", "4.45 vapurunun kalktığını hesaplamaz; sonraki 6.15'tedir."),
    ("I'll take the bus, Mum.", "Hemen kalkacak otobüsü seçer, doksan dakika sürdüğüne bakmaz."),
    ("I'll take the metro, Mum.", "En kısa süreyi seçer, hattın bugün kapalı olduğunu atlar.")],
  "Her araç için kalkış saati ile yol süresi toplanıp altıyla karşılaştırılır.", "Tramvay 5.10 + 40 dk = 5.50. Otobüs 5.00 + 90 dk = 6.30. Vapur 6.15. Metro kapalı.", "Altıdan önce eve ulaştıran tek araç tramvaydır.",
  uyaran="tablo", gorsel_islev="Kalkış saatleri ve süreler yalnız ekrandadır.",
  g=lambda y: K8.tablo(y, "PORT · 4.50 p.m.", ["", "Leaves at", "Takes"], [["Ferry", "4.45 / 6.15", "30 minutes"], ["Bus", "5.00", "90 minutes"], ["Tram", "5.10", "40 minutes"], ["Metro", "closed today", "20 minutes"]], ilk_gen=0.24, renk="mavi", H=800)),
19: X("Önceden yapılan plan 'going to', konuşma sırasında verilen karar 'I'll' ile anlatılır.", "Can: 'We planned it last week.' Emre: 'Nobody yet? OK, I'll bring them.'", "Konuşma sırasında karar veren kişi Emre'dir.",
  **sec("D", "Emre decides to bring the drinks while they are talking.", [("Can decides to have a picnic while they are talking.", "'Going to' ile söylenen planı anlık karar sanır; geçen hafta yapılmış."), ("Elif decides to bring the drinks while they are talking.", "İçecekleri soran kişiyi, getirecek kişi sanır."), ("Emre planned to bring the drinks to the picnic last week.", "'Last week' bilgisini Can'ın değil Emre'nin sözüne bağlar.")])),
20: X("Arkadaşın isteğine o anda verilen söz 'I'll' ile kurulur.", "Emre: 'My battery is dying. Call my home phone, OK?'", "Can ev telefonunu hemen arayacağını söyler.",
  **sec("B", "OK, I'll call your home phone right now.", [("OK, I'll call your mobile phone right now.", "Pili biten telefonun cep telefonu olduğunu atlar."), ("OK, I'll wait for your call at home.", "Arayacak kişinin Emre olduğunu sanır; istek Can'dandır."), ("OK, I'll buy you a new battery tomorrow.", "Pil sorununu çözmeye çalışır, Emre'nin isteğine yanıt vermez.")])),
}
del T[1]["istem"]
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write Defne's answer in the empty box. Use 'will'.", "Don't worry! I'll lend you my umbrella. / I'll come to the garden with my umbrella.", 3, (1, "Uygun bir yardım yazıp 'will' kullanmayan cevap 1 puan alır.")),
  ("Explain why Defne uses 'will' and not 'going to' here.", "Because she decides at the moment of speaking. She didn't plan it before.", 3, (1, "\"It is about the future\" yazıp o anda karar verildiğini belirtmeyen cevap 1 puan alır.")),
  ("Defne can't find her umbrella. Write another decision for her with 'will'.", "I'll ask Ms. Aydın for an umbrella. / I'll call my dad and he'll take us home.", 2, (1, "Mantıklı bir çözüm yazıp 'will' yapısını yanlış kuran cevap 1 puan alır."))],
  istem="Two panels side by side with a thin vertical line between them, a phone call. Left panel: heavy rain in a school playground; a boy aged 13 with wet brown hair and an orange T-shirt stands under a small tree, holds his backpack over his head with one hand and a phone at his ear with the other. Right panel: a dry, bright classroom; a girl aged 13 with long red hair stands by the window, phone at her ear, looks out at the rain; a closed yellow umbrella hangs on the back of her chair. Leave the top third of each panel plain and empty for a speech bubble. No writing on the board or anywhere else."),
2: dict(karar="onar", kurgu="KG17", parts=[
  ("Write a decision with \"I'll\" for each situation (THREE sentences).", "1. I'll make you a sandwich. 2. I'll answer it. 3. I'll turn on the lights.", 6, (4, "Üç durumdan ikisine uygun karar yazan cevap 4, yalnız birine yazan cevap 2 puan alır.")),
  ("Write ONE plan that you made before for next weekend. Explain why you don't use 'will' in this sentence.", "I'm going to visit my grandparents next weekend. I planned it before, so I don't use 'will'.", 4, (2, "Planı 'going to' ile doğru yazıp nedenini açıklamayan cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG8", parts=[
  ("Write which day you will choose for the picnic and why. Use 'will' and the information in the graph.", "We'll have the picnic on Saturday because it will be sunny and 25°C.", 4, (2, "Doğru günü yazıp grafikten gerekçe vermeyen cevap 2 puan alır.")),
  ("Your friend is busy on Saturday. Write your new decision and explain it with the graph.", "Then we'll go on Monday because it won't rain. It will be cloudy and 15°C.", 4, (2, "Pazartesiyi seçip pazar gününün neden uygun olmadığını ya da hava durumunu yazmayan cevap 2 puan alır."))]),
4: dict(karar="onar", kurgu="KG13", parts=[
  ("Write what you say to the waiter. Use \"I'll have…\". Choose one thing to eat and one thing to drink.", "I'll have a sandwich and an orange juice, please.", 3, (1, "Yalnız yiyecek ya da yalnız içecek seçen veya 100 lirayı aşan cevap 1 puan alır.")),
  ("Calculate how much you will pay.", "I'll pay 80 liras (50 + 30). (Öğrencinin seçimine göre: çorba + çay 60, çorba + portakal suyu 70, sandviç + çay 70.)", 2, (1, "Doğru fiyatları yazıp toplamı yanlış bulan cevap 1 puan alır.")),
  ("Your friend says, \"I'll have a pizza and a tea with my 100 liras.\" Explain the problem.", "A pizza and a tea cost 110 liras (90 + 20), so 100 liras isn't enough.", 3, (1, "\"It is expensive\" yazıp hesap göstermeyen cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG5", parts=[
  ("Write a short phone conversation between Elif and Can (FOUR lines). They make a new decision.", "Elif: Can, the park is closed today! / Can: Oh no! What shall we do? / Elif: I know! We'll go to the library. / Can: Good idea. I'll meet you there at three.", 5, (3, "Sorunu bildiren ama yeni karar içermeyen ya da yalnız iki uygun satır yazan cevap 3 puan alır.")),
  ("Copy ONE decision from your conversation. Explain how the notice changed the first plan.", "\"We'll go to the library.\" They wanted to meet at the park, but the notice says it is closed today.", 3, (1, "Kararı yazıp duyurunun etkisini açıklamayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[1].update(kok="After school, Defne phones Ali from her bedroom. She forgot her maths book at school, and they have homework. Ali's answer is missing in the pictures.\n\n**Which sentence completes the phone call in the pictures?**")
T[13].update(kok=T[13]["kok"].replace("Our team needs", "Our basketball team needs"))

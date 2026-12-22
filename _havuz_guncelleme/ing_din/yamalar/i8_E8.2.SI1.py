# İngilizce 8 · E8.2.SI1 · düzenli etkinlikler üzerine karşılıklı konuşma
BT = [2, 10, 20]
BO = []
T = {
1: dict(karar="onar", istem="A school garden with big trees at lunch break. A 13-year-old girl with red braided hair points a camera at a butterfly on a flower. A 13-year-old boy with curly dark hair, glasses and a purple hoodie walks up to her and raises his hand to say hello. Leave the upper left and upper right corners empty for speech bubbles."),
3: dict(karar="onar", istem="The side of a football pitch after a match. A 13-year-old boy with short dark hair in a muddy football kit sits on a bench and drinks water, his ball under one foot. A 13-year-old girl with light brown hair and a yellow jumper stands next to the bench with a notebook and asks him something. Leave the upper left and upper right corners empty for speech bubbles.",
  celdiriciler={"A": "'Tuesdays and Fridays' sözünü başlangıç zamanı sanır; yanıt sıklık bildiriyor.", "B": "Topu görüp sevme sorusu seçer; o soruya 'Yes, I do' denir.", "C": "Yanıtta yer adı olmadığını fark etmez."},
  ilke="Soru, yanıttaki bilgi türüne göre bulunur; 'twice a week' sıklık bildirir.", veri="Emre: 'Twice a week, on Tuesdays and Fridays.'", sonuc="Sıklık sorusu 'How often do you go to football practice?' olur."),
4: dict(karar="onar", **sec("A", "Can", [
    ("Elif", "Satranç ve fotoğraf yanıtlarına bakar, Elif'in bisiklete bindiğini atlar."),
    ("Emre", "Satranç ve bisiklet yanıtlarına bakar, fotoğraf çektiğini görmez."),
    ("Can or Elif", "Yalnız ilk yanıtı kullanır, son soruyla ikisini ayırabileceğini kaçırır.")]),
  ilke="Konuşmadaki üç yanıtın hepsi aynı satırda doğrulanmalıdır.", veri="B: satranç ✓, fotoğraf ✗, bisiklet ✗. Elif bisiklete biniyor, Emre fotoğraf çekiyor.", sonuc="Üç bilgiyi de sağlayan kişi Can'dır."),
6: dict(karar="onar", **sec("B", "On weekdays I do, but on Sundays I sleep until ten.", [
    ("Yes, I am. I get up at six every day of the week.", "II. resimdeki hafta içi alışkanlığını pazara da yükler."),
    ("Not at all. I sleep until ten every day of the week.", "I. resimdeki pazar gününü bütün haftaya yayar."),
    ("On Sundays I do, but on weekdays I sleep until ten.", "İki resmin günlerini birbirinin yerine koyar.")]),
  kok="Two photos from Defne's family album show her on two different mornings: Picture I on a Sunday and Picture II on a weekday. At school, Emre asks her:\nEmre: Do you get up early, Defne?\n\n**Which answer of Defne's matches BOTH pictures?**",
  ilke="Yanıt iki resimdeki günü ve saati birlikte doğru vermelidir.", veri="I: pazar, saat 10, uyuyor. II: hafta içi, saat 6, koşuyor.", sonuc="Hafta içi erken kalkıyor, pazar günü ona kadar uyuyor."),
7: dict(karar="onar", **sec("D", "That's too much! You should go out more.", [
    ("That's great! You don't use it on Mondays.", "Raporu okumaz; pazartesi günü de 5 saat görünüyor."),
    ("Really? The report says only two hours.", "Raporun ortalamasını yanlış okur; en az gün bile 4 saattir."),
    ("That's fine. You spend more time outside.", "Raporun yalnız bilgisayar süresini gösterdiğini, dışarıyı göstermediğini atlar.")]),
  ilke="Uygun tepki, rapordaki veriye dayanan bir değerlendirme ve öneridir.", veri="Rapor: her gün 4–7 saat; Emre'nin 'about five hours' sözüyle uyumlu.", sonuc="Süre fazla olduğu için anne daha çok dışarı çıkmasını önerir."),
9: dict(karar="onar", celdiriciler={"A": "'Once a week' ifadesinin sıklık sorusunu tam yanıtladığını görmez.", "B": "'Hardly ever' sözünün sıklık zarfı olduğunu bilmez.", "D": "'I'm afraid' ekini görünce yanıtı bir ret sanır."},
  ilke="'How often…?' sorusuna sıklık bildiren bir yanıt verilir.", veri="Soru: 'How often do you eat fast food?' C yanıtı yer bildiriyor.", sonuc="Yer bildiren yanıt bu soruya uygun değildir."),
13: dict(karar="onar", celdiriciler={"B": "Defne'nin perşembe günkü sanat dersini Elif'e verir.", "C": "Elif'in sinema alışkanlığını Defne'nin sanır.", "D": "'I don't have any lessons on Thursdays' cümlesini pazartesiyle karıştırır."},
  ilke="'Me too' sözü, bir önceki mesajdaki etkinliği konuşan için de geçerli kılar.", veri="Elif: pazartesi drama kulübü. Defne: 'Me too!'", sonuc="İki kız da pazartesileri drama kulübüne gidiyor."),
14: dict(karar="onar", **sec("D", "It saves him fifteen minutes, and he enjoys it.", [
    ("It saves him ten minutes, and he enjoys it.", "Bisikletle geçen süreyi (10 dakika) kazanılan süre sanır."),
    ("He can't walk because the school is too far.", "25 dakikada yürünebildiğini karttan okumaz."),
    ("He misses the school bus in the mornings.", "Yeni bisikletin nedenini uydurur; konuşmada otobüs geçmiyor.")]),
  ilke="Neden, konuşmadaki bilgi ile karttaki süreler birleştirilerek bulunur.", veri="Yürüyerek 25, bisikletle 10 dakika: 25 − 10 = 15. Emre: 'I love it.'", sonuc="Bisiklet 15 dakika kazandırıyor ve Emre bunu seviyor."),
15: dict(karar="onar", celdiriciler={"A": "'Usually' ile verilen alışkanlık yanıtını hatalı sanır.", "C": "'Twice a month' ifadesinin sıklık olduğunu fark etmez.", "D": "Tam cümle olmayan kısa yanıtı yanlış sayar."}),
16: dict(karar="onar", **sec("A", "Why don't you join the sports club?", [
    ("Why don't you like your weekends?", "'Why don't you' ile başlayan her cümleyi öneri sanır."),
    ("What did you do at the weekend?", "Hafta sonu sözcüğüne bakar; soru Kerem'in sorununa çözüm getirmez."),
    ("I was so bored in the lesson, too.", "Aynı duyguyu paylaşmayı öneri yerine koyar.")]),
  ilke="Ne yapacağını bilmeyen birine öneri yapılır.", veri="'I don't know what to do' öneri bekleyen bir cümledir; 'Why don't you + fiil' öneri kalıbıdır.", sonuc="Spor kulübüne katılmayı öneren yanıt uygundur."),
19: dict(karar="onar", **sec("C", "Every evening, because I chat with my cousins.", [
    ("Every evening, on the old laptop in my room.", "Sıklığı bulur, yer bilgisini neden yerine koyar."),
    ("Because I love playing online games so much.", "Nedeni bulur, ne kadar sık olduğunun söylenmediğini atlar."),
    ("For two hours yesterday, because it was rainy.", "Dünkü tek olayı ve süreyi düzenli alışkanlık sanır.")]),
  ilke="Yanıtta bir sıklık ifadesi ile 'because' ile verilen bir neden birlikte aranır.", veri="C: 'every evening' (sıklık) + 'because I chat with my cousins' (neden).", sonuc="İki öğeyi birden veren yanıt C'dir."),
5: dict(karar="yenile", kurgu="KG15", baglam_alani="'Find someone who' oyunu", neden="OYSS 3 ile aynı sıklık grafiği", zorluk="orta",
  kok="In the English lesson, students play \"Find someone who…\". They ask questions and write one name on each line. Kerem talks to Naz, and she says:\n\"I usually get up at half past six. I can't stand tea, so I drink milk in the morning. I'd like to play the guitar one day, but I haven't started yet. I only read books when I'm on holiday.\"\n\n**On which line can Kerem write Naz's name?**",
  **sec("C", "line 3", [
    ("line 1", "'Half past six' saatini altıdan önce sanır."),
    ("line 2", "'I'd like to play' isteğini şimdiki bir etkinlik diye anlar."),
    ("line 4", "Tatilde okumasını her günkü bir alışkanlık sayar.")]),
  ilke="Her satırdaki ölçüt, Naz'ın sözlerindeki düzenli alışkanlıkla karşılaştırılır.",
  veri="6.30 altıdan sonradır; gitara başlamadı; yalnız tatilde okuyor. 'Can't stand tea, so I drink milk' çay içmediğini gösterir.", sonuc="Naz'ın adı 3. satıra yazılır.",
  uyaran="belge", gorsel_islev="Satırlardaki ölçütler yalnız oyun kâğıdındadır.",
  g=lambda y: K8.tablo(y, "Find someone who …", ["", ""], [["1", "gets up before 6 a.m.   ....................."], ["2", "plays an instrument   ....................."], ["3", "never drinks tea   ....................."], ["4", "reads a book every day   ....................."]], ilk_gen=0.1, renk="turuncu", H=720)),
8: dict(karar="yenile", kurgu="KG17", baglam_alani="okul dergisi röportajı, şaşırma ve soru", neden="'swimming' sözcüğünden resim seçmek tek adımdı", gorsel=None, secenek_sutun=None, uyaran="diyalog", zorluk="orta",
  kok="A school magazine reporter is interviewing Zeynep, who swims for the city team.\nReporter: What time do you get up on school days?\nZeynep: At a quarter to five.\nThe reporter is surprised, and she wants to learn the reason.\n\n**What should the reporter say next?**",
  **sec("A", "Really? Why do you get up so early?", [
    ("Really? What time do you get up?", "Şaşırmayı gösterir ama yanıtı az önce verilen soruyu yineler."),
    ("I see. Why don't you get up early?", "'Why don't you' ile öneri yapar; nedeni sormuş sanır."),
    ("Great! I also get up early at home.", "Kendinden söz eder, Zeynep'in nedenini öğrenmez.")]),
  ilke="Konuşmayı sürdüren cümle iki işi yapmalıdır: şaşırdığını göstermek ve nedeni sormak.",
  veri="'Really?' şaşırma bildirir; 'Why do you…?' neden sorar.", sonuc="İki işi birden yapan cümle A'dır."),
11: dict(karar="yenile", kurgu="KG8", baglam_alani="gençlik merkezinde etkinlik seçimi", neden="simgeli çizelgede gün saymak E8.2.R1'de de var",
  kok="Elif phones the youth centre and talks to the officer.\nElif: What can I do at the centre on Saturday?\nOfficer: Do you like team sports?\nElif: Not really. I'd rather do something on my own or with one friend. I also prefer being outdoors. Oh, and I'm only free in the morning.\n\n**What will the officer say after checking the list?**",
  **sec("B", "The nature walk is good for you.", [
    ("The basketball group is good for you.", "Saat ve yer uygundur ama basketbol bir takım sporudur."),
    ("The climbing wall is good for you.", "Saate ve bireysel olmasına bakar, içeride yapıldığını atlar."),
    ("The bike tour is good for you.", "Dışarıda olmasına bakar, öğleden sonra yapıldığını kaçırır.")]),
  ilke="Elif'in üç koşulu listede birlikte aranır: takım sporu değil, dışarıda, sabah.",
  veri="Nature walk: outdoors, 9.30 a.m., takım sporu değil.", sonuc="Görevli doğa yürüyüşünü önerir.",
  uyaran="tablo", gorsel_islev="Etkinliklerin yeri ve saati yalnız listededir.",
  g=lambda y: K8.tablo(y, "City Youth Centre · Saturday", ["Activity", "Where?", "When?"], [["Basketball group", "outdoors", "10 a.m."], ["Nature walk", "outdoors", "9.30 a.m."], ["Climbing wall", "indoors", "11 a.m."], ["Bike tour", "outdoors", "3 p.m."]], ilk_gen=0.34, renk="yesil", H=800)),
12: dict(karar="yenile", kurgu="KG18", baglam_alani="anneye çizelgeyle yanıt", neden="yanıt kökte aynı sözlerle yazıyordu", zorluk="orta", gorsel_islev="Can'ın hangi işi hangi gün yaptığı yalnız çizelgededir.",
  kok="On Friday evening, Can's mother is tired. She says, \"I do everything in this house. You never help me, Can!\" Can shows her the chore chart on the fridge and answers politely.\n\n**Which answer can Can prove with the chart?**",
  **sec("C", "But Mum, I set the table and wash the dishes every weekday.", [
    ("But Mum, I set the table and cook dinner every weekday.", "Çarpı işaretli 'cook dinner' satırını yapılmış iş sanır."),
    ("But Mum, I wash the dishes and cook dinner at weekends.", "Çizelgede hafta sonu olmadığını ve yemek pişirmediğini atlar."),
    ("But Mum, I wash the dishes only on Mondays and Fridays.", "Yalnız ilk ve son sütunlara bakar; işaretler beş gündedir.")]),
  ilke="Kanıtlanabilir yanıt, çizelgedeki işaretlerle birebir uyuşandır.",
  veri="Yemek pişirme beş gün ✗; sofra kurma ve bulaşık beş gün ✓.", sonuc="Can her hafta içi sofrayı kurup bulaşığı yıkadığını gösterebilir."),
17: dict(karar="yenile", kurgu="KG7", baglam_alani="on okul gününün ulaşım kaydı", neden="'every single night' ipucuyla tek sözcük seçiliyordu", zorluk="orta",
  kok="For a class project, Selin wrote down how she went to school on the last ten school days. Now her friend asks, \"How do you go to school, Selin?\"\n\n**Which answer matches Selin's notes?**",
  **sec("D", "I usually walk. I hardly ever take the bus.", [
    ("I usually take the bus. I hardly ever walk.", "İki satırın sayılarını birbirinin yerine koyar."),
    ("I always walk. I never take the bus.", "Otobüse binilen bir günü yok sayar."),
    ("I sometimes walk. I usually go by car.", "Arabayla hiç gitmediğini (0 gün) gözden kaçırır.")]),
  ilke="Sayılar sıklık zarfına çevrilir: 10 günde 9 kez 'usually', 1 kez 'hardly ever'.",
  veri="Yürüyerek 9, otobüsle 1, arabayla 0 gün.", sonuc="Selin genellikle yürür, otobüse çok seyrek biner.",
  uyaran="tablo", gorsel_islev="Gün sayıları yalnız Selin'in notundadır.",
  g=lambda y: K8.tablo(y, "My way to school · last 10 school days", ["How?", "How many days?"], [["on foot", "9"], ["by bus", "1"], ["by car", "0"]], ilk_gen=0.45, renk="mavi", H=620)),
18: dict(karar="yenile", kurgu="KG10", baglam_alani="radyo programı, genellemeyi çürütme", neden="yaş ve geçmiş zaman şıkları bariz ilgisizdi", zorluk="zor",
  kok="On the school radio, a guest says, \"All teenagers love going to concerts.\" The reporter asks four people about concerts because she wants to show that this isn't true.\n\n**Whose answer shows that the guest is wrong?**",
  **sec("B", "Selin (14): \"I can't stand concerts. They're too noisy.\"", [
    ("Burak (15): \"I like concerts, but I rarely buy tickets.\"", "Seyrek gitmeyi sevmemek sanır; Burak konserleri seviyor."),
    ("Mr. Şen (45): \"I hate concerts. I prefer quiet places.\"", "Görüşe bakar, konuşanın genç olmadığını atlar."),
    ("Ece (13): \"I love concerts, but my parents don't.\"", "'Don't' sözünü Ece'nin görüşü sanır; konserleri sevmeyen anne babasıdır.")]),
  ilke="Bir genellemeyi çürütmek için gruba giren ama kurala uymayan bir örnek yeterlidir.",
  veri="Örnek hem genç (teenager) olmalı hem konserleri sevmemeli: Selin 14 yaşında ve konserlere dayanamıyor.", sonuc="Genellemeyi çürüten yanıt Selin'inkidir."),
}
O = {
1: dict(karar="onar", kurgu="KG17", parts=[
  ("Write Zeynep's answer (a). Tell what she usually does.", "I usually play volleyball. / I go to volleyball practice.", 2, (1, "Etkinliği tek sözcükle (\"volleyball\") yazan cevap 1 puan alır.")),
  ("Write Kerem's question (b). Use \"How often\" and Zeynep's activity.", "How often do you play volleyball?", 3, (2, "\"How often\" ile başlayıp Zeynep'in etkinliğini kullanmayan ya da \"do you\" yapısını kuramayan cevap 2 puan alır.")),
  ("Write Zeynep's answer (c) and add a question to Kerem.", "Three times a week. What about you? / Every Monday. Do you play any sports?", 2, (1, "Sıklığı yazıp Kerem'e soru sormayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG15", parts=[
  ("Write ONE thing that all three friends do.", "They all play the guitar.", 1, None),
  ("Write a question to Kerem about his weekend and write his answer. Use the table.", "Do you paint at weekends? – No, I don't.", 3, (2, "Soruyu doğru kurup yanıtı tabloya uymayan cevap 2 puan alır.")),
  ("Two of the friends want to do an activity together, but not the guitar. Write their names and the activity. Explain with the table.", "Kerem and Yusuf can read together, because both of them read books at weekends.", 4, (2, "Doğru iki adı yazıp ortak etkinliği belirtmeyen cevap 2 puan alır."))]),
3: dict(karar="onar", kurgu="KG3", parts=[
  ("Write how many students play computer games every day.", "12 students.", 1, None),
  ("Write TWO sentences about the results. Use different frequency words.", "Twelve students play every day. Three students never play.", 4, (2, "Yalnız bir cümlesi grafikle uyuşan cevap 2 puan alır.")),
  ("A teacher says, \"Most students in 8/D play every day.\" Decide if this is right. Use the numbers.", "It isn't right. 12 of 30 students play every day, and this is less than half.", 3, (1, "\"It isn't right\" yazıp 12 ile 30'u karşılaştırmayan cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG17", parts=[
  ("Write what Ali does twice a week.", "He goes to the gym (after school).", 1, None),
  ("Write TWO questions to ask Ali. He mustn't answer them in his message.", "What do you do at the gym? / What time do you get up on weekdays?", 4, (2, "Yalnız bir uygun soru yazan ya da sorulardan birinin yanıtı mesajda bulunan cevap 2 puan alır.")),
  ("Reply to Ali. Write THREE sentences about your regular activities. Use a different frequency word in each sentence.", "I usually read after school. I go swimming on Sundays. I never get up late.", 3, (2, "İki doğru cümle yazan cevap 2, bir doğru cümle yazan cevap 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG7", istem="Three equal panels in a row with thin borders, the same 13-year-old girl with red braided hair in each. Panel 1, morning light: she jogs on a path by a lake. Panel 2, afternoon: she reads at a table in a library with two open books. Panel 3, night with a moon in the window: she sleeps in her bed. Each panel has a round wall clock without numerals in the upper right corner: panel 1 shows eight o'clock, panel 2 shows two o'clock, panel 3 shows ten o'clock. Leave an empty white strip under each panel.",
  parts=[
  ("Write TWO questions that the reporter can ask about the photos.", "What do you do on Saturday mornings? / What time do you go to bed?", 4, (2, "Yalnız bir uygun soru yazan cevap 2 puan alır.")),
  ("Write Defne's answers to your questions. Use the photos.", "I go jogging in the morning. I go to bed at ten.", 4, (2, "Yalnız bir yanıtı fotoğraflarla uyuşan cevap 2 puan alır.")),
  ("Compare your Saturdays with Defne's Saturdays. Write ONE sentence with \"but\".", "Defne goes jogging on Saturday mornings, but I usually sleep late.", 2, (1, "Yalnız kendi cumartesisini yazıp karşılaştırma kurmayan cevap 1 puan alır."))]),
}
